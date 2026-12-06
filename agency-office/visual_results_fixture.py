"""Disposable UI regression fixture. No gateway, credentials or model execution."""
import copy,json
from urllib.parse import urlparse
import browser_fixture
from runner_preview import RunnerHandler

def jobs():
 receipts=[]
 for seat,stage,version,content in [
  ('design/worker-9','Original Design','v1',dict(name='Fixture Cedar',role='Coordinator',summary='Original fixture draft.',next_step='Fixture QA.')),
  ('qa/worker-9','First QA','v1',dict(findings=[])),
  ('design/worker-9','Corrected Design','v2',dict(name='Fixture Cedar',role='Coordinator',summary='Corrected fixture draft.',next_step='Human QA.')),
  ('qa/worker-9','QA recheck','v2',dict(findings=[])),
  ('office/head-chef','Head Chef synthesis','v2',dict(position='hold',note='Fixture recommendation; not real work.'))]:
  receipts.append(dict(seat=seat,stage=stage,artifact_version=version,content=content,at='2026-12-05T07:40:00Z',model='offline-fixture',usage=dict(prompt_tokens=1,completion_tokens=1),elapsed=0,provenance='offline-fixture'))
 base=dict(id='fixture-A',status='Owner review',artifact=receipts[2]['content'],artifact_version='v2',receipts=receipts,calls=5,max_calls=10,stop_test=False,formal_qa='human review required',qa_findings=[],stage='Fixture complete')
 second=copy.deepcopy(base);second.update(id='fixture-B',stage='Second fixture');second['receipts'][4]['content']['note']='Second fixture recommendation.'
 return [base,second]

class Reader:
 def __init__(self):
  self.runs=jobs();self.transport=None
  from test_owner_task import example
  self.runs.append(dict(id='fixture-live',status='Awaiting subscription check',seat='design/worker-9',stage='Design draft',task=example(),artifact=None,artifact_version=None,receipts=[],calls=0,max_calls=10,stop_test=False,formal_qa='human review required',qa_findings=[],qa_checks=[],qa_version=None,events=[]))
 def list(self):return copy.deepcopy(self.runs)
class Catalog:
 def status(self):return dict(seats=[],bound_seats=0,catalog_authenticated=0,billing='OFFLINE FIXTURE',limitation='No model transport exists')
class Handler(RunnerHandler):
 def do_GET(self):
  if urlparse(self.path).path=='/api/office/creators' and getattr(self.server,'creator_failure',False):
   if self.authorized():self.send_json(dict(error='Fixture Creator Studio unavailable'),500)
   return
  super().do_GET()
 def do_POST(self):
  if urlparse(self.path).path=='/api/test/fail-creators':
   if not self.authorized(write=True):return
   self.server.creator_failure=True;self.send_json(dict(changed=True));return
  if urlparse(self.path).path=='/api/test/unrelated-update':
   if not self.authorized(write=True):return
   self.server.runner.runs[1]['calls']+=1;self.send_json(dict(changed=True));return
  if urlparse(self.path).path in ('/api/office/runner','/api/office/omniroute'):
   self.send_json(dict(error='Offline fixture cannot execute anything'),403);return
  super().do_POST()
if __name__=='__main__':
 with browser_fixture.fixture(0) as listener:
  listener.RequestHandlerClass=Handler;listener.runner=Reader();listener.omniroute=Catalog()
  print(json.dumps(dict(url='http://127.0.0.1:'+str(listener.server_port)+'/office.html?floor=20',fixture=True)),flush=True)
  listener.serve_forever()
