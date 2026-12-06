import tempfile,time,unittest,secrets
from pathlib import Path
try:from billing_proof import ProofStore,issue,OBSERVED_CONNECTION
except ImportError:ProofStore=None

class ProofTests(unittest.TestCase):
 def setUp(self):
  self.assertIsNotNone(ProofStore,'Subscription proof gate missing')
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name).resolve()
  self.secret=secrets.token_urlsafe(32)
  self.job=dict(id='omni-example',nonce='synthetic-nonce',seat='design/worker-9',model='codex/gpt-5.6-luna',source_revision=2,artifact_version=None)
  self.observed=dict(provider='codex',connection_id=OBSERVED_CONNECTION,connection_count=1,plan='prolite',paid_credits=False,
   service_tier='default',quota_available=True,five_hour_control=True,weekly_control=True)
  self.store=ProofStore(self.root,self.secret)
 def test_missing_proof_cannot_dispatch(self):
  self.assertFalse(self.store.consume(self.job))
  with self.assertRaises(PermissionError):self.store.require_dispatch(self.job)
 def test_signed_observation_is_single_use_bound_and_expires(self):
  issue(self.root,self.secret,self.job,self.observed)
  self.assertTrue(self.store.consume(self.job));self.store.require_dispatch(self.job)
  with self.assertRaises(PermissionError):self.store.require_dispatch(self.job)
  self.assertFalse(self.store.consume(self.job))
 def test_paid_unknown_or_multiple_accounts_cannot_issue(self):
  for changes in ({'paid_credits':True},{'connection_count':2},{'quota_available':False},{'service_tier':'priority'}):
   with self.assertRaises(ValueError):issue(self.root,self.secret,self.job,dict(self.observed,**changes))
 def test_wrong_signature_route_or_stale_observation_rejected(self):
  issue(self.root,'wrong-secret',self.job,self.observed)
  with self.assertRaises(PermissionError):self.store.consume(self.job)
  issue(self.root,self.secret,self.job,self.observed)
  with self.assertRaises(PermissionError):self.store.consume(dict(self.job,model='codex/gpt-6-luna'))
  issue(self.root,self.secret,self.job,self.observed,issued=time.time()-70)
  with self.assertRaises(PermissionError):self.store.consume(self.job)

if __name__=='__main__':unittest.main()
