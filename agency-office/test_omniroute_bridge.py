import importlib.util
import http.client
import json
import os
import threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import unittest
from unittest.mock import patch

try:from omniroute_bridge import Bridge,GatewayUnavailable
except ImportError:Bridge=None;GatewayUnavailable=ValueError

class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(Bridge,'Server-side gateway bridge is missing')
        self.binding={'seat_id':'design/worker-1','model_route':'codex/gpt-5.6-luna','gateway_key_id':'sample-id'}
        self.calls=[]
        def resolver(seat):
            if seat!='design/worker-1':raise ValueError('wrong seat')
            return 'synthetic-credential-for-unit-test'
        self.bridge=Bridge([self.binding],resolver)

    def test_status_never_contains_credentials_and_starts_gated(self):
        status=self.bridge.status()
        self.assertEqual(status['bound_seats'],1)
        self.assertEqual(status['catalog_authenticated'],0)
        self.assertFalse(status['inference_enabled'])
        self.assertNotIn('synthetic-credential-for-unit-test',json.dumps(status))

    def test_catalog_success_binds_exact_seat_and_model(self):
        def response(request,timeout):
            self.assertEqual(request.full_url,'http://127.0.0.1:20128/v1/models')
            self.assertEqual(request.get_method(),'GET')
            self.assertEqual(request.get_header('Authorization'),'Bearer synthetic-credential-for-unit-test')
            return Reply({'data':[{'id':'codex/gpt-5.6-luna'}]})
        with patch.object(self.bridge.opener,'open',side_effect=response):
            result=self.bridge.probe('design/worker-1')
        self.assertEqual(result['state'],'authenticated — inference gated')
        self.assertTrue(result['assigned_model_listed'])
        self.assertEqual(self.bridge.status()['catalog_authenticated'],1)

    def test_catalog_missing_route_does_not_claim_ready(self):
        with patch.object(self.bridge.opener,'open',return_value=Reply({'data':[{'id':'other-model'}]})):
            result=self.bridge.probe('design/worker-1')
        self.assertEqual(result['state'],'assigned model unavailable')
        self.assertEqual(self.bridge.status()['catalog_authenticated'],0)

    def test_missing_credential_does_not_use_another_seat(self):
        self.bridge.resolver=lambda seat:None
        with patch.object(self.bridge.opener,'open') as network:
            result=self.bridge.probe('design/worker-1')
            network.assert_not_called()
        self.assertEqual(result['state'],'credential unavailable')

    def test_unknown_seat_denied_before_credential_read(self):
        with patch.object(self.bridge,'resolver') as secret:
            with self.assertRaises(PermissionError):self.bridge.probe('qa/worker-1')
            secret.assert_not_called()

    def test_gateway_outage_is_sanitized_and_no_fallback(self):
        with patch.object(self.bridge.opener,'open',side_effect=OSError('synthetic-credential-for-unit-test')) as network:
            result=self.bridge.probe('design/worker-1')
        self.assertEqual(result['state'],'gateway unavailable')
        self.assertEqual(network.call_count,1)
        self.assertNotIn('synthetic-credential',json.dumps(result))

    def test_generation_denied_before_secret_or_network_even_with_forged_approval(self):
        with patch.object(self.bridge,'resolver') as secret,patch.object(self.bridge.opener,'open') as network:
            with self.assertRaises(PermissionError):
                self.bridge.generate('design/worker-1',{'approved':True,'budget':999,'messages':[]})
            secret.assert_not_called();network.assert_not_called()

    def test_stopped_request_is_denied_before_dispatch(self):
        with self.assertRaisesRegex(PermissionError,'Stopped'):
            self.bridge.adapter('design/worker-1')([],None,{'seconds':5,'output_tokens':64},lambda:False)

    def test_active_request_is_still_inference_gated(self):
        with self.assertRaisesRegex(PermissionError,'approval'):
            self.bridge.adapter('design/worker-1')([],None,{'seconds':5,'output_tokens':64},lambda:True)

    def test_duplicate_seat_and_duplicate_key_records_rejected(self):
        with self.assertRaises(ValueError):Bridge([self.binding,self.binding],lambda seat:None)
        with self.assertRaises(ValueError):Bridge([self.binding,dict(self.binding,seat_id='qa/worker-1')],lambda seat:None)

    def test_unapproved_model_and_secret_fields_rejected(self):
        with self.assertRaises(ValueError):Bridge([dict(self.binding,model_route='auto/any')],lambda seat:None)
        with self.assertRaises(ValueError):Bridge([dict(self.binding,api_key='synthetic-key')],lambda seat:None)

    def test_redirect_is_not_followed_or_retried(self):
        import urllib.request
        import urllib.error
        import omniroute_bridge
        hits=[]
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                hits.append(self.path)
                self.send_response(302 if self.path=='/start' else 200)
                if self.path=='/start':self.send_header('Location','/destination')
                self.end_headers();self.wfile.write(b'{}')
            def log_message(self,*args):pass
        with ThreadingHTTPServer(('127.0.0.1',0),Handler) as listener:
            thread=threading.Thread(target=listener.serve_forever);thread.start()
            try:
                # Only the trusted-peer connect boundary is replaced for this
                # synthetic local HTTP server; installed redirect policy is real.
                with patch.object(omniroute_bridge.TrustedTunnelConnection,'connect',http.client.HTTPConnection.connect):
                    with self.assertRaises(urllib.error.HTTPError) as error:
                        self.bridge.opener.open('http://127.0.0.1:'+str(listener.server_port)+'/start',timeout=2)
                self.assertEqual(error.exception.code,302)
                self.assertEqual(hits,['/start'])
            finally:listener.shutdown();thread.join()

    def test_incomplete_response_replaces_previous_success_and_batch_continues(self):
        with patch.object(self.bridge.opener,'open',return_value=Reply({'data':[{'id':'codex/gpt-5.6-luna'}]})):
            self.bridge.probe('design/worker-1')
        with patch.object(self.bridge.opener,'open',side_effect=http.client.IncompleteRead(b'')):
            status=self.bridge.probe_all()
        self.assertEqual(status['catalog_authenticated'],0)
        self.assertEqual(status['seats'][0]['state'],'gateway unavailable')

    def test_missing_tunnel_is_denied_before_any_bearer_is_sent(self):
        import omniroute_bridge
        with patch.object(omniroute_bridge,'verified_tunnel_pid',side_effect=GatewayUnavailable('No tunnel')):
            connection=omniroute_bridge.TrustedTunnelConnection('127.0.0.1',20128,timeout=1)
            with self.assertRaises(GatewayUnavailable):connection.connect()

    def test_changed_manager_slot_is_not_accepted(self):
        import omniroute_bridge
        resolver=omniroute_bridge.CredentialResolver({'design/worker-1':'synthetic-workbook-value'},
            {'office/portfolio-delivery':'synthetic-original-manager'},lambda:b'approved',b'approved')
        with patch('omniroute_keychain.get',return_value='synthetic-wrong-manager'):
            with self.assertRaises(ValueError):resolver('office/portfolio-delivery')

    def test_manager_enrollment_cannot_silently_change_on_restart(self):
        import omniroute_bridge
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'enrollment.json'
            resolver=omniroute_bridge.CredentialResolver({}, {'office/portfolio-delivery':'synthetic-original'},lambda:b'approved',b'approved')
            resolver.pin_enrollment(path)
            replacement=omniroute_bridge.CredentialResolver({}, {'office/portfolio-delivery':'synthetic-other'},lambda:b'approved',b'approved')
            with self.assertRaises(ValueError):replacement.pin_enrollment(path)

    @unittest.skipUnless(os.environ.get('AMO_PRIVATE_BINDING_VERIFY')=='1','Opt-in private local inventory verification')

    def test_private_workbook_loads_all_220_owner_bindings_without_secret_export(self):
        # This is read-only and performs no network or generation.
        import office
        from omniroute_bridge import load_owner_bindings
        bridge=load_owner_bindings(office.SEATS)
        status=bridge.status()
        self.assertEqual(status['bound_seats'],220)
        self.assertEqual(len({s['gateway_key_id'] for s in status['seats']}),220)
        self.assertEqual(len({s['seat_id'] for s in status['seats']}),220)
        self.assertEqual(sum(s['seat_id'].startswith('office/portfolio-') for s in status['seats']),3)
        raw=json.dumps(status)
        safe=all(bridge.resolver(seat) not in raw for seat in bridge.bindings)
        self.assertTrue(safe,'Credential detected in sanitized metadata; details withheld')

class Reply:
    status=200
    def __init__(self,body):self.raw=json.dumps(body).encode()
    def read(self,limit):return self.raw[:limit]
    def __enter__(self):return self
    def __exit__(self,*args):pass

if __name__=='__main__':unittest.main()
