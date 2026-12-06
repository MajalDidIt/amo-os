"""Real HTTP/SQLite pause gates; signed synthetic proofs, no network inference."""
import threading,time,unittest
from pathlib import Path
import server
import test_runner_preview as http_helpers
from billing_proof import ProofStore,issue,OBSERVED_CONNECTION
from test_owner_task import example

class FloorPauseTests(unittest.TestCase):
 running=http_helpers.RunnerHTTPTests.running
 req=http_helpers.RunnerHTTPTests.req
 def wait(self,engine,identity):
  deadline=time.monotonic()+3
  while time.monotonic()<deadline:
   job=engine.get(identity)
   if job['status'] in ('Hold','Stopped','Owner review'):return job
   time.sleep(.01)
  self.fail('Pause did not settle the run')
 def control(self,listener,action,section):
  code,data=self.req(listener,'/api/office',dict(action=action,section=section,note='Disposable floor-control rehearsal.'))
  self.assertEqual(code,200,data);return data
 def test_pause_resume_after_signed_check_cannot_revive_pending_dispatch(self):
  # Catches eligibility checking only the current Boolean, losing a brief pause.
  with self.running() as listener:
   proofs=ProofStore(Path(server.office.DB).parent.resolve()/'synthetic-proofs','offline-test-secret')
   observed=dict(provider='codex',connection_id=OBSERVED_CONNECTION,connection_count=1,plan='prolite',paid_credits=False,
    service_tier='default',quota_available=True,five_hour_control=True,weekly_control=True)
   checked=threading.Event();errors=[]
   def policy(job):
    try:
     issue(proofs.root,proofs.secret,job,observed)
     self.assertTrue(proofs.consume(job))
     self.control(listener,'department-pause','QA')
     self.control(listener,'department-resume','QA')
     checked.set();return True
    except Exception as error:errors.append(error);raise
   dispatched=threading.Event()
   def transport(*args):dispatched.set();raise AssertionError('Floor pause must invalidate this dispatch')
   listener.runner.policy=policy;listener.runner.transport=transport
   code,job=self.req(listener,'/api/office/runner',dict(action='start-task',task=example(),request_id='floor-pause-signed-001'))
   self.assertEqual(code,200)
   final=self.wait(listener.runner,job['id'])
   for thread in listener.runner.threads:thread.join(1)
   final=listener.runner.get(job['id'])
   self.assertEqual(errors,[])
   self.assertTrue(checked.is_set(),'Signed check and both HTTP controls must actually execute')
   self.assertEqual(final['calls'],0)
   self.assertFalse(dispatched.is_set())
   self.assertEqual(final['receipts'],[])
   self.assertIn('Department paused',final['error'])
   self.assertEqual([e['section'] for e in final['events'] if e['event']=='Owner floor pause'],['QA'])
 def test_unrelated_floor_does_not_invalidate_the_design_qa_pipeline(self):
  with self.running() as listener:
   waiting=threading.Event()
   def policy(job):waiting.set();return False
   listener.runner.policy=policy
   code,job=self.req(listener,'/api/office/runner',dict(action='start-task',task=example(),request_id='floor-pause-scope-001'))
   self.assertEqual(code,200);self.assertTrue(waiting.wait(1))
   before=listener.runner.get(job['id'])
   self.control(listener,'department-pause','Research')
   after=listener.runner.get(job['id'])
   self.assertEqual(after,before)
   self.assertEqual(after['status'],'Awaiting subscription check')
 def test_floor_pause_preserves_terminal_run_and_denies_unauthenticated_control(self):
  with self.running() as listener:
   code,job=self.req(listener,'/api/office/runner',dict(action='start-task',task=example(),request_id='floor-pause-terminal-001'))
   self.assertEqual(code,200)
   self.req(listener,'/api/office/runner',dict(action='stop',id=job['id']))
   for thread in listener.runner.threads:thread.join(1)
   before=listener.runner.get(job['id'])
   self.assertEqual(self.req(listener,'/api/office',dict(action='department-pause',section='Design',note='Unprivileged request.'),owner=False)[0],403)
   self.control(listener,'department-pause','Design')
   self.assertEqual(listener.runner.get(job['id']),before)
 def test_pause_resume_during_transport_preserves_accepted_draft_only(self):
  # Catches a late Observer response committing after a transient pause.
  with self.running() as listener:
   reached=threading.Event();release=threading.Event();requests=[]
   def transport(job,messages,schema,active,dispatched):
    requests.append(job['seat']);dispatched()
    if job['seat']=='design/worker-9':
     content=dict(title='First task guide',body='Design drafts. QA reviews. Owner decides. Stop cancels local work.',next_step='Human review.')
    else:
     reached.set();release.wait(2)
     content=dict(position='recommend',note='Synthetic late advisory; not human approval.')
    return dict(content=content,model=job['model'],usage=dict(prompt_tokens=5,completion_tokens=5),provenance='offline-fixture',elapsed=0)
   listener.runner.policy=lambda _:True;listener.runner.transport=transport
   code,job=self.req(listener,'/api/office/runner',dict(action='start-task',task=example(),request_id='floor-pause-late-001'))
   self.assertEqual(code,200)
   try:
    self.assertTrue(reached.wait(1),'Observer must actually be in transport')
    before=listener.runner.get(job['id']);self.assertEqual(len(before['receipts']),1)
    self.control(listener,'department-pause','Design')
    self.control(listener,'department-resume','Design')
   finally:release.set()
   for thread in listener.runner.threads:thread.join(1)
   final=listener.runner.get(job['id'])
   self.assertEqual(final['status'],'Hold')
   self.assertEqual(final['receipts'],before['receipts'])
   self.assertEqual(final['artifact'],before['artifact'])
   self.assertEqual(requests,['design/worker-9','design/observer'])
   self.assertIn('Department paused',final['error'])
 def test_dispatch_callback_cannot_overwrite_concurrent_pause(self):
  # Catches stale callback read/save undoing the HTTP pause transaction.
  with self.running() as listener:
   capture=threading.Event();read=threading.Event();paused=threading.Event();errors=[]
   original=listener.runner._get
   def intercepted(identity,db=None):
    value=original(identity,db)
    if capture.is_set():
     capture.clear();read.set();paused.wait(.3)
    return value
   listener.runner._get=intercepted
   def controller():
    try:
     if not read.wait(2):raise AssertionError('Callback read was not reached')
     self.control(listener,'department-pause','Design')
     self.control(listener,'department-resume','Design')
    except Exception as error:errors.append(error)
    finally:paused.set()
   control=threading.Thread(target=controller);control.start()
   def transport(job,messages,schema,active,dispatched):
    capture.set();dispatched()
    if not paused.wait(2):raise AssertionError('Pause control did not finish')
    return dict(content=dict(title='First task guide',body='Synthetic unapproved draft.',next_step='Human review.'),model=job['model'],usage=dict(prompt_tokens=5,completion_tokens=5),provenance='offline-fixture',elapsed=0)
   listener.runner.policy=lambda _:True;listener.runner.transport=transport
   code,job=self.req(listener,'/api/office/runner',dict(action='start-task',task=example(),request_id='floor-pause-callback-001'))
   self.assertEqual(code,200)
   for thread in listener.runner.threads:thread.join(3)
   control.join(3);self.assertFalse(control.is_alive());self.assertEqual(errors,[])
   final=listener.runner.get(job['id'])
   self.assertEqual(final['status'],'Hold')
   self.assertEqual(final['receipts'],[])
   self.assertEqual([e['section'] for e in final['events'] if e['event']=='Owner floor pause'],['Design'])

if __name__=='__main__':unittest.main()
