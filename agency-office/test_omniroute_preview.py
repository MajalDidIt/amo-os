import json
import threading
import unittest
import urllib.request
import urllib.error
from contextlib import contextmanager
from unittest.mock import patch
import server
import browser_fixture
from omniroute_bridge import Bridge
try:from omniroute_preview import PreviewHandler
except ImportError:PreviewHandler=None

class PreviewHTTPTests(unittest.TestCase):
    def setUp(self):self.assertIsNotNone(PreviewHandler,'Authenticated preview endpoints missing')

    @contextmanager
    def running(self):
        bridge=Bridge([dict(seat_id='design/worker-1',gateway_key_id='example',model_route='codex/gpt-5.6-luna')],lambda seat:None)
        with browser_fixture.fixture(0) as listener:
            listener.RequestHandlerClass=PreviewHandler
            listener.omniroute=bridge
            thread=threading.Thread(target=listener.serve_forever);thread.start()
            try:yield listener
            finally:listener.shutdown();thread.join()

    def req(self,listener,path,body=None,owner=True,origin=True):
        base='http://127.0.0.1:'+str(listener.server_port)
        headers={'Content-Type':'application/json'}
        if owner:headers['X-Office-Owner']=browser_fixture.FIXTURE_KEY
        if origin:headers['Origin']=base
        request=urllib.request.Request(base+path,data=None if body is None else json.dumps(body).encode(),headers=headers)
        try:
            with urllib.request.urlopen(request) as r:return r.status,json.load(r)
        except urllib.error.HTTPError as e:return e.code,json.load(e)

    def test_owner_auth_required_for_read_and_probe(self):
        with self.running() as listener:
            self.assertEqual(self.req(listener,'/api/office/omniroute',owner=False)[0],403)
            self.assertEqual(self.req(listener,'/api/office/omniroute',{'action':'probe'},owner=False)[0],403)
            self.assertEqual(self.req(listener,'/api/office/omniroute',{'action':'probe'},origin=False)[0],403)

    def test_owner_reads_one_sanitized_binding_without_resolving_credentials(self):
        with self.running() as listener:
            listener.omniroute.resolver=lambda seat:(_ for _ in ()).throw(AssertionError('A saved binding read must not resolve secrets'))
            with patch.object(listener.omniroute,'probe',side_effect=AssertionError('No provider probe on read')):
                path='/api/office/omniroute?seat_id=design%2Fworker-1'
                self.assertEqual(self.req(listener,path,owner=False)[0],403)
                code,data=self.req(listener,path)
                self.assertEqual(code,200)
                self.assertEqual(data['seat_id'],'design/worker-1')
                self.assertEqual(data['model_route'],'codex/gpt-5.6-luna')
                self.assertNotIn('seats',data)
                self.assertNotIn('gateway_key_id',data)
                self.assertNotIn('credential_reference',data)
                self.assertEqual(data['state'],'bound — not yet checked')
                for query in ('seat_id=unknown','seat_id=design%2Fworker-1&seat_id=qa%2Fworker-1','seat_id=design%2Fworker-1&seat_id=design%2Fworker-1','seat_id=design%2Fworker-1&other=1','other=1','seat_id='):
                    self.assertEqual(self.req(listener,'/api/office/omniroute?'+query)[0],400)

    def test_private_preview_owner_key_is_not_the_shipped_fixture_key(self):
        import omniroute_preview
        self.assertTrue(callable(getattr(omniroute_preview,'private_owner_key',None)),
                        'Real preview needs a separate private Owner key')
        synthetic='synthetic-private-owner-value-32-characters'
        with patch('omniroute_keychain.get',return_value=synthetic):
            self.assertEqual(omniroute_preview.private_owner_key(),synthetic)
        with self.running() as listener,patch.object(server,'OFFICE_KEY',synthetic):
            self.assertEqual(self.req(listener,'/api/office/omniroute')[0],403)

    def test_owner_can_read_and_probe_but_cannot_enable_generation(self):
        with self.running() as listener:
            code,body=self.req(listener,'/api/office/omniroute')
            self.assertEqual(code,200);self.assertEqual(body['bound_seats'],1)
            self.assertFalse(body['inference_enabled'])
            code,body=self.req(listener,'/api/office/omniroute',{'action':'probe','seat_id':'design/worker-1'})
            self.assertEqual(code,200);self.assertEqual(body['state'],'credential unavailable')
            self.assertEqual(self.req(listener,'/api/office/omniroute',{'action':'generate','seat_id':'design/worker-1','approved':True})[0],403)

    def test_authenticated_worker_sees_only_its_own_sanitized_gateway_route(self):
        with self.running() as listener:
            issued=server.office.desk(dict(action='agent-issue',seat_id='design/worker-1'))
            request=urllib.request.Request('http://127.0.0.1:'+str(listener.server_port)+'/api/agents/v1/inbox?seat_id=qa/worker-1',
                headers={'Authorization':'Bearer '+issued['token']})
            with urllib.request.urlopen(request) as response:data=json.load(response)
            self.assertIn('gateway',data,'Worker inbox is not connected to its gateway binding')
            route=data['gateway']
            self.assertEqual(route['seat_id'],'design/worker-1')
            self.assertEqual(route['model_route'],'codex/gpt-5.6-luna')
            self.assertFalse(route['inference_enabled'])
            self.assertNotIn('credential_reference',route)
            self.assertNotIn('gateway_key_id',route)

    def test_unknown_actions_and_seats_fail_closed(self):
        with self.running() as listener:
            self.assertEqual(self.req(listener,'/api/office/omniroute',{'action':'probe','seat_id':'qa/worker-1'})[0],403)
            self.assertEqual(self.req(listener,'/api/office/omniroute',{'action':'set-budget','budget':999})[0],400)

    def test_static_gateway_panel_served_but_source_and_map_not_downloadable(self):
        with self.running() as listener:
            base='http://127.0.0.1:'+str(listener.server_port)
            with urllib.request.urlopen(base+'/omniroute-view.js') as r:self.assertIn(b'This panel verifies catalogs only',r.read())
            for path in ('/omniroute_bridge.py','/omniroute_keychain.py','/omniroute-preview-routing.json'):
                with self.assertRaises(urllib.error.HTTPError) as error:urllib.request.urlopen(base+path)
                self.assertEqual(error.exception.code,404)

if __name__=='__main__':unittest.main()
