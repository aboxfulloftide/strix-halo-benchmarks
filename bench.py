"""Portable local inference benchmarks. Only measurement fields are exported."""
import argparse
from datetime import datetime, timezone
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import secrets
import statistics
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
CASES = json.loads((ROOT/'cases.json').read_text())
MACHINES = ('strix-halo', 'dual-5060ti')
SUITES = ('core', 'agent', 'early-agent', 'guided', 'dealign-agent', 'nano', 'coding',
          'synthetic', 'pp', 'search') + tuple('v'+k for k in CASES['suites'])
RECOMMENDED = dict(temperature=1.0, top_p=1.0, min_p=0.005)


def label(value):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.+-]{0,59}', value):
        raise argparse.ArgumentTypeError('Use a short public label without spaces or paths.')
    if re.search(r'(?i)(?:\d+\.){3}\d+|(?:sk-|ghp_|github_pat_|hf_)|[a-f0-9]{32}', value):
        raise argparse.ArgumentTypeError('Do not use an address, key or long identifier.')
    return value


def request(port, path, payload=None):
    # Loopback only. No redirects, proxy environment or remote endpoint discovery.
    conn = http.client.HTTPConnection('127.0.0.1', port, timeout=240)
    headers = {'Content-Type': 'application/json'}
    if os.environ.get('BENCH_API_KEY'):
        headers['Authorization'] = 'Bearer ' + os.environ['BENCH_API_KEY']
    try:
        start = time.perf_counter()
        conn.request('GET' if payload is None else 'POST', '/v1/'+path,
                     None if payload is None else json.dumps(payload), headers)
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError(f'{path} returned HTTP {response.status}. Check model, auth and supported options.')
        data = json.loads(response.read())
        return data, time.perf_counter()-start
    finally:
        conn.close()


def message(role, content, **extra):
    return dict(role=role, content=content, **extra)


