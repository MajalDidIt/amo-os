import copy,unittest
try:import owner_task as contract
except ImportError:contract=None

def example():return dict(title='First task guide',brief='Write an English first-task guide for the isolated office.',facts='Design drafts. QA reviews. Owner decides. Stop cancels local work.',expected_output='A short readable guide.',criteria=['Explain the review handoff.','Explain Stop and human review.'],sensitivity='internal',consent=True)

class ContractTests(unittest.TestCase):
 def setUp(self):self.assertIsNotNone(contract,'Owner task contract missing')
 def test_task_is_bounded_and_rejects_sensitive_or_execution_grants(self):
  self.assertEqual(contract.validate_task(example())['title'],'First task guide')
  for changes in ({'consent':False},{'sensitivity':'financial'},{'tools':['shell']},{'brief':'password='+'x'*32},{'criteria':[]},{'criteria':['x']*4},{'title':'x'*101}):
   with self.subTest(changes=list(changes)):
    with self.assertRaises(ValueError):contract.validate_task(dict(example(),**changes))
 def test_artifact_has_exact_owner_title_and_inert_text_only(self):
  task=example();artifact=dict(title=task['title'],body='Design drafts. QA reviews. Owner decides.',next_step='Ask Owner for human review.')
  self.assertEqual(contract.validate_artifact(artifact,task),artifact)
  for changes in ({'title':'Another task'},{'body':''},{'body':'Bearer '+'x'*30},{'execute':True}):
   with self.assertRaises(ValueError):contract.validate_artifact(dict(artifact,**changes),task)
 def test_qa_covers_every_criterion_and_quotes_the_actual_version(self):
  task=example();artifact=dict(title=task['title'],body='Design drafts. QA reviews. Owner decides. Stop cancels local work.',next_step='Human review.')
  checks=dict(checks=[dict(criterion=1,outcome='pass',quote='QA reviews.',note='Review handoff named.'),dict(criterion=2,outcome='pass',quote='Stop cancels local work.',note='Stop described.')])
  self.assertEqual(contract.validate_qa(checks,artifact,task),checks)
  bad=copy.deepcopy(checks);bad['checks'][0]['quote']='invented'
  with self.assertRaises(ValueError):contract.validate_qa(bad,artifact,task)
  with self.assertRaises(ValueError):contract.validate_qa(dict(checks=checks['checks'][:1]),artifact,task)
  bad=copy.deepcopy(checks);bad['checks'][1]['criterion']=1
  with self.assertRaises(ValueError):contract.validate_qa(bad,artifact,task)
  bad=copy.deepcopy(checks);bad['checks'][0].update(outcome='issue',quote='',note='Required detail absent.')
  self.assertEqual(contract.validate_qa(bad,artifact,task),bad)
if __name__=='__main__':unittest.main()
