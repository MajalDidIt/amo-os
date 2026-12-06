import sqlite3,unittest
try:import creator_studio as studio
except ImportError:studio=None

class CreatorTests(unittest.TestCase):
 def setUp(self):
  self.assertIsNotNone(studio,'Creator registry missing');self.db=sqlite3.connect(':memory:')
  self.addCleanup(self.db.close)
  self.rule=dict(name='Internal image draft',seat='design/worker-8',capability='image_generation',
   instructions='Use approved public briefs only.',model='codex/gpt-image-2',inputs='Public synthetic brief',
   output='PNG; verify dimensions',reviewer='qa/worker-8',tools=[],limit=1)
 def test_rules_persist_inert_and_update_requires_revision(self):
  rule=studio.save(self.db,self.rule,{'design/worker-8','qa/worker-8'})
  self.assertFalse(rule['enabled']);self.assertEqual(rule['revision'],0)
  self.assertEqual(len(studio.read(self.db)['models']),8)
  update=dict(self.rule,id=rule['id'],revision=0,name='Changed')
  self.assertEqual(studio.save(self.db,update,{'design/worker-8','qa/worker-8'})['revision'],1)
  with self.assertRaises(ValueError):studio.save(self.db,update,{'design/worker-8','qa/worker-8'})
 def test_secret_unknown_fields_and_execution_grants_rejected(self):
  for bad in [dict(self.rule,instructions='sk-'+('A'*32)),dict(self.rule,enabled=True),dict(self.rule,tools=['shell']),dict(self.rule,seat='invented/worker')]:
   with self.assertRaises(ValueError):studio.save(self.db,bad,{'design/worker-8','qa/worker-8'})
 def test_media_execution_always_denied(self):
  with self.assertRaises(PermissionError):studio.generate({})

if __name__=='__main__':unittest.main()
