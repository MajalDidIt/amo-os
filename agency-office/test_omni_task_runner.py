import json,sqlite3,tempfile,time,unittest
from pathlib import Path
try:from omni_task_runner import Engine
except ImportError:Engine=None

class RunnerTests(unittest.TestCase):
 def setUp(self):
  self.assertIsNotNone(Engine,'Actual task runner missing')
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.source=dict(id='synthetic-source',revision=0,status='Worker')
  self.calls=[]
  def transport(job,messages,schema,active,dispatched):
   if not active():raise PermissionError('Stopped')
   self.calls.append(job['seat']);dispatched()
   if job['seat']=='design/worker-9':data=dict(name='Cedar Coordinator',role='Internal project coordinator',summary='Supports internal coordination.',next_step='Ask internal QA to review this draft.')
   elif job['seat']=='qa/worker-9':data={'findings':[]}
   elif job['seat']=='design/observer':data={'position':'recommend','note':'Matches the approved facts.','findings':[]}
   else:data={'position':'hold','note':'Human QA and Owner review remain required.'}
   return dict(content=data,model=job['model'],usage=dict(prompt_tokens=20,completion_tokens=30),connection='synthetic-fixture',elapsed=0,provenance='offline-fixture')
  self.engine=Engine(Path(self.tmp.name)/'ledger.sqlite',lambda identity:dict(self.source),transport,lambda job:True,mode='offline-fixture')
  self.addCleanup(self.engine.close)
 def wait(self,identity,status):
  end=time.monotonic()+3
  while time.monotonic()<end:
   job=self.engine.get(identity)
   if job['status'] in status:return job
   time.sleep(.01)
  self.fail('Runner did not reach expected state')
 def test_real_state_machine_orders_handoffs_without_formal_qa_approval(self):
  job=self.engine.start(self.source);job=self.wait(job['id'],{'Owner review','Failed','Hold'})
  self.assertEqual(job['status'],'Owner review',job.get('error'))
  self.assertEqual(self.calls,['design/worker-9','design/observer','qa/worker-9','design/ceo','qa/ceo','office/portfolio-delivery','office/portfolio-operations','office/head-chef'])
  self.assertEqual(job['artifact']['name'],'Cedar Coordinator')
  self.assertEqual(job['formal_qa'],'human review required')
  self.assertEqual(len(job['receipts']),8)
 def test_stale_source_never_dispatches(self):
  self.engine.policy=lambda job:False
  job=self.engine.start(self.source);self.source['revision']=1
  job=self.wait(job['id'],{'Hold'})
  self.assertEqual(self.calls,[])
 def test_stop_rejects_late_reply_and_no_next_stage(self):
  import threading
  started=threading.Event();release=threading.Event()
  original=self.engine.transport
  def slow(*args):
   started.set();release.wait(2);return original(*args)
  self.engine.transport=slow;job=self.engine.start(self.source);self.assertTrue(started.wait(1))
  self.engine.stop(job['id']);release.set();job=self.wait(job['id'],{'Stopped'})
  time.sleep(.05);self.assertEqual(self.engine.get(job['id'])['receipts'],[])
 def test_only_one_main_and_one_stop_rehearsal_authorized(self):
  self.engine.policy=lambda job:False
  self.engine.start(self.source)
  with self.assertRaises(ValueError):self.engine.start(self.source)
 def test_missing_policy_holds_without_model_calls(self):
  self.engine.policy=lambda job:False
  job=self.engine.start(self.source)
  time.sleep(.05);self.assertEqual(self.engine.get(job['id'])['status'],'Awaiting subscription check');self.assertEqual(self.calls,[])
  self.engine.stop(job['id'])
 def test_stop_between_active_check_and_stage_transition_cannot_resurrect(self):
  original=self.engine.active;stopped=[]
  def race(identity):
   answer=original(identity)
   if answer and not stopped:
    stopped.append(True);self.engine.stop(identity)
   return answer
  self.engine.active=race
  job=self.engine.start(self.source);self.wait(job['id'],{'Stopped'})
  time.sleep(.1)
  self.assertEqual(self.engine.get(job['id'])['status'],'Stopped');self.assertEqual(self.calls,[])
 def test_stop_after_proof_before_running_cannot_dispatch(self):
  def policy(job):self.engine.stop(job['id']);return True
  self.engine.policy=policy
  job=self.engine.start(self.source);self.wait(job['id'],{'Stopped'});time.sleep(.05)
  self.assertEqual(self.calls,[]);self.assertEqual(self.engine.get(job['id'])['calls'],0)
 def test_paused_source_during_request_or_wait_never_commits(self):
  original=self.engine.transport
  def paused(*args):
   reply=original(*args);self.source['paused']=True;return reply
  self.engine.transport=paused
  job=self.engine.start(self.source);job=self.wait(job['id'],{'Hold'})
  self.assertEqual(len(self.calls),1);self.assertEqual(job['receipts'],[])
 def test_transactional_source_guard_is_rechecked_before_commit(self):
  self.engine.db_source=lambda identity,db:dict(self.source)
  original=self.engine.active;calls=[]
  def boundary(identity):
   answer=original(identity)
   if self.calls and not calls:
    calls.append(True);self.source['revision']+=1
   return answer
  self.engine.active=boundary
  job=self.engine.start(self.source);job=self.wait(job['id'],{'Hold'})
  self.assertEqual(job['receipts'],[])

if __name__=='__main__':unittest.main()
