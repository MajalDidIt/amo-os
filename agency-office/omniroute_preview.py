"""Isolated Office launcher. Never imports gateway credentials into the live Office."""
import hmac
import json
from pathlib import Path
import secrets
import sqlite3
from urllib.parse import urlparse,parse_qs
from unittest.mock import patch
import browser_fixture
import server
from omniroute_bridge import load_owner_bindings

RUNTIME=Path('/Users/amomajal/Documents/ChatGPT/Amo os/output/.omniroute-v47-runtime')
SOURCE=Path('/private/var/folders/2g/p6sv_lzs52931rdn851tv_1r0000gn/T/amo-office-rehearsal-4w2y9knn/ledger.sqlite')

def private_owner_key():
    import omniroute_keychain
    account='owner/omniroute-preview'
    try:key=omniroute_keychain.get(account)
    except ValueError:
        key=secrets.token_urlsafe(32)
        omniroute_keychain.put(account,key)
    if key==browser_fixture.FIXTURE_KEY or len(key)<32:raise ValueError('Private preview Owner key required')
    return key

class PreviewHandler(browser_fixture.FixtureHandler):
    def authorized(self,write=False):
        base='http://127.0.0.1:'+str(self.server.server_port)
        if (self.headers.get('Host')!=base.removeprefix('http://') or
            not hmac.compare_digest(self.headers.get('X-Office-Owner',''),server.OFFICE_KEY) or
            (write and self.headers.get('Origin')!=base)):
            self.send_json({'error':'Local Owner authentication required'},403)
            return False
        return True

    def do_GET(self):
        if urlparse(self.path).path=='/api/office/omniroute':
            if not self.authorized():return
            query=urlparse(self.path).query
            if not query:self.send_json(self.server.omniroute.status());return
            try:
                values=parse_qs(query,keep_blank_values=True)
                if set(values)!={'seat_id'} or len(values['seat_id'])!=1 or not values['seat_id'][0]:raise ValueError('One seat required')
                self.send_json(self.server.omniroute.seat_status(values['seat_id'][0]))
            except (ValueError,KeyError,PermissionError):self.send_json({'error':'Choose one known seat binding'},400)
            return
        super().do_GET()

    def do_POST(self):
        if urlparse(self.path).path!='/api/office/omniroute':
            return super().do_POST()
        if not self.authorized(write=True):return
        try:
            payload=self.read_json()
            if not isinstance(payload,dict):raise ValueError('Object required')
            action=payload.get('action')
            if action=='generate':
                self.server.omniroute.generate(payload.get('seat_id'),payload)
            elif action=='probe' and set(payload)<={'action','seat_id'}:
                self.send_json(self.server.omniroute.probe(payload['seat_id']) if 'seat_id' in payload else self.server.omniroute.probe_all())
            else:raise ValueError('Only catalog probe is available; inference cannot be enabled here')
        except PermissionError as error:self.send_json({'error':str(error)},403)
        except (ValueError,KeyError):self.send_json({'error':'Invalid catalog probe request'},400)

def main():
    RUNTIME.mkdir(mode=0o700,parents=True,exist_ok=True)
    if RUNTIME.is_symlink() or RUNTIME.resolve()!=RUNTIME or RUNTIME.stat().st_mode&0o077:
        raise ValueError('Private preview runtime required')
    target=RUNTIME/'ledger.sqlite'
    if target.is_symlink():raise ValueError('Redirected preview ledger')
    if not target.exists():
        if not SOURCE.is_file() or SOURCE.is_symlink():raise ValueError('Existing preview snapshot source missing')
        with sqlite3.connect(SOURCE.as_uri()+'?mode=ro',uri=True) as original,sqlite3.connect(target) as copy:
            original.backup(copy)
        target.chmod(0o600)
    settings=dict(OFFICE_KEY=private_owner_key(),RUNTIME=RUNTIME,AUDIO=RUNTIME/'audio',
        ACTIVITY=RUNTIME/'activity.jsonl',INCIDENTS=RUNTIME/'incidents.json',
        CONNECTION_REQUESTS=RUNTIME/'connection_requests.json',INTEGRATION_STATE=RUNTIME/'integration_state.json',
        PROJECTS={'Command Center':server.ROOT})
    with patch.object(server.office,'DB',target),patch.dict(vars(server),settings):
        bridge=load_owner_bindings(server.office.SEATS)
        bridge.resolver.pin_enrollment(RUNTIME/'credential-enrollment.json')
        with server.ThreadingHTTPServer(('127.0.0.1',49334),PreviewHandler) as listener:
            listener.omniroute=bridge
            listener.daemon_threads=False
            print(json.dumps({'preview':'http://127.0.0.1:49334/office.html?floor=20',
                'build':server.BUILD_ID,'bound_seats':len(bridge.bindings),'inference_enabled':False}),flush=True)
            listener.serve_forever()

if __name__=='__main__':main()
