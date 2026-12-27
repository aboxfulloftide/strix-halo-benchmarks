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


if __name__=='__main__':
    unittest.main()
