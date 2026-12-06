"""One-use operator-observed subscription proof. No HTTP policy-approval API."""
import hashlib,hmac,json,os,time
from owner_task import response_limit
from pathlib import Path
import threading

OBSERVED_CONNECTION='05916d91-9f4a-4377-82a4-3f5ec97f4466'
FIELDS=('id','nonce','seat','model','source_revision','artifact_version')
def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':')).encode()
def binding(job):
 result={k:job[k] for k in FIELDS}
 if job.get('task_hash'):result['task_hash']=job['task_hash']
 result['response_acceptance_limit']=response_limit(job)
 return result
def filename(job):return hashlib.sha256((job['id']+'|'+job['nonce']).encode()).hexdigest()+'.json'
def valid_observation(observed):
 return (observed==dict(provider='codex',connection_id=OBSERVED_CONNECTION,connection_count=1,plan='prolite',paid_credits=False,
   service_tier='default',quota_available=True,five_hour_control=True,weekly_control=True))

def issue(root,secret,job,observed,issued=None):
 """Called out-of-band by the local operator after read-only live UI inspection."""
 if not valid_observation(observed):raise ValueError('Subscription-only conditions not verified')
 root=Path(root);root.mkdir(mode=0o700,parents=True,exist_ok=True)
 if root.resolve()!=root or root.stat().st_mode&0o077:raise ValueError('Private proof directory required')
 body=dict(binding=binding(job),observed=observed,issued=time.time() if issued is None else issued)
 envelope=dict(body=body,signature=hmac.new(secret.encode(),canonical(body),hashlib.sha256).hexdigest())
 path=root/filename(job);temp=root/(filename(job)+'.new')
 fd=os.open(temp,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
 with os.fdopen(fd,'wb') as stream:stream.write(canonical(envelope));stream.flush();os.fsync(stream.fileno())
 os.replace(temp,path)

class ProofStore:
 def __init__(self,root,secret):self.root=Path(root);self.secret=secret;self.grants={};self.lock=threading.Lock()
 def consume(self,job):
  path=self.root/filename(job)
  try:fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
  except FileNotFoundError:return False
  with os.fdopen(fd,'rb') as stream:
   st=os.fstat(stream.fileno());raw=stream.read(8193)
  if st.st_uid!=os.getuid() or st.st_mode&0o077 or len(raw)>8192:raise PermissionError('Unsafe billing proof')
  try:
   packet=json.loads(raw);body=packet['body'];signature=packet['signature']
   good=hmac.compare_digest(signature,hmac.new(self.secret.encode(),canonical(body),hashlib.sha256).hexdigest())
   good=good and body['binding']==binding(job) and valid_observation(body['observed']) and 0<=time.time()-body['issued']<=60
  except (ValueError,TypeError,KeyError):good=False
  if not good:raise PermissionError('Billing proof invalid, stale or not bound to this dispatch')
  consumed=self.root/'consumed';consumed.mkdir(mode=0o700,exist_ok=True)
  with self.lock:
   if not path.exists():return False
   os.replace(path,consumed/path.name)
   self.grants[job['id'],job['nonce']]=body
  return True
 def require_dispatch(self,job):
  with self.lock:body=self.grants.pop((job['id'],job['nonce']),None)
  if not body or body['binding']!=binding(job) or not 0<=time.time()-body['issued']<=60:
   raise PermissionError('No fresh internal subscription dispatch grant')
  return body['observed']
