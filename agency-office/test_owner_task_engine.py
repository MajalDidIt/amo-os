import json,tempfile,time,unittest
from pathlib import Path
from omni_task_runner import Engine
from test_owner_task import example

class OwnerEngineTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.task=example();self.source=dict(id='owner-source',revision=0,status='Worker',section='Design',seat=9,brief=self.task['brief']);self.calls=[]
  def transport(job,messages,schema,active,dispatched):
   self.calls.append(job['seat']);dispatched();packet=json.loads(messages[1]['content'])
   self.assertEqual(packet['task']['title'],'First task guide')
   if job['seat']=='design/worker-9':content=dict(title='First task guide',body='Design drafts. QA reviews. Owner decides. Stop cancels local work.',next_step='Human review.')
   elif job['seat']=='qa/worker-9':content=dict(checks=[dict(criterion=1,outcome='pass',quote='QA reviews.',note='Handoff named.'),dict(criterion=2,outcome='pass',quote='Stop cancels local work.',note='Stop described.')])
   else:content=dict(position='recommend',note='Owner human review remains required.')
   return dict(content=content,model=job['model'],usage=dict(prompt_tokens=5,completion_tokens=5),provenance='offline-fixture',elapsed=0)
  self.engine=Engine(Path(self.tmp.name)/'ledger.sqlite',lambda _:dict(self.source),transport,lambda _:True,mode='offline-fixture');self.addCleanup(self.engine.close)
 def finish(self,job):
  until=time.monotonic()+3
  while time.monotonic()<until:
   result=self.engine.get(job['id'])
   if result['status'] in ('Owner review','Hold','Stopped'):return result
   time.sleep(.01)
  self.fail('Owner run did not finish')
 def test_owner_task_reaches_leadership_with_actual_qa_checks(self):
  job=self.engine.start(self.source,task=self.task,request_id='owner-test-request-001');job=self.finish(job)
  self.assertEqual(job['status'],'Owner review',job.get('error'));self.assertEqual(len(job['receipts']),8)
  self.assertEqual(job['artifact']['title'],'First task guide');self.assertEqual(len(job['qa_checks']),2)
  self.assertEqual(job['formal_qa'],'human review required')
 def test_repeated_submit_returns_original_without_duplicate_calls(self):
  self.engine.policy=lambda _:False
  job=self.engine.start(self.source,task=self.task,request_id='owner-test-request-002')
  again=self.engine.start(self.source,task=self.task,request_id='owner-test-request-002')
  self.assertEqual(job['id'],again['id']);self.assertEqual(len(self.engine.list()),1)
  with self.assertRaises(ValueError):self.engine.start(self.source,task=dict(self.task,title='Changed'),request_id='owner-test-request-002')
  self.engine.stop(job['id']);self.assertEqual(self.calls,[])
 def test_unbound_source_and_missing_consent_cannot_start(self):
  with self.assertRaises(ValueError):self.engine.start(dict(self.source,brief='other'),task=self.task,request_id='owner-test-request-003')
  with self.assertRaises(ValueError):self.engine.start(self.source,task=dict(self.task,consent=False),request_id='owner-test-request-004')
 def test_unresolved_recheck_cannot_be_promoted_by_model_recommendations(self):
  original=self.engine.transport
  def unresolved(*args):
   reply=original(*args)
   if args[0]['seat']=='qa/worker-9':reply['content']['checks'][0].update(outcome='issue',quote='',note='A required detail is absent.')
   return reply
  self.engine.transport=unresolved
  job=self.engine.start(self.source,task=self.task,request_id='owner-unresolved-001');job=self.finish(job)
  self.assertEqual(job['status'],'Hold');self.assertEqual(job['calls'],10)
  self.assertEqual(job['qa_version'],job['artifact_version'])
if __name__=='__main__':unittest.main()
