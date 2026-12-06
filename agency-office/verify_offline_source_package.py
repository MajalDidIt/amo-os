"""Verify a source ZIP by launching its manual fixture with stdlib-only Python."""
import argparse,hashlib,json,os,select,stat,subprocess,sys,time,urllib.request,urllib.error,zipfile
from pathlib import Path,PurePosixPath

def startup_record(process,seconds=15):
 deadline=time.monotonic()+seconds;buffer=b''
 while time.monotonic()<deadline:
  if select.select([process.stdout],[],[],min(.2,max(0,deadline-time.monotonic())))[0]:
   chunk=os.read(process.stdout.fileno(),4096)
   if not chunk:raise RuntimeError('Clean source launch ended before readiness')
   buffer+=chunk
   if len(buffer)>65536:raise RuntimeError('Startup output bound exceeded')
   while b'\n' in buffer:
    line,buffer=buffer.split(b'\n',1)
    try:record=json.loads(line)
    except ValueError:continue
    if isinstance(record,dict):return record
  if process.poll() is not None:raise RuntimeError('Clean source launch exited before readiness')
 raise TimeoutError('Clean source launch readiness deadline exceeded')

def verify(archive,destination,python):
 archive=Path(archive).resolve();destination=Path(destination).absolute()
 if destination.exists() or destination.is_symlink():raise FileExistsError('Use a new private destination; nothing is overwritten.')
 if not Path('/usr/bin/sandbox-exec').is_file():raise RuntimeError('macOS sandbox-exec required; no unsandboxed fallback.')
 with zipfile.ZipFile(archive) as z:
  if z.testzip() is not None:raise ValueError('ZIP integrity failed')
  manifest=json.loads(z.read('export-manifest.json'));names=manifest['files']
  if set(z.namelist())!=set(names)|{'export-manifest.json'} or len(z.namelist())!=len(set(z.namelist())):raise ValueError('Unexpected or duplicate archive entries')
  for info in z.infolist():
   path=PurePosixPath(info.filename)
   if path.is_absolute() or '..' in path.parts or '\\' in info.filename or stat.S_ISLNK(info.external_attr>>16):raise ValueError('Unsafe archive entry')
   if info.filename in names and hashlib.sha256(z.read(info)).hexdigest()!=names[info.filename]:raise ValueError('Source manifest mismatch')
  destination.mkdir(mode=0o700);source=destination/'source';source.mkdir(mode=0o700)
  z.extractall(source)
 # The child only accepts inbound loopback test traffic; it needs no outgoing
 # connections at all. The fixture chooses an ephemeral port itself.
 port=0;policy='(version 1)(allow default)(deny network-outbound)'
 launcher='''import json,signal,socket,errno,sys
import browser_fixture
def stop(*args):raise KeyboardInterrupt
signal.signal(signal.SIGTERM,stop)
denied={}
for host,port in [('127.0.0.1',11434),('1.1.1.1',443)]:
 try:
  with socket.create_connection((host,port),timeout=.5):pass
 except OSError as error:denied[host+':'+str(port)]=error.errno in (errno.EPERM,errno.EACCES)
 else:denied[host+':'+str(port)]=False
if not all(denied.values()):raise RuntimeError('Network isolation not established')
try:
 with browser_fixture.fixture(int(sys.argv[1])) as listener:
  print(json.dumps(dict(port=listener.server_port,network_denied=denied,site_packages=any('site-packages' in p for p in sys.path))),flush=True)
  listener.serve_forever()
except KeyboardInterrupt:pass
'''
 # No HOME reassignment, inherited secrets, virtualenv or optional packages.
 process=subprocess.Popen(['/usr/bin/sandbox-exec','-p',policy,str(python),'-E','-s','-S','-B','-u','-c',launcher,str(port)],cwd=source,
  env={'PATH':'/usr/bin:/bin'},stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 try:
  ready=startup_record(process)
  if not ready or ready['site_packages']:raise RuntimeError('No verified stdlib-only launch')
  port=ready['port']
  base='http://127.0.0.1:'+str(port)
  def request(path,body=None,owner=False):
   headers={'Origin':base,'Content-Type':'application/json'}
   if owner:headers['X-Office-Owner']='disposable-browser-owner'
   req=urllib.request.Request(base+path,data=None if body is None else json.dumps(body).encode(),headers=headers)
   try:
    with urllib.request.urlopen(req,timeout=5) as response:return response.status,response.read()
   except urllib.error.HTTPError as error:
    with error:return error.code,error.read()
  assets=['/','/office.html','/field-guide.html','/owner-runner-overview.js','/seat-route.js','/recorded-results.css','/vendor/three/three.module.min.js']
  for asset in assets:
   status,data=request(asset)
   if status!=200 or not data:raise RuntimeError('Packaged asset unavailable: '+asset)
  if request('/api/office')[0]!=403:raise RuntimeError('Private Owner ledger not locked')
  status,data=request('/api/office',dict(action='tower-start',section='Design',seat=1,brief='OFFLINE REHEARSAL ONLY: preserve one approved fact; no model or external actions.'),True)
  if status!=200:raise RuntimeError('Manual commission failed')
  run=json.loads(data)
  status,data=request('/api/office',dict(action='stop',id=run['id'],note='Offline package rehearsal; stop without model execution.'),True)
  stopped=json.loads(data)
  if status!=200 or stopped['status']!='Stopped':raise RuntimeError('Manual Stop failed')
  status,data=request('/api/office',owner=True)
  saved=next(r for r in json.loads(data)['runs'] if r['id']==run['id'])
  if saved['status']!='Stopped' or saved['stop_reason']!=stopped['stop_reason']:raise RuntimeError('Stopped record did not persist')
  result=dict(scope='Same-Mac clean extraction, stdlib-only manual Office fixture; not a clean-device or production deployment',archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),source_files=len(names),
   source=str(source),python=str(python),network_denied=ready['network_denied'],site_packages=False,assets_verified=assets,owner_unauthorized_denied=True,manual_assignment_and_stop=True,
   fixture_credentials_only=True,provider_or_model_calls=False,operational_ledger_restored=False)
 finally:
  process.terminate()
  try:process.wait(timeout=5)
  except subprocess.TimeoutExpired:process.kill();process.wait(timeout=3)
  process.stdout.close();process.stderr.close()
 result['process_terminated']=True
 (destination/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
 return result

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--archive',required=True,type=Path);parser.add_argument('--destination',required=True,type=Path);parser.add_argument('--python',default=Path(sys.executable),type=Path)
 args=parser.parse_args();print(json.dumps(verify(args.archive,args.destination,args.python),indent=2))
