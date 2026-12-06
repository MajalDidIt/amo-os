"""Owner-only, isolated v48 text rehearsal. No media or paid approval endpoint."""
import json,sqlite3,threading
from pathlib import Path
from urllib.parse import urlparse
from unittest.mock import patch
import server,creator_studio,owner_task
from omniroute_preview import PreviewHandler,private_owner_key
from omniroute_bridge import load_owner_bindings
from omni_task_runner import Engine,FACTS,BRIEF
from billing_proof import ProofStore
from subscription_transport import GatewayTransport

RUNTIME=Path('/Users/amomajal/Documents/ChatGPT/Amo os/output/.omniroute-v48-runtime')
SOURCE=RUNTIME.parent/'.omniroute-v47-runtime'/'ledger.sqlite'
START_LOCK=threading.Lock()
def source_lookup(identity,db=None):
 if db is None:
  with sqlite3.connect(server.office.DB) as conn:return source_lookup(identity,conn)
 row=db.execute('SELECT doc FROM runs WHERE id=?',(identity,)).fetchone()
 if not row:return None
 result=json.loads(row[0])
 if db.execute("SELECT 1 FROM sqlite_master WHERE name='department_controls'").fetchone():
  result['paused']=bool(db.execute("SELECT 1 FROM department_controls WHERE section IN ('Design','QA') AND paused=1").fetchone())
 return result

class RunnerHandler(PreviewHandler):
 def do_GET(self):
  path=urlparse(self.path).path
  if path not in ('/api/office/runner','/api/office/creators'):return super().do_GET()
  if not self.authorized():return
  if path.endswith('runner'):
   jobs=self.server.runner.list()
   for job in jobs:
    transport=self.server.runner.transport
    job['transport']=transport.summary(job['id']) if hasattr(transport,'summary') else {}
   self.send_json(dict(runs=jobs,media_enabled=False,paid_calls_allowed=False))
  else:
   with sqlite3.connect(server.office.DB) as db:self.send_json(creator_studio.read(db))
 def do_POST(self):
  path=urlparse(self.path).path
  if path not in ('/api/office/runner','/api/office/creators'):return super().do_POST()
  if not self.authorized(write=True):return
  try:
   payload=self.read_json()
   if not isinstance(payload,dict):raise ValueError('Object required')
   action=payload.get('action')
   if path.endswith('creators'):
    if action=='generate':creator_studio.generate(payload)
    if action!='save' or set(payload)!={'action','rule'}:raise ValueError('Only draft rule saving is available')
    with sqlite3.connect(server.office.DB) as db:
     self.send_json(creator_studio.save(db,payload['rule'],server.office.SEATS))
   elif action in ('start-task','start-task-stop-test') and set(payload)=={'action','task','request_id'}:
    task=owner_task.validate_task(payload['task']);request_id=owner_task.request_id(payload['request_id']);stop_test=action=='start-task-stop-test'
    with START_LOCK:
     previous=next((j for j in self.server.runner.list() if j.get('request_id')==request_id),None)
     if previous:
      if previous.get('task_hash')!=owner_task.fingerprint(task) or previous['stop_test']!=stop_test:raise ValueError('Request ID changed')
      self.send_json(previous);return
     self.server.runner.require_owner_capacity()
     source=server.office.desk(dict(action='tower-start',section='Design',seat=9,brief=task['brief'],project='Owner text task'))
     self.send_json(self.server.runner.start(source,stop_test=stop_test,task=task,request_id=request_id))
   elif action in ('start-demo','start-stop-test') and set(payload)=={'action'}:
    stop_test=action=='start-stop-test'
    with START_LOCK:
     previous=next((j for j in self.server.runner.list() if not j.get('task') and j['stop_test']==stop_test),None)
     if previous:self.send_json(previous);return
     if any(j['status'] not in ('Stopped','Failed','Hold','Owner review') for j in self.server.runner.list()):raise ValueError('Only one model run may be active')
     source=server.office.desk(dict(action='profile-start',design_seat=9,qa_seat=9,
      name=FACTS['name'],profile_role=FACTS['role'],brief=BRIEF,project='Isolated OmniRoute rehearsal'))
     self.send_json(self.server.runner.start(source,stop_test=stop_test))
   elif action=='resume-qa' and set(payload)=={'action','id','revision'}:
    with START_LOCK:self.send_json(self.server.runner.resume_qa(payload['id'],payload['revision']))
   elif action=='stop' and set(payload)=={'action','id'}:self.send_json(self.server.runner.stop(payload['id']))
   else:raise ValueError('Invalid runner action; no execution or billing overrides accepted')
  except PermissionError:self.send_json(dict(error='Media generation is disabled'),403)
  except (ValueError,KeyError,TypeError):self.send_json(dict(error='Invalid or stale request; refresh the Owner console'),400)

def main():
 RUNTIME.mkdir(mode=0o700,parents=True,exist_ok=True)
 if RUNTIME.is_symlink() or RUNTIME.resolve()!=RUNTIME or RUNTIME.stat().st_mode&0o077:raise ValueError('Private runtime required')
 target=RUNTIME/'ledger.sqlite'
 if target.is_symlink():raise ValueError('Redirected ledger')
 if not target.exists():
  with sqlite3.connect(SOURCE.as_uri()+'?mode=ro',uri=True) as original,sqlite3.connect(target) as copy:original.backup(copy)
  target.chmod(0o600)
 key=private_owner_key()
 settings=dict(OFFICE_KEY=key,RUNTIME=RUNTIME,AUDIO=RUNTIME/'audio',ACTIVITY=RUNTIME/'activity.jsonl',
  INCIDENTS=RUNTIME/'incidents.json',CONNECTION_REQUESTS=RUNTIME/'connection_requests.json',
  INTEGRATION_STATE=RUNTIME/'integration_state.json',PROJECTS={'Command Center':server.ROOT})
 with patch.object(server.office,'DB',target),patch.dict(vars(server),settings):
  bridge=load_owner_bindings(server.office.SEATS);bridge.resolver.pin_enrollment(RUNTIME/'credential-enrollment.json')
  proofs=ProofStore(RUNTIME/'proofs',key);transport=GatewayTransport(bridge,proofs)
  engine=Engine(target,source_lookup,transport,proofs.consume,db_source=source_lookup)
  try:
   with server.ThreadingHTTPServer(('127.0.0.1',49335),RunnerHandler) as listener:
    listener.omniroute=bridge;listener.runner=engine;listener.daemon_threads=False
    print(json.dumps(dict(preview='http://127.0.0.1:49335/office.html?floor=20#runner-studio',build=server.BUILD_ID,media_enabled=False)),flush=True)
    listener.serve_forever()
  finally:engine.close()
if __name__=='__main__':main()
