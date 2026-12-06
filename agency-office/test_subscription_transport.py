import json,unittest
from unittest.mock import patch
try:from subscription_transport import GatewayTransport,TransportFailure
except ImportError:GatewayTransport=None
from billing_proof import OBSERVED_CONNECTION

class TransportTests(unittest.TestCase):
 def setUp(self):
  self.assertIsNotNone(GatewayTransport,'Cancelable gateway transport missing')
  self.job=dict(id='synthetic',nonce='test',seat='design/worker-9',model='codex/gpt-5.6-luna',mode='real-gateway')
  class Grants:
   def require_dispatch(self,job):return {}
  class Bridge:
   def binding(self,seat):return {'model_route':'codex/gpt-5.6-luna'}
   def resolver(self,seat):return 'synthetic-not-a-real-credential'
  self.transport=GatewayTransport(Bridge(),Grants())
 def test_unauthorized_or_stopped_request_sends_nothing(self):
  with patch('subscription_transport.CancellableConnection') as conn:
   with self.assertRaises(PermissionError):self.transport(self.job,[],{},lambda:False,lambda:None)
   conn.assert_not_called()
  self.transport.proofs.require_dispatch=lambda job:(_ for _ in ()).throw(PermissionError('Denied'))
  with patch('subscription_transport.CancellableConnection') as conn:
   with self.assertRaises(PermissionError):self.transport(self.job,[],{},lambda:True,lambda:None)
   conn.assert_not_called()
 def test_response_route_usage_and_selected_account_validated(self):
  class Response:
   status=200
   def getheader(self,name,default=None):return OBSERVED_CONNECTION if name=='X-OmniRoute-Selected-Connection-Id' else default
   def read(self,limit):return json.dumps(dict(model='gpt-5.6-luna',choices=[dict(finish_reason='stop',message={'content':'{"name":"example"}'})],usage=dict(prompt_tokens=5,completion_tokens=8))).encode()
  class Connection:
   sock=None
   def __init__(self,*args,**kwargs):pass
   def request(inner,method,path,body,headers):
    self.assertEqual((method,path),('POST','/v1/chat/completions'));payload=json.loads(body)
    self.assertEqual(payload['model'],'codex/gpt-5.6-luna');self.assertFalse(payload['stream'])
    self.assertNotIn('synthetic-not-a-real-credential',body.decode())
   def getresponse(self):return Response()
   def close(self):pass
  with patch('subscription_transport.CancellableConnection',Connection):
   result=self.transport(self.job,[{'role':'user','content':'Synthetic'}],{},lambda:True,lambda:None)
  self.assertEqual(result['usage']['completion_tokens'],8)
  self.assertEqual(result['provenance'],'real-gateway')
  self.assertEqual(result['content'],{'name':'example'})
 def test_qa_acceptance_limits_and_other_seat_default(self):
  for seat,approved,tokens,accept in [('qa/worker-9',2048,2048,True),('qa/worker-9',2048,2049,False),('qa/worker-9',None,513,False),('design/worker-9',2048,513,False)]:
   with self.subTest(seat=seat,tokens=tokens,approved=approved):
    class Response:
     status=200
     def getheader(inner,name,default=None):return OBSERVED_CONNECTION if name=='X-OmniRoute-Selected-Connection-Id' else default
     def read(inner,limit):return json.dumps(dict(model='gpt-5.6-luna',choices=[dict(finish_reason='stop',message={'content':'{}'})],usage=dict(prompt_tokens=5,completion_tokens=tokens))).encode()
    class Connection:
     sock=None
     def __init__(inner,*a,**kw):pass
     def request(inner,method,path,body,headers):self.assertEqual(json.loads(body)['max_completion_tokens'],512)
     def getresponse(inner):return Response()
     def close(inner):pass
    job=dict(self.job,seat=seat,task={'synthetic':True},qa_acceptance_limit=approved)
    with patch('subscription_transport.CancellableConnection',Connection):
     if accept:self.assertEqual(self.transport(job,[],{},lambda:True,lambda:None)['usage']['completion_tokens'],tokens)
     else:
      with self.assertRaisesRegex(TransportFailure,'reported-output-budget-exceeded'):self.transport(job,[],{},lambda:True,lambda:None)
 def test_wrong_account_fallback_route_and_missing_usage_hold(self):
  for case in ('account','fallback','model','usage','json','redirect'):
   with self.subTest(case=case):
    class Response:
     status=302 if case=='redirect' else 200
     def getheader(inner,name,default=None):
      if name=='X-OmniRoute-Selected-Connection-Id':return 'wrong' if case=='account' else OBSERVED_CONNECTION
      return '1' if case=='fallback' else default
     def read(inner,limit):
      packet=dict(model='wrong' if case=='model' else 'gpt-5.6-luna',choices=[dict(finish_reason='stop',message={'content':'not JSON' if case=='json' else '{}'})])
      if case!='usage':packet['usage']=dict(prompt_tokens=5,completion_tokens=8)
      return json.dumps(packet).encode()
    class Connection:
     sock=None
     def __init__(inner,*a,**kw):pass
     def request(inner,*a,**kw):pass
     def getresponse(inner):return Response()
     def close(inner):pass
    with patch('subscription_transport.CancellableConnection',Connection):
     with self.assertRaises(TransportFailure):self.transport(self.job,[],{},lambda:True,lambda:None)

if __name__=='__main__':unittest.main()
