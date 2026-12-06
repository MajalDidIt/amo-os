"""Trusted broker transport, never an agent tool executor. One request, no retries."""
import json,queue,socket,threading,time
from omniroute_bridge import TrustedTunnelConnection
from billing_proof import OBSERVED_CONNECTION
from creator_studio import SECRET
from owner_task import response_limit

class TransportFailure(ValueError):
 def __init__(self,code):self.code=code;super().__init__(code)

class CancellableConnection(TrustedTunnelConnection):
 def __init__(self,*args,active,**kwargs):super().__init__(*args,**kwargs);self.active=active
 def connect(self):
  super().connect()
  if not self.active():self.close();raise PermissionError('Stopped before HTTP dispatch')
 def send(self,data):
  if not self.active():self.close();raise PermissionError('Stopped transport')
  super().send(data)

class GatewayTransport:
 def __init__(self,bridge,proofs):self.bridge=bridge;self.proofs=proofs;self.lock=threading.Lock();self.connections={};self.observed={};self.serial=threading.Lock()
 def summary(self,identity):
  with self.lock:return dict(self.observed.get(identity,{}))
 def cancel(self,identity):
  with self.lock:conn=self.connections.get(identity)
  if conn:
   try:
    if conn.sock:conn.sock.shutdown(socket.SHUT_RDWR)
   except OSError:pass
   conn.close()
 def __call__(self,job,messages,schema,active,dispatched):
  if not active():raise PermissionError('Stopped assignment')
  if job.get('mode')!='real-gateway' or self.bridge.binding(job['seat'])['model_route']!=job['model']:
   raise PermissionError('Wrong seat or model route')
  self.proofs.require_dispatch(job)
  if len(json.dumps(messages).encode())>24000:raise TransportFailure('input-bound-exceeded')
  if not self.serial.acquire(blocking=False):raise TransportFailure('another-model-request-active')
  try:return self._invoke(job,messages,schema,active,dispatched)
  finally:self.serial.release()
 def _invoke(self,job,messages,schema,active,dispatched):
  identity=job['id'];result=queue.Queue(maxsize=1);began=time.monotonic()
  conn=CancellableConnection('127.0.0.1',20128,timeout=90,active=active)
  with self.lock:self.connections[identity]=conn;self.observed[identity]=dict(request_dispatched=False,transport_terminated=False)
  def request():
   try:
    if not active():raise PermissionError('Stopped')
    secret=self.bridge.resolver(job['seat'])
    payload=dict(model=job['model'],messages=messages,stream=False,max_completion_tokens=512,
      response_format={'type':'json_object'},service_tier='default')
    conn.request('POST','/v1/chat/completions',json.dumps(payload).encode(),headers={
     'Authorization':'Bearer '+secret,'Content-Type':'application/json','x-omniroute-connection':OBSERVED_CONNECTION})
    secret=None
    with self.lock:self.observed[identity]['request_dispatched']=True
    dispatched()
    response=conn.getresponse()
    if response.status!=200:raise TransportFailure('gateway-http-'+str(response.status))
    selected=response.getheader('X-OmniRoute-Selected-Connection-Id')
    if selected!=OBSERVED_CONNECTION:raise TransportFailure('selected-account-unverified')
    for header in ('X-OmniRoute-Account-Fallbacks','X-OmniRoute-Same-Account-Retries'):
     if response.getheader(header,'0')!='0':raise TransportFailure('unexpected-gateway-retry-or-fallback')
    raw=response.read(200001)
    if len(raw)>200000:raise TransportFailure('response-bound-exceeded')
    packet=json.loads(raw);model=packet.get('model')
    if model not in (job['model'],job['model'].split('/',1)[1]):raise TransportFailure('returned-model-mismatch')
    choice=packet['choices'][0]
    if choice.get('finish_reason') not in ('stop',None):raise TransportFailure('truncated-or-unsupported-response')
    text=choice['message']['content']
    if not isinstance(text,str) or not text.strip() or SECRET.search(text):raise TransportFailure('invalid-or-credential-like-output')
    content=json.loads(text)
    if not isinstance(content,dict):raise TransportFailure('invalid-json-object')
    usage=packet.get('usage',{})
    if any(type(usage.get(k)) is not int or usage[k]<0 for k in ('prompt_tokens','completion_tokens')):raise TransportFailure('usage-unavailable')
    with self.lock:self.observed[identity]['reported_usage']={k:usage[k] for k in ('prompt_tokens','completion_tokens')}
    if usage['completion_tokens']>response_limit(job):raise TransportFailure('reported-output-budget-exceeded')
    result.put(dict(content=content,model=model,connection=selected,
      usage={k:usage[k] for k in ('prompt_tokens','completion_tokens')},elapsed=round(time.monotonic()-began,3),
      provenance='real-gateway',billing='subscription quota; paid credits verified Off before dispatch'))
   except Exception as error:result.put(error if isinstance(error,TransportFailure) else TransportFailure('transport-unavailable-or-invalid-response'))
   finally:
    conn.close()
    with self.lock:self.connections.pop(identity,None);self.observed[identity]['transport_terminated']=True
  thread=threading.Thread(target=request,daemon=True);thread.start()
  try:
   while True:
    if not active():raise TransportFailure('owner-stop-or-stale-source')
    if time.monotonic()-began>120:raise TransportFailure('request-timeout')
    try:reply=result.get(timeout=.1)
    except queue.Empty:continue
    if isinstance(reply,Exception):raise reply
    if not active():raise TransportFailure('late-response-discarded')
    return reply
  finally:
   self.cancel(identity);thread.join(timeout=2)
   with self.lock:self.observed[identity]['local_thread_alive']=thread.is_alive()
