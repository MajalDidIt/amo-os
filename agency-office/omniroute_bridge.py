"""Server-only credential bindings. Catalog access is not inference approval."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import hashlib
import http.client
import io
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request

BASE='http://127.0.0.1:20128/v1'
ROUTES=frozenset({'codex/gpt-5.6-luna','codex/gpt-6-luna','codex/gpt-6.1-terra','codex/gpt-6.1-sol','codex/gpt-6.2-sol'})
MANAGERS={
 'office/portfolio-delivery':('AgencyPortfolioDeliveryGPT62Sol','00d76329-c4d6-40a1-acd8-31581e86cfbf'),
 'office/portfolio-growth':('AgencyPortfolioGrowthGPT62Sol','01a7b497-249f-42cb-911c-26e2d29d0500'),
 'office/portfolio-operations':('AgencyPortfolioOperationsGPT62Sol','08c6e275-1039-4d25-8844-d299bbc5f730'),
}
BOOK=Path('/Users/amomajal/Documents/ChatGPT/omni route installation/outputs/agency-seat-routing-2026-12-05/Agency_Seat_Model_Map.xlsx')
BOOK_SHA='7e5a7e2387581e6fd945d7aa1038f4bfcd26d68656ed175fcd3a881dc850fce1'

class GatewayUnavailable(ValueError):pass

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

def verified_tunnel_pid():
    """Verify the SSH process, user, strict host checking and exact VPS forward."""
    import ctypes
    try:
        raw=subprocess.check_output(['/usr/sbin/lsof','-nP','-iTCP:20128','-sTCP:LISTEN','-Fp'],timeout=2,text=True,stderr=subprocess.DEVNULL)
        pids={int(line[1:]) for line in raw.splitlines() if line.startswith('p')}
        if len(pids)!=1:raise ValueError('Ambiguous listener')
        pid=pids.pop()
        argv=shlex.split(subprocess.check_output(['/bin/ps','-p',str(pid),'-o','uid=,command='],timeout=2,text=True))
        libproc=ctypes.CDLL('/usr/lib/libproc.dylib');buffer=ctypes.create_string_buffer(4096)
        if not libproc.proc_pidpath(pid,buffer,len(buffer)) or buffer.value!=b'/usr/bin/ssh':raise ValueError('Not SSH')
        if int(argv.pop(0))!=os.getuid() or argv[0]!='/usr/bin/ssh':raise ValueError('Wrong tunnel owner')
        required=[('-L','127.0.0.1:20128:127.0.0.1:20128'),('-i','/Users/amomajal/.ssh/omniroute_vps_client'),
                  ('-o','StrictHostKeyChecking=yes'),('-o','IdentitiesOnly=yes')]
        if argv[-1]!='omni-client@179.67.198.179' or any(not any(argv[i:i+2]==list(pair) for i in range(len(argv)-1)) for pair in required):
            raise ValueError('Unexpected forward')
        return pid
    except (OSError,ValueError,subprocess.SubprocessError):raise GatewayUnavailable('Trusted SSH tunnel unavailable') from None

class TrustedTunnelConnection(http.client.HTTPConnection):
    def connect(self):
        if (self.host,self.port)!=('127.0.0.1',20128):raise GatewayUnavailable('Unapproved gateway destination')
        pid=verified_tunnel_pid()
        super().connect()
        try:
            # Authenticate the accepted TCP peer BEFORE HTTP sends Authorization.
            # Replacing a listener after this check cannot inherit this TCP stream.
            peer='n127.0.0.1:20128->127.0.0.1:'+str(self.sock.getsockname()[1])
            sockets=subprocess.check_output(['/usr/sbin/lsof','-nP','-a','-p',str(pid),'-iTCP','-Fn'],timeout=2,text=True,stderr=subprocess.DEVNULL)
            if peer not in sockets.splitlines() or '->179.67.198.179:22' not in sockets or verified_tunnel_pid()!=pid:
                raise GatewayUnavailable('SSH peer identity changed')
        except (OSError,ValueError,subprocess.SubprocessError):
            self.close();raise GatewayUnavailable('Trusted SSH peer unavailable') from None

class TrustedTunnelHandler(urllib.request.HTTPHandler):
    def http_open(self,request):return self.do_open(TrustedTunnelConnection,request)

class Bridge:
    def __init__(self,bindings,resolver):
        allowed={'seat_id','model_route','gateway_key_id','gateway_key_name','credential_reference'}
        self.bindings={};ids=set()
        for b in bindings:
            if (not isinstance(b,dict) or set(b)-allowed or b.get('model_route') not in ROUTES or
                not isinstance(b.get('seat_id'),str) or not b.get('gateway_key_id') or
                b['seat_id'] in self.bindings or b['gateway_key_id'] in ids):
                raise ValueError('Invalid or duplicate seat binding')
            self.bindings[b['seat_id']]=dict(b)
            ids.add(b['gateway_key_id'])
        self.resolver=resolver
        self.opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect(),TrustedTunnelHandler())
        self.lock=threading.Lock();self.checks={}
        self.batch_lock=threading.Lock();self.last_batch=0;self.request_slots=threading.BoundedSemaphore(4)
        self.seat_locks={s:threading.Lock() for s in self.bindings}

    def binding(self,seat):
        if not isinstance(seat,str) or seat not in self.bindings:
            raise PermissionError('Unknown gateway seat')
        return self.bindings[seat]

    def status(self):
        with self.lock:
            seats=[dict(self.bindings[s],**self.checks.get(s,{'state':'bound — not yet checked'})) for s in sorted(self.bindings)]
        return dict(base_url=BASE,bound_seats=len(seats),catalog_authenticated=sum(s.get('assigned_model_listed',False) for s in seats),
                    last_checked_at=min((s['checked_at'] for s in seats if s.get('checked_at')),default=None),
                    batch_running=self.batch_lock.locked(),
                    inference_enabled=False,paid_calls_enabled=False,extra_credits_enabled_by_preview=False,
                    provider_inference_calls=0,seats=seats,
                    billing='Shared Codex OAuth subscription quota; extra credits were Off when inspected. USD counters are estimates.',
                    limitation='Catalog authentication does not prove generation quality or actual upstream model identity. No inference approved.')

    def seat_status(self,seat):
        binding=self.binding(seat)
        with self.lock:check=dict(self.checks.get(seat,{'state':'bound — not yet checked'}))
        return dict(seat_id=seat,model_route=binding['model_route'],inference_enabled=False,**check)

    def probe(self,seat):
        binding=self.binding(seat)
        with self.seat_locks[seat],self.request_slots:
            return self._probe(seat,binding)

    def _probe(self,seat,binding):
        result=dict(checked_at=datetime.now(timezone.utc).isoformat(),assigned_model_listed=False)
        with self.lock:self.checks[seat]=dict(result,state='checking catalog')
        try:secret=self.resolver(seat)
        except Exception:secret=None
        if not isinstance(secret,str) or len(secret)<24:
            result['state']='credential unavailable'
        else:
            request=urllib.request.Request(BASE+'/models',headers={'Authorization':'Bearer '+secret})
            try:
                with self.opener.open(request,timeout=8) as response:
                    raw=response.read(2_000_001)
                    if len(raw)>2_000_000 or response.status!=200:raise ValueError('Invalid catalog')
                    data=json.loads(raw)
                    if not isinstance(data,dict) or not isinstance(data.get('data'),list):raise ValueError('Invalid catalog')
                    ids=[x.get('id') for x in data['data'] if isinstance(x,dict)]
                    listed=binding['model_route'] in ids or binding['model_route'].split('/',1)[1] in ids
                    result.update(http_status=200,assigned_model_listed=listed,catalog_model_count=len(ids),
                                  state='authenticated — inference gated' if listed else 'assigned model unavailable')
            except urllib.error.HTTPError as error:
                result.update(http_status=error.code,state='authentication rejected' if error.code in (401,403) else 'gateway unavailable')
                error.close()
            except (OSError,ValueError,TypeError,http.client.HTTPException):result['state']='gateway unavailable'
            finally:secret=None
        with self.lock:self.checks[seat]=result
        return dict(binding,**result)

    def probe_all(self):
        if not self.batch_lock.acquire(blocking=False):return self.status()
        try:
            if time.monotonic()-self.last_batch<30:
                return dict(self.status(),notice='Catalog batch cooldown; showing last verified results')
            deadline=time.monotonic()+60
            def bounded(seat):
                if time.monotonic()>deadline:
                    with self.lock:self.checks[seat]=dict(state='catalog check time budget exhausted',assigned_model_listed=False)
                    return
                return self.probe(seat)
            with ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(bounded,self.bindings))
            self.last_batch=time.monotonic()
        finally:self.batch_lock.release()
        return self.status()

    def generate(self,seat,request):
        self.binding(seat)
        # Deliberately no inference-enabling API or client-supplied approval flag.
        # No secret resolution, chat POST, quota use or automatic fallback here.
        raise PermissionError('Owner task and quota approval required; inference is disabled in this preview')

    def adapter(self,seat):
        self.binding(seat)
        def model(messages,schema,limits,probe):
            if not probe():raise PermissionError('Stopped assignment; gateway dispatch denied')
            return self.generate(seat,dict(messages=messages,schema=schema,limits=limits))
        return model

def safe_book_bytes():
    if BOOK.resolve()!=BOOK or BOOK.is_symlink():raise ValueError('Redirected workbook')
    fd=os.open(BOOK,os.O_RDONLY|os.O_NOFOLLOW)
    with os.fdopen(fd,'rb') as stream:
        before=os.fstat(stream.fileno())
        if before.st_uid!=os.getuid() or before.st_mode&0o077:raise ValueError('Workbook no longer private')
        raw=stream.read(8_000_001);after=os.fstat(stream.fileno())
        if (len(raw)>8_000_000 or (before.st_dev,before.st_ino,before.st_size,before.st_mtime_ns)!=
            (after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns) or hashlib.sha256(raw).hexdigest()!=BOOK_SHA):
            raise ValueError('Workbook identity changed')
        return raw

class CredentialResolver:
    def __init__(self,credentials,managers,book_reader,approved_book):
        self.credentials=credentials
        self.manager_fingerprints={s:hashlib.sha256(v.encode()).digest() for s,v in managers.items()}
        self.book_reader=book_reader;self.book_digest=hashlib.sha256(approved_book).digest()

    def pin_enrollment(self,path):
        expected={s:h.hex() for s,h in self.manager_fingerprints.items()}
        try:fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        except FileExistsError:
            fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
            with os.fdopen(fd) as stream:
                stat=os.fstat(stream.fileno())
                if stat.st_uid!=os.getuid() or stat.st_mode&0o077:raise ValueError('Enrollment record no longer private')
                if json.loads(stream.read(4096))!=expected:raise ValueError('Manager enrollment changed; Owner review required')
        else:
            with os.fdopen(fd,'w') as stream:json.dump(expected,stream);stream.flush();os.fsync(stream.fileno())

    def __call__(self,seat):
        import omniroute_keychain
        if hashlib.sha256(self.book_reader()).digest()!=self.book_digest:raise ValueError('Workbook changed')
        if seat in self.manager_fingerprints:
            current=omniroute_keychain.get(seat)
            if hashlib.sha256(current.encode()).digest()!=self.manager_fingerprints[seat]:raise ValueError('Manager credential changed; re-enrollment required')
            return current
        return self.credentials[seat]

def load_owner_bindings(expected_seats):
    """Use the unchanged protected workbook in memory; no credential export."""
    try:import openpyxl
    except ModuleNotFoundError:
        # Existing approved bundled read-only dependency, not an installation.
        bundle='/Users/amomajal/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/lib/python3.12/site-packages'
        if not (Path(bundle)/'openpyxl/__init__.py').is_file():raise ValueError('Approved workbook reader unavailable')
        sys.path.append(bundle)
        import openpyxl
    import omniroute_keychain
    raw=safe_book_bytes()
    workbook=openpyxl.load_workbook(io.BytesIO(raw),read_only=True,data_only=True)
    try:
        sheet=workbook['Seat map'];sheet.reset_dimensions()
        bindings=[];credentials={}
        for number,row in enumerate(sheet.iter_rows(min_row=9,max_col=22,values_only=True),9):
            if not row[1]:continue
            if row[1] in credentials:raise ValueError('Duplicate workbook seat')
            bindings.append(dict(seat_id=row[1],model_route=row[17],gateway_key_name=row[13],gateway_key_id=row[21],
                credential_reference=dict(source='Protected Owner workbook',sheet='Seat map',row=number)))
            credentials[row[1]]=row[14]
    finally:workbook.close()
    if len(bindings)!=217:raise ValueError('Workbook inventory changed')
    managers={}
    for seat,(name,key_id) in MANAGERS.items():
        bindings.append(dict(seat_id=seat,model_route='codex/gpt-6.2-sol',gateway_key_name=name,gateway_key_id=key_id,
                             credential_reference=dict(source='macOS Keychain',service=omniroute_keychain.SERVICE.decode())))
        managers[seat]=omniroute_keychain.get(seat)
    combined={**credentials,**managers}
    if set(combined)!=set(expected_seats) or len(combined)!=220:raise ValueError('Office and gateway seat inventories differ')
    if any(not isinstance(k,str) or len(k)<24 for k in combined.values()) or len(set(combined.values()))!=220:
        raise ValueError('Credentials are missing or duplicated')
    return Bridge(bindings,CredentialResolver(credentials,managers,safe_book_bytes,raw))
