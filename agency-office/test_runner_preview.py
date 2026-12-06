import json,tempfile,threading,unittest,urllib.request,urllib.error,sqlite3
from contextlib import contextmanager
from pathlib import Path
import browser_fixture,server
from omni_task_runner import Engine
try:from runner_preview import RunnerHandler,source_lookup
except ImportError:RunnerHandler=None

class RunnerHTTPTests(unittest.TestCase):
 def setUp(self):self.assertIsNotNone(RunnerHandler,'Runner Owner endpoints missing')
 @contextmanager
 def running(self):
  with browser_fixture.fixture(0) as listener:
   listener.RequestHandlerClass=RunnerHandler
   listener.runner=Engine(server.office.DB,source_lookup,lambda *args:None,lambda job:False,mode='offline-fixture',db_source=source_lookup)
   thread=threading.Thread(target=listener.serve_forever);thread.start()
   try:yield listener
   finally:listener.runner.close();listener.shutdown();thread.join()
 def req(self,listener,path,body=None,owner=True,origin=True):
  base='http://127.0.0.1:'+str(listener.server_port);headers={'Content-Type':'application/json'}
  if owner:headers['X-Office-Owner']=browser_fixture.FIXTURE_KEY
  if origin:headers['Origin']=base
  request=urllib.request.Request(base+path,data=None if body is None else json.dumps(body).encode(),headers=headers)
  try:
   with urllib.request.urlopen(request) as r:return r.status,json.load(r)
  except urllib.error.HTTPError as e:
   try:return e.code,json.load(e)
   finally:e.close()
 def test_auth_origin_and_no_paid_or_media_grant(self):
  with self.running() as listener:
   self.assertEqual(self.req(listener,'/api/office/runner',owner=False)[0],403)
   self.assertEqual(self.req(listener,'/api/office/runner',{'action':'start-demo'},origin=False)[0],403)
   self.assertEqual(self.req(listener,'/api/office/runner',{'action':'start-demo','paid':True})[0],400)
   self.assertEqual(self.req(listener,'/api/office/creators',{'action':'generate'})[0],403)
 def test_start_replay_is_idempotent_and_stop_available(self):
  with self.running() as listener:
   code,first=self.req(listener,'/api/office/runner',{'action':'start-demo'})
   self.assertEqual(code,200)
   code,again=self.req(listener,'/api/office/runner',{'action':'start-demo'})
   self.assertEqual(first['id'],again['id'])
   code,stopped=self.req(listener,'/api/office/runner',{'action':'stop','id':first['id']})
   self.assertEqual((code,stopped['status']),(200,'Stopped'))
 def test_creator_rule_survives_read_and_cannot_enable_itself(self):
  with self.running() as listener:
   rule=dict(name='Draft visual',seat='',capability='image_generation',instructions='Use synthetic public briefs.',model='',inputs='Public brief',output='PNG',reviewer='',tools=[],limit=1)
   code,result=self.req(listener,'/api/office/creators',dict(action='save',rule=rule))
   self.assertEqual(code,200);self.assertFalse(result['enabled'])
   self.assertEqual(len(self.req(listener,'/api/office/creators')[1]['rules']),1)
   self.assertEqual(self.req(listener,'/api/office/creators',dict(action='save',rule=dict(rule,enabled=True)))[0],400)
 def test_owner_task_start_is_consent_bound_idempotent_and_stoppable(self):
  from test_owner_task import example
  with self.running() as listener:
   payload=dict(action='start-task',task=example(),request_id='owner-http-task-001')
   self.assertEqual(self.req(listener,'/api/office/runner',dict(payload,paid=True))[0],400)
   self.assertEqual(self.req(listener,'/api/office/runner',dict(payload,task=dict(example(),consent=False)))[0],400)
   code,first=self.req(listener,'/api/office/runner',payload);self.assertEqual(code,200)
   code,again=self.req(listener,'/api/office/runner',payload);self.assertEqual(first['id'],again['id'])
   self.assertEqual(self.req(listener,'/api/office/runner',dict(payload,task=dict(example(),title='Changed')))[0],400)
   self.assertEqual(self.req(listener,'/api/office/runner',dict(action='stop',id=first['id']))[1]['status'],'Stopped')
 def test_daily_limit_rejection_creates_no_orphan_source(self):
  from test_owner_task import example
  with self.running() as listener:
   for i in range(4):
    code,job=self.req(listener,'/api/office/runner',dict(action='start-task',task=example(),request_id='owner-daily-task-00'+str(i)))
    self.assertEqual(code,200)
    self.req(listener,'/api/office/runner',dict(action='stop',id=job['id']))
   self.assertEqual(self.req(listener,'/api/office/runner',dict(action='start-task',task=example(),request_id='owner-daily-task-005'))[0],400)
   with sqlite3.connect(server.office.DB) as db:self.assertEqual(db.execute('SELECT COUNT(*) FROM runs').fetchone()[0],4)

if __name__=='__main__':unittest.main()