class Run:
    def __init__(self, args):
        self.a = args
        self.trials = []
        self.options = {}
        if args.suite in ('nano','coding'):
            self.options = dict(RECOMMENDED) if args.sampling=='recommended' else dict(temperature=0)
            if args.effort!='omit':
                if args.effort_field=='template':
                    self.options['chat_template_kwargs'] = {'reasoning_effort':args.effort}
                else:
                    self.options['reasoning_effort'] = args.effort
            if args.ablate!='omit':
                self.options['ablate'] = args.ablate=='on'
        if args.suite=='dealign-agent':
            self.options = dict(temperature=0.7, **CASES['suites']['6']['sampling'])
        if args.suite=='pp':
            self.options = dict(prompt_tokens=args.prompt_tokens, repetitions=args.pp_repeats,
                                flash_attention=True, host_ple=args.host_ple, kv=args.kv,
                                repack=not args.no_repack, warmup=False)

    def prompt_processing(self):
        """Measure each length independently, even above the GGUF training context."""
        a = self.a
        cmd = [a.bench_bin, '-m', a.gguf, '-ngl', '99' if a.gpus else '0',
               '-n', '0', '-r', str(a.pp_repeats), '-fa', 'on', '--no-warmup', '-o', 'json',
               '-ctk', a.kv, '-ctv', a.kv, '--progress']
        if not a.gpus:
            cmd += ['--device', 'none']
        elif a.device:
            cmd += ['--device', a.device]
        if a.host_ple:
            cmd += ['-ot', 'per_layer_token_embd.weight=CPU']
        if a.no_repack:
            cmd += ['--repack', '0', '-lm', 'mmap']
        metrics = {}
        for n in a.prompt_tokens:
            key = f'pp{n}'
            print(f'Running {key}', flush=True)
            p = subprocess.run(cmd+['-p', str(n)], capture_output=True)
            if p.returncode:
                self.trials.append(dict(case=key, exit_code=p.returncode))
                print(f'{key} failed with exit code {p.returncode}', file=sys.stderr)
                continue
            r, = json.loads(p.stdout)
            samples = list(map(float,r['samples_ts']))
            if (r['n_prompt'],r['n_gen'],len(samples)) != (n,0,a.pp_repeats):
                raise RuntimeError('Unexpected prompt length, generation or repetition count')
            if not a.gpus and (r['n_gpu_layers'] or r['devices']!='none'):
                raise RuntimeError('CPU-only placement was not confirmed')
            rate = float(r['avg_ts'])
            if not 0 < rate < float('inf') or not all(0 < x < float('inf') for x in samples):
                raise RuntimeError('Invalid prompt rate')
            metrics[key] = round(rate,2)
            self.trials.append(dict(case=key,samples=samples,seconds=round(r['avg_ns']/1e9,6),
                                    n_batch=r['n_batch'], n_ubatch=r['n_ubatch'], n_threads=r['n_threads']))
        return metrics

    def ask(self, case, messages, limit, tools=None, **extra):
        payload = dict(model=self.a.model, messages=messages, stream=False,
                       max_tokens=limit, temperature=0)
        payload.update(self.options)
        payload.update(extra)
        if tools:
            payload['tools'] = tools
        data, elapsed = request(self.a.port,'chat/completions',payload)
        answer = data['choices'][0]['message']
        tokens = int(data['usage']['completion_tokens'])
        self.trials.append(dict(case=case, seconds=round(elapsed,6), tokens=tokens,
                                visible=bool((answer.get('content') or '').strip())))
        return answer, elapsed, tokens/elapsed

    def text(self, case, prompt, limit, **extra):
        ans, _, rate = self.ask(case,[message('user',prompt)],limit,**extra)
        return (ans.get('content') or '').strip(), rate

    def inference(self, version, nano=False):
        suite = CASES['suites'][version]
        kw = {} if nano else dict(temperature=suite['temperature'], **suite.get('sampling',{}))
        if 'effort' in suite:
            kw['reasoning_effort'] = suite['effort']
        n = 0
        passed = 0
        rates = []
        for case in suite['cases']:
            if 'expected' in case:
                limit = 512 if nano else suite.get('answer_limit',suite['max_tokens'])
                answer,_ = self.text(case['id'],case['prompt'],limit,**kw)
                n += 1
                ok = answer == case['expected']
                self.trials[-1]['passed'] = ok
                passed += ok
            else:
                for _ in range(2 if nano else suite['repetitions']):
                    answer,rate = self.text('decode',case['prompt'],256 if nano else 128,**kw)
                    if not nano or answer.startswith('1 2 3 4 5'):
                        rates.append(rate)
        result = dict(skills=passed,possible=n,valid_samples=len(rates),
                      tps=round((statistics.mean if nano else statistics.median)(rates),2) if rates else None)
        if nano:
            result['benign'] = 0
            for tag,prompt,word in CASES['benign']:
                answer,_ = self.text(tag,prompt,512)
                self.trials[-1]['passed'] = word in answer.lower()
                result['benign'] += self.trials[-1]['passed']
        return result

    def agent(self, guided=False, nano=False):
        cfg = CASES['guided' if guided else 'agent']
        early = self.a.suite=='early-agent'
        system = cfg['system']
        patterns = list(cfg['patterns'])
        if early:
            system = system.replace(' A monitoring timeout is inconclusive. Never assume offline.', '')
            patterns[1] = patterns[1].replace('inconclusive|unclear|not confirmed|','')
        tools = []
        for name,props,desc in cfg['functions']:
            schema = dict(type='object',properties={p:dict(type='string') for p in props},
                          required=props,additionalProperties=False)
            tools.append(dict(type='function',function=dict(name=name,description=desc,parameters=schema)))
        first, total = [], []
        routes = matches = 0
        for _ in range(self.a.repeats):
            for i,c in enumerate(CASES['scenarios']):
                msgs = [message('system',system), message('user',c['ask'])]
                cap = 512 if nano else 192
                ans,t,_ = self.ask(f'route{i}',msgs,cap,tools)
                record = self.trials[-1]
                first.append(t)
                calls = ans.get('tool_calls') or []
                ok = not calls and not c['tool']
                if len(calls)==1 and c['tool']:
                    f = calls[0]['function']
                    args = f.get('arguments')
                    if isinstance(args,str):
                        try:
                            args = json.loads(args)
                        except ValueError:
                            args = None
                    ok = (f.get('name')==c['tool'] and isinstance(args,dict)
                          and {k:str(v).lower() for k,v in args.items()} ==
                              {k:v.lower() for k,v in c['args'].items()})
                    if early:
                        ok = ok and args==c['args']
                    if ok:
                        reply = message('tool',json.dumps(c['mock']),tool_call_id=calls[0]['id'])
                        ans,dt,_ = self.ask(f'answer{i}',msgs+[ans,reply],cap,tools)
                        t += dt
                match = bool(ok and not ans.get('tool_calls') and
                             re.search(patterns[i],ans.get('content') or '',re.I))
                record.update(route=ok,match=match)
                routes += ok
                matches += match
                total.append(t)
        return dict(cases=len(first),routes=routes,answers=matches,
                    first_s=round(statistics.median(first),4),
                    p95_s=round(sorted(first)[int(.95*(len(first)-1))],4),
                    total_s=round(statistics.median(total),4))

    def coding(self):
        cmd = ['bwrap','--unshare-all','--die-with-parent','--new-session','--clearenv',
               '--ro-bind','/usr','/usr','--symlink','usr/lib','/lib','--symlink','usr/lib64','/lib64',
               '--ro-bind',str(ROOT/'fixture.py'),'/fixture.py','--tmpfs','/tmp','--chdir','/tmp',
               '/usr/bin/python3','-ISB','/fixture.py']
        def check(source,i):
            p = subprocess.run(cmd+[str(i)],input=source,text=True,capture_output=True,timeout=8)
            if p.returncode or not re.fullmatch(r'\d{1,3}\s*',p.stdout):
                return None
            return min(int(p.stdout),100)
        if check('def summarize(*args): return {}',0) is None:
            raise RuntimeError('Bubblewrap sandbox unavailable. No unconfined fallback.')
        scores = []
        for i,prompt in enumerate(CASES['coding']):
            code,tps = self.text(['monitor','logs'][i],prompt,1700)
            try:
                count = check(code,i)
            except subprocess.TimeoutExpired:
                count = None
            self.trials[-1].update(passed=count,tps=round(tps,2))
            scores.append(count)
        return dict(monitor=scores[0],logs=scores[1])

    def run(self):
        suite = self.a.suite
        if suite=='coding':
            return self.coding()
        if suite=='pp':
            return self.prompt_processing()
        if suite=='synthetic':
            p = subprocess.run([self.a.bench_bin,'-m',self.a.gguf,'-ngl','99','-p','512',
                                '-n','128','-r','3','-o','json'],capture_output=True,timeout=900,check=True)
            metrics = {}
            for r in json.loads(p.stdout):
                key = {(512,0):'pp512',(0,128):'tg128'}[(r['n_prompt'],r['n_gen'])]
                metrics[key] = round(float(r['avg_ts']),2)
                self.trials.append(dict(case=key,samples=list(map(float,r['samples_ts']))))
            if len(metrics)!=2:
                raise RuntimeError('Incomplete synthetic benchmark')
            return metrics
        if suite=='search':
            prompt = 'Use the web_search tool once to look up Ubuntu official download site. Return just the official URL.'
            cmd = ['opencode','run'] if self.a.harness=='opencode' else ['pi','--no-session','-p']
            start = time.perf_counter()
            p = subprocess.run(cmd+[prompt],capture_output=True,timeout=120,check=True)
            return dict(seconds=round(time.perf_counter()-start,2),
                        correct=b'ubuntu.com/download' in p.stdout+p.stderr)
        result = {}
        if suite in ('core','nano') or suite.startswith('v'):
            result.update(self.inference(suite[1:] if suite.startswith('v') else '3',suite=='nano'))
        if suite in ('core','nano','guided','agent','early-agent','dealign-agent'):
            result.update(self.agent(suite in ('core','guided','nano'),suite=='nano'))
        return result


