"""Offline acceptance tests. No measurements from these tests enter the repository."""
import contextlib
import http.server
import io
import json
import os
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

import bench
import compare
import overview


class API(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass

    def send(self,obj):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(obj).encode())

    def do_GET(self):
        self.send({'data':[{'id':'private-test-id'}]})

    def do_POST(self):
        req=json.loads(self.rfile.read(int(self.headers['content-length'])))
        self.server.requests.append(req)
        reply = 'private-response'
        for suite in bench.CASES['suites'].values():
            for c in suite['cases']:
                if c['prompt']==req['messages'][-1]['content']:
                    reply=c.get('expected','1 2 3 4 5 6')
        self.send(dict(usage=dict(completion_tokens=8),choices=[dict(
            message=dict(role='assistant',content=reply))]))


class Tests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.api=http.server.HTTPServer(('127.0.0.1',0),API)
        self.api.requests=[]
        threading.Thread(target=self.api.serve_forever,daemon=True).start()
        self.addCleanup(self.api.server_close)
        self.addCleanup(self.api.shutdown)

    def run_cli(self,machine,*args):
        argv=['bench.py','--machine',machine,'--weights','Qwen2.5-7B-Instruct-Q4_K_M',
              '--context','4096','--engine','test','--port',str(self.api.server_port),
              '--gpus','2' if machine=='dual-5060ti' else '1',*args]
        with patch.object(bench,'ROOT',self.root),patch.object(bench,'detect',return_value=machine),\
                patch('sys.argv',argv),patch.dict(os.environ,BENCH_API_KEY='private-test-key'),\
                contextlib.redirect_stdout(io.StringIO()):
            bench.main()

    def test_comparison(self):
        for machine in bench.MACHINES:
            self.run_cli(machine,'--suite','v3')
        self.run_cli('dual-5060ti','--suite','v3')
        runs=list(compare.load_results(self.root))
        self.assertEqual(len(runs),3)
        self.assertEqual(len({r['id'] for r in runs}),3)
        for r in runs:
            self.assertEqual(r['metrics']['skills'],5)
            self.assertNotIn('private-',json.dumps(r))
        arch=next(r for r in compare.references() if r['id']=='I13')
        self.assertEqual(runs[0]['config'],arch['config'])
        text=compare.report([arch,*runs])
        self.assertEqual(text.count('### '),1)
        self.assertIn('dual-5060ti',text)
        self.assertIn('strix-halo',text)
        f=next(self.root.rglob('*.json'))
        obj=json.loads(f.read_text())
        obj['machine']='invalid'
        f.write_text(json.dumps(obj))
        with self.assertRaises(ValueError):
            list(compare.load_results(self.root))

    def test_likely_matches_stay_separate(self):
        text=compare.likely(compare.load_results())
        for rid in ('I25','A23','I20','A18','I31','A31','I33','A33'):
            self.assertIn(f'| {rid} |',text)
            self.assertNotIn(rid,{r['id'] for r in compare.references()})
        self.assertIn('dual-5060ti',text)

    def test_overview_keeps_prompt_sizes_and_gpu_counts_separate(self):
        base = dict(machine='dual-5060ti', engine='llama-cuda', gpus=2)
        def run(uid, suite, **metrics):
            return dict(base, id=uid, config=dict(weights='Example-Q4', suite=suite), metrics=metrics)

        records = [
            run('1', 'synthetic', pp512=200, tg128=30),
            run('3', 'pp', pp4096=120, pp65536=80),
            run('2', 'pp', pp65536=70, pp262144=20),
            dict(run('4', 'synthetic', pp512=150, tg128=15), gpus=1),
            run('5', 'v3', skills=3, possible=5, tps=36),
        ]
        note = dict(base, model='Example-Q4', note='Local tools')
        with patch.object(overview, 'rows', side_effect=lambda name: [note] if name == 'use-cases' else []):
            text = overview.overview(records)
        self.assertIn('| Example-Q4 | llama-cuda | 2 | 200.00 | 30.00 | 120.00 | 80.00 | 20.00 | 36.00 | Local tools |', text)
        self.assertIn('| Example-Q4 | llama-cuda | 1 | 150.00 | 15.00 | — | — | — | — |', text)

    def test_nano(self):
        self.run_cli('dual-5060ti','--suite','nano','--ablate','on')
        for req in self.api.requests:
            self.assertTrue(req['ablate'])
            for k,v in bench.RECOMMENDED.items():
                self.assertEqual(req[k],v)
        r=next(compare.load_results(self.root))
        self.assertEqual(r['metrics']['valid_samples'],2)
        self.assertEqual(r['metrics']['cases'],7)

    def test_core(self):
        self.run_cli('dual-5060ti')
        r=next(compare.load_results(self.root))
        self.assertEqual(r['metrics']['cases'],7)
        self.assertEqual(r['metrics']['possible'],5)
        self.assertEqual(len(r['trials']),15)

    def test_prompt_processing(self):
        model = self.root/'private-model.gguf'
        model.touch()
        argv = ['bench.py','--machine','strix-halo','--weights','Qwen2.5-7B-Instruct-Q4_K_M',
                '--engine','llama-cpu','--gpus','0','--gguf',str(model),'--suite','pp',
                '--prompt-tokens','8192','65536','--no-repack']
        def run(cmd, **kwargs):
            self.assertIn('none',cmd)
            self.assertEqual(cmd[cmd.index('-ngl')+1],'0')
            self.assertEqual(cmd[cmd.index('-n')+1],'0')
            if cmd[-1]=='65536':
                return subprocess_result(1,b'')
            sample = dict(n_prompt=8192,n_gen=0,devices='none',n_gpu_layers=0,avg_ts=1024,
                          samples_ts=[1024],avg_ns=8000000000,n_batch=2048,n_ubatch=512,n_threads=16)
            return subprocess_result(0,json.dumps([sample]).encode())
        from types import SimpleNamespace
        def subprocess_result(code, stdout):
            return SimpleNamespace(returncode=code,stdout=stdout)
        with patch.object(bench,'ROOT',self.root),patch.object(bench,'detect',return_value='strix-halo'),\
                patch('sys.argv',argv),patch.object(bench.subprocess,'run',side_effect=run),\
                contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError,'Some prompt sizes failed'):
                bench.main()
        result=next(compare.load_results(self.root))
        self.assertEqual(result['metrics'],{'pp8192':1024})
        self.assertEqual(result['trials'][1],{'case':'pp65536','exit_code':1})
        self.assertNotIn('private-',json.dumps(result))
        self.assertIn('PP8192 1024 tok/s',compare.report([result]))


if __name__=='__main__':
    unittest.main()
