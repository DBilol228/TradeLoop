import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from fastapi import HTTPException
from app.services import runtime_state as state


class RuntimeStateTests(unittest.TestCase):
    def setUp(self):
        temporary=tempfile.TemporaryDirectory(prefix='tradeloop_shared_state_')
        self.addCleanup(temporary.cleanup)
        path_patch=patch.object(state,'STATE_PATH',Path(temporary.name)/'runtime.sqlite3')
        path_patch.start();self.addCleanup(path_patch.stop)

    def test_limit_is_atomic_across_independent_processes_and_restarts(self):
        code='''import json,sys
from pathlib import Path
from fastapi import HTTPException
from app.services import runtime_state as state
state.STATE_PATH=Path(sys.argv[1])
codes=[]
for _ in range(5):
    try:state.check_limits([('same-account',5,900,0)],'limited');codes.append(200)
    except HTTPException as error:codes.append(error.status_code)
print(json.dumps(codes))
'''
        def worker(_):
            result=subprocess.run([sys.executable,'-B','-c',code,str(state.STATE_PATH)],cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True,check=True,timeout=30)
            return json.loads(result.stdout)
        with ThreadPoolExecutor(max_workers=2) as pool:
            codes=sum(list(pool.map(worker,range(2))),[])
        self.assertEqual(codes.count(200),5);self.assertEqual(codes.count(429),5)
        self.assertEqual(worker(0),[429]*5,'New process must retain earlier counters')

    def test_lease_expiry_and_owner_safe_release(self):
        rules=[('ai',20,60,0)]
        with patch.object(state.time,'time',return_value=1000):
            first=state.check_limits(rules,'limited','active')
        with patch.object(state.time,'time',return_value=1121):
            second=state.check_limits(rules,'limited','active')
            state.release_lease('active',first)
            with self.assertRaises(HTTPException):state.check_limits(rules,'limited','active')
            state.release_lease('active',second)
            state.check_limits(rules,'limited','active')

    def test_cache_ttl_normalization_and_scope(self):
        key=state.cache_key(1,'model',' Laptop  ')
        self.assertEqual(key,state.cache_key(1,'model','laptop'))
        self.assertNotEqual(key,state.cache_key(2,'model','laptop'))
        self.assertNotEqual(key,state.cache_key(1,'new-model','laptop'))
        with patch.object(state.time,'time',return_value=1000):
            state.save_terms(key,['laptop','MacBook'])
            self.assertEqual(state.cached_terms(key),['laptop','MacBook'])
        with patch.object(state.time,'time',return_value=1601):
            self.assertIsNone(state.cached_terms(key))

    def test_no_partial_charge_when_another_rule_rejects(self):
        with patch.object(state.time,'time',return_value=1000):
            state.check_limits([('account',1,900,0)],'limited')
            with self.assertRaises(HTTPException):state.check_limits([('ip',1,900,0),('account',1,900,0)],'limited')
            state.check_limits([('ip',1,900,0)],'limited')

    def test_unavailable_limiter_returns_sanitized_service_error(self):
        with patch.object(state,'STATE_PATH',state.STATE_PATH.parent), self.assertLogs(state.logger,level='WARNING'):
            with self.assertRaises(HTTPException) as error:state.check_limits([('account',1,60,0)],'limited')
        self.assertEqual(error.exception.status_code,503)
        self.assertEqual(error.exception.detail,'runtime_state_unavailable')