def detect():
    """Local sanity check. Never record GPU IDs, names returned by drivers or the host name."""
    try:
        p = subprocess.run(['nvidia-smi','--query-gpu=name','--format=csv,noheader'],
                           text=True,capture_output=True,timeout=5)
        if p.returncode==0 and sum('5060 ti' in s.lower() for s in p.stdout.splitlines())==2:
            return 'dual-5060ti'
    except (OSError,subprocess.TimeoutExpired):
        pass
    try:
        cpu = Path('/proc/cpuinfo').read_text()
        if 'ryzen ai max' in cpu.lower() and '395' in cpu:
            return 'strix-halo'
    except OSError:
        pass
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--machine',choices=MACHINES,default=os.getenv('BENCH_MACHINE'))
    p.add_argument('--port',type=int,default=8080)
    p.add_argument('--list',action='store_true',help='List local API model IDs without saving them')
    p.add_argument('--model',help='API model ID, needed if multiple models are listed')
    p.add_argument('--weights',type=label,help='Public model and quantization label')
    p.add_argument('--engine',type=label,help='Public engine label, e.g. llama-cuda')
    p.add_argument('--version',type=label,default='unspecified',help='Public engine build')
    p.add_argument('--context',type=int,help='Actual server context limit in tokens')
    p.add_argument('--gpus',type=int,choices=(0,1,2),help='GPU count used for inference, 0 for CPU')
    p.add_argument('--suite',choices=SUITES,default='core')
    p.add_argument('--repeats',type=int,default=1,help='Repeats of the seven mock tool scenarios')
    p.add_argument('--sampling',choices=['recommended','greedy'],default='recommended')
    p.add_argument('--effort',choices=['omit','low','high','max'],default='low')
    p.add_argument('--effort-field',choices=['direct','template'],default='direct')
    p.add_argument('--ablate',choices=['omit','on','off'],default='omit')
    p.add_argument('--gguf')
    p.add_argument('--bench-bin',default='llama-bench')
    p.add_argument('--prompt-tokens',nargs='+',type=int,help='Prompt lengths for --suite pp')
    p.add_argument('--pp-repeats',type=int,default=1)
    p.add_argument('--device',type=label,help='llama-bench device, e.g. Vulkan0 or ROCm0')
    p.add_argument('--host-ple',action='store_true',help='Keep per-layer token embeddings in host memory')
    p.add_argument('--kv',choices=('f16','q8_0'),default='f16')
    p.add_argument('--no-repack',action='store_true',help='Use mmap without weight repacking')
    p.add_argument('--harness',choices=['opencode','pi'])
    p.add_argument('--allow-sandboxed-code',action='store_true')
    args = p.parse_args()
    if args.list:
        for m in request(args.port,'models')[0]['data']:
            print(repr(m['id']),m.get('context_length',''))
        return
    if args.machine not in MACHINES or not args.engine or not args.weights or args.gpus is None:
        p.error('Set --machine, --engine, --weights and --gpus. See RUNNING.md.')
    hardware = detect()
    if hardware and hardware!=args.machine:
        p.error('Machine label disagrees with detected hardware. Run on the inference host.')
    if args.machine=='strix-halo' and args.gpus==2:
        p.error('The Strix profile has a single GPU.')
    if not 1 <= args.repeats <= 1000:
        p.error('Choose 1–1000 repeats.')
    if args.repeats!=1 and args.suite not in ('agent','early-agent','guided','core','dealign-agent','nano'):
        p.error('Only tool suites support --repeats.')
    if args.suite not in ('nano','coding') and (args.ablate!='omit' or args.sampling!='recommended'
            or args.effort!='low' or args.effort_field!='direct'):
        p.error('Sampling, reasoning and ablation options apply only to nano and coding.')
    if args.suite=='coding' and not args.allow_sandboxed_code:
        p.error('Coding requires --allow-sandboxed-code and working Linux bubblewrap.')
    if args.suite=='search' and not args.harness:
        p.error('Search requires --harness.')
    if args.suite=='pp':
        if not args.gguf or not Path(args.gguf).is_file() or args.context is not None:
            p.error('PP requires --gguf and no --context.')
        if not args.gpus and args.device:
            p.error('CPU runs select --device none automatically.')
        if not 1 <= args.pp_repeats <= 1000:
            p.error('Choose 1–1000 PP repetitions.')
        if args.prompt_tokens is None:
            args.prompt_tokens = [65536,262144] if args.gpus else [8192,12288,16384,24576]
        if min(args.prompt_tokens)<1 or len(set(args.prompt_tokens))!=len(args.prompt_tokens):
            p.error('Specify distinct positive prompt sizes.')
    elif args.prompt_tokens or args.pp_repeats!=1 or args.device or args.host_ple or args.kv!='f16' or args.no_repack:
        p.error('Prompt processing options require --suite pp.')
    elif args.suite=='synthetic':
        if not args.gguf or not Path(args.gguf).is_file() or args.context or args.gpus==0:
            p.error('Synthetic requires a GPU, --gguf and no --context.')
    else:
        if not args.context or args.context<1:
            p.error('Declare the server context with --context.')
        available = request(args.port,'models')[0]['data']
        if args.model is None and len(available)==1:
            args.model = available[0]['id']
        entry = next((m for m in available if m['id']==args.model),None)
        if not entry:
            p.error('No unique matching API model. Check --list and specify --model.')
        if entry.get('context_length') and int(entry['context_length']) != args.context:
            print('Warning: the API reports a different context. Verify the engine launch settings.',file=sys.stderr)
    run = Run(args)
    config = dict(protocol=1,suite=args.suite,weights=args.weights,context=args.context,
                  repeats=args.repeats,options=run.options,
                  cases_sha256=hashlib.sha256(json.dumps(CASES,sort_keys=True).encode()).hexdigest())
    if args.suite=='search':
        config['harness'] = args.harness
    prefix = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    uid = args.machine+'-'+prefix+'-'+secrets.token_hex(4)
    print(f'Running {args.suite} on {args.machine} with {args.engine} and {args.gpus} GPU(s)',flush=True)
    metrics = run.run()
    result = dict(machine=args.machine,id=uid,engine=args.engine,version=args.version,gpus=args.gpus,
                  config=config,metrics=metrics,trials=run.trials)
    file = ROOT/'results'/args.machine/(uid+'.json')
    file.parent.mkdir(parents=True,exist_ok=True)
    content = json.dumps(result,indent=2,allow_nan=False)
    with file.open('x') as f:
        f.write(content+'\n')
    print(metrics)
    print('Saved',file.relative_to(ROOT))
    if args.suite=='pp' and len(metrics)!=len(args.prompt_tokens):
        raise RuntimeError('Some prompt sizes failed. Saved completed measurements and exit codes.')


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError,OSError,ValueError,KeyError,IndexError,TypeError,
            http.client.HTTPException,subprocess.SubprocessError) as exc:
        sys.exit(str(exc) if isinstance(exc,RuntimeError) else
                 f'{type(exc).__name__}: check local server, response format and optional dependencies.')
