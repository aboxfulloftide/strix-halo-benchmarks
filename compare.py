"""Render matched benchmark groups without combining distinct configurations."""
import csv
from collections import defaultdict
import json
from pathlib import Path
import statistics

from bench import ROOT, MACHINES, label

ARCHIVE_CASES = '985a47d247bbd36451a87af7c22fededbb52ac8508e980ed6d1b25609dc3ecb8'


def references():
    """Use only archived rows with a known 4K setup and matching test protocol."""
    for name in ('inference','agents'):
        with (ROOT/'data'/f'{name}.csv').open() as fp:
            for r in csv.DictReader(fp):
                if r['id'] not in ('I13','I14','I15','I16','A11','A12','A13','A14'):
                    continue
                if r['machine']!='strix-halo':
                    raise ValueError('Unexpected archive machine')
                if name=='inference':
                    metrics = dict(tps=float(r['decode_wall_tps']),skills=int(r['correct']),
                                   possible=int(r['possible']))
                    suite,repeats='v3',1
                else:
                    metrics = dict(answers=int(r['answer_matches']),routes=int(r['routes']),
                                   cases=int(r['requests']),first_s=float(r['median_first_s']))
                    suite,repeats=r['prompt'],metrics['cases']//7
                weights = {'Qwen2.5-7B-Q4_K_M':'Qwen2.5-7B-Instruct-Q4_K_M',
                           'Qwen4-35B-UD-Q4_K_XL':'Qwen4-35B-A3B-UD-Q4_K_XL'}[r['model']]
                engine = {'vulkan':'llama-vulkan','hip':'llama-hip','gufo':'gufo'}[r['engine']]
                config = dict(protocol=1,suite=suite,weights=weights,context=4096,repeats=repeats,
                              options={},cases_sha256=ARCHIVE_CASES)
                yield dict(machine='strix-halo',engine=engine,gpus=1,config=config,metrics=metrics,
                           id=r['id'],version='0.44.0' if engine=='gufo' else 'b13590')


def load_results(root=ROOT):
    for file in sorted((root/'results').glob('*/*.json')):
        r = json.loads(file.read_text())
        machine = r['machine']
        if (machine not in MACHINES or file.parent.name!=machine or file.stem!=r['id']
                or not file.stem.startswith(machine+'-')):
            raise ValueError(f'Conflicting machine or run ID in {file.name}')
        for value in (r['engine'],r['version'],r['config']['weights']):
            label(value)
        yield r


def describe(metrics):
    def avg(k):
        vals=[m[k] for m in metrics if m.get(k) is not None]
        return f'{round(statistics.median(vals),4):.10g}' if vals else '—'
    fields=[]
    if 'tps' in metrics[0]:
        fields.append(f"{avg('tps')} tok/s")
    if 'skills' in metrics[0]:
        fields.append(f"{avg('skills')}/{avg('possible')} skills")
    if 'cases' in metrics[0]:
        fields.append(f"{avg('answers')}/{avg('cases')} answers")
        fields.append(f"{avg('first_s')} s first")
    if 'monitor' in metrics[0]:
        fields.append(f"{avg('monitor')} and {avg('logs')} /100")
    if 'tg128' in metrics[0] and 'pp512' in metrics[0]:
        fields.append(f"PP {avg('pp512')} · TG {avg('tg128')} tok/s")
    else:
        lengths = sorted({k for m in metrics for k in m if k.startswith('pp')},key=lambda k:int(k[2:]))
        fields.extend(f"{k.upper()} {avg(k)} tok/s" for k in lengths)
        if not fields:
            fields.append('No completed measurements')
    if 'seconds' in metrics[0]:
        fields.append(f"{avg('seconds')} s · {sum(m['correct'] for m in metrics)}/{len(metrics)} correct")
    return ', '.join(fields)


