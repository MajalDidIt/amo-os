import hashlib,json,time,unittest
from unittest.mock import patch
import owner_task
from billing_proof import binding
from test_owner_task_engine import OwnerEngineTests

class ResumeTests(OwnerEngineTests):
 def held(self):
  original=self.engine.transport
  from subscription_transport import TransportFailure
  def reject_qa(*args):
   if args[0]['seat']=='qa/worker-9':raise TransportFailure('reported-output-budget-exceeded')
   return original(*args)
  self.engine.transport=reject_qa
  job=self.engine.start(self.source,task=self.task,request_id='resume-test-request-001')
  job=self.finish(job)
  for t in self.engine.threads:t.join(1)
  self.engine.transport=original;self.calls=[]
  self.assertEqual(len(job['receipts']),2)
  return job
 def test_limit_is_qa_only_and_proof_bound(self):
  job=self.held();old=binding(dict(job,nonce='test',model='codex/gpt-6-luna'))
  job['qa_acceptance_limit']=2048
  self.assertEqual(owner_task.response_limit(job),2048)
  self.assertNotEqual(old,binding(dict(job,nonce='test',model='codex/gpt-6-luna')))
  self.assertEqual(owner_task.response_limit(dict(job,seat='design/worker-9')),512)
 def test_resume_preserves_identity_and_skips_first_two_steps(self):
  job=self.held();self.engine.policy=lambda _:True
  resumed=self.engine.resume_qa(job['id'],job['revision'])
  done=self.finish(resumed)
  self.assertEqual(done['status'],'Owner review',done.get('error'))
  self.assertEqual(done['calls'],9);self.assertEqual(done['artifact'],job['artifact'])
  self.assertEqual(done['receipts'][:2],job['receipts'])
  self.assertEqual(self.calls,['qa/worker-9','design/ceo','qa/ceo','office/portfolio-delivery','office/portfolio-operations','office/head-chef'])
  self.assertEqual(self.engine.resume_qa(job['id'],job['revision'])['id'],job['id'])
  self.assertEqual(len(self.calls),6)
 def test_resume_rejects_wrong_revision_source_or_hold(self):
  job=self.held()
  with self.assertRaises(ValueError):self.engine.resume_qa(job['id'],job['revision']+1)
  self.source['revision']=1
  with self.assertRaises(ValueError):self.engine.resume_qa(job['id'],job['revision'])
  self.source['revision']=0;job['error']='Other hold';self.engine._save(job)
  with self.assertRaises(ValueError):self.engine.resume_qa(job['id'],job['revision'])
 def test_armed_stop_dispatch_cannot_commit(self):
  job=self.engine.start(self.source,stop_test=True,task=self.task,request_id='armed-stop-request-001')
  done=self.finish(job)
  self.assertEqual(done['status'],'Stopped');self.assertEqual(done['calls'],1)
  self.assertEqual(done['receipts'],[])
  self.assertTrue(any(e['event']=='Owner armed Stop test' for e in done['events']))
  self.assertIn('armed',done['stop_note'])
 def test_qa_correction_cannot_spend_unfinishable_budget(self):
  job=self.held();original=self.engine.transport
  def issues(*args):
   result=original(*args)
   if args[0]['seat']=='qa/worker-9':result['content']['checks'][0].update(outcome='issue',quote='',note='Missing detail.')
   return result
  self.engine.transport=issues
  done=self.finish(self.engine.resume_qa(job['id'],job['revision']))
  self.assertEqual(done['status'],'Hold');self.assertEqual(done['calls'],4)
  self.assertEqual(self.calls,['qa/worker-9']);self.assertIn('remaining call budget',done['error'])
  self.assertEqual(done['qa_checks'][0]['outcome'],'issue')

if __name__=='__main__':unittest.main()