def report(records):
    groups=defaultdict(lambda:defaultdict(list))
    for r in records:
        key=json.dumps(r['config'],sort_keys=True)
        groups[key][r['machine'],r['engine'],r['version'],r['gpus']].append(r)
    blocks=['## Machine comparison',
            'Rows in a group share the declared weights, test protocol, context, repeats and request settings. Compare engine builds and GPU counts separately. Values are medians across runs, except search success counts. A missing machine has no submitted measurement for that configuration.']
    for key,combos in sorted(groups.items()):
        c=json.loads(key)
        title=f"### {c['weights']} · {c['suite']} · {c['context'] or 'native'} · ×{c['repeats']}"
        blocks.append(title)
        extra = (' · '+c['harness']) if 'harness' in c else ''
        blocks.append(f"Protocol {c['protocol']} · cases `{c['cases_sha256'][:10]}`{extra} · overrides `{json.dumps(c['options'],sort_keys=True)}`")
        lines=['| Machine | Engine | Build | GPUs used | Results | Runs |',
               '|---|---|---|---:|---|---|']
        for (machine,engine,version,gpus),runs in sorted(combos.items(),key=lambda x:(MACHINES.index(x[0][0]),x[0][1:])):
            ids=[]
            for r in runs:
                rid=r['id']
                ids.append(rid if len(rid)==3 else f'[{rid[-8:]}](results/{machine}/{rid}.json)')
            lines.append(f"| {machine} | {engine} | {version} | {gpus} | {describe([r['metrics'] for r in runs])} | {', '.join(ids)} |")
        blocks.append('\n'.join(lines))
    return '\n\n'.join(blocks)



# Same weights and suite as a dual-5060ti run, but the archive did not record the context.
LIKELY = {'Qwen3.8-27B-UD-Q4_K_XL':('v3','agent'),'Muse-Glimmer-1.5-30B-UD-Q4_K_XL':('v4','agent'),
          'Nano-95B-UD-Q4_K_XL':('v3','agent'),'Qwen3.8-Flash-Next-UD-IQ3_XXS':('v3','agent'),
          'Qwen4-35B-A3B-UD-Q4_K_XL-Cyber':('v3','agent'),'Qwen4-35B-dealign-Q4_K_M':('v6','dealign-agent')}
ARCHIVE_NAMES = {'Nano-95B-UD-Q4_K_XL':'Nano 95B-UD-Q4_K_XL','Qwen3.8-Flash-Next-UD-IQ3_XXS':'Qwen3.8 Flash 125B-UD-IQ3_XXS',
                 'Qwen4-35B-A3B-UD-Q4_K_XL-Cyber':'Qwen4 35B UD-Q4_K_XL + Cyber','Qwen4-35B-dealign-Q4_K_M':'Qwen4 35B dealign Q4_K_M'}


def likely(records):
    """List archived rows beside portable runs without claiming matched settings."""
    lines=['| Model | Suite | Machine | Engine | Build | GPUs used | Results | Run |',
           '|---|---|---|---|---|---:|---|---|']
    archive=defaultdict(list)
    for name in ('inference','agents'):
        with (ROOT/'data'/f'{name}.csv').open() as fp:
            for r in csv.DictReader(fp):
                archive[r['model'],'v'+r['suite'] if name=='inference' else r['prompt']].append(r)
    # The dealign comparison used 65,536 tokens on both machines.
    records=[r for r in records if r['config']['context']==(65536 if 'dealign' in r['config']['weights'] else 4096)]
    for weights,suites in LIKELY.items():
        for suite in suites:
            for r in archive[ARCHIVE_NAMES.get(weights,weights),suite]:
                if 'decode_wall_tps' in r:
                    m=dict(tps=float(r['decode_wall_tps']),skills=int(r['correct']),possible=int(r['possible']))
                else:
                    m=dict(answers=int(r['answer_matches']),cases=int(r['requests']),first_s=float(r['median_first_s']))
                engine={'vulkan':'llama-vulkan','hip':'llama-hip'}.get(r['engine'],r['engine'])
                lines.append(f"| {weights} | {suite} | {r['machine']} | {engine} | — | 1 | {describe([m])} | {r['id']} |")
            for r in records:
                if (r['config']['weights'],r['config']['suite'])==(weights,suite):
                    link=f"[{r['id'][-8:]}](results/{r['machine']}/{r['id']}.json)"
                    lines.append(f"| {weights} | {suite} | {r['machine']} | {r['engine']} | {r['version']} | {r['gpus']} | {describe([r['metrics']])} | {link} |")
    return '\n'.join(lines)


if __name__=='__main__':
    print(report([*references(),*load_results()]))
