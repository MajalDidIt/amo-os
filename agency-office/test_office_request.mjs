// Real HTTP boundaries: headers, stalled bodies, invalid JSON and cancellation.
import assert from 'node:assert/strict';
import http from 'node:http';
const api=await import('./office-request.js').catch(()=>({}));
assert.equal(typeof api.officeRequest,'function','Missing bounded Office request');
const server=http.createServer((req,res)=>{
 if(req.url==='/headers')return;
 if(req.url==='/body'){res.writeHead(200,{'Content-Type':'application/json'});res.write('{');return}
 if(req.url==='/invalid'){res.end('not json');return}
 res.writeHead(403,{'Content-Type':'application/json'});res.end('{"error":"Denied"}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
try{
 for(const path of ['/headers','/body']){
  const began=Date.now();await assert.rejects(api.officeRequest(base+path,{},60),e=>e.name==='AbortError'||e.name==='TimeoutError');
  assert.ok(Date.now()-began<1500,'Request exceeded bounded test deadline');
 }
 await assert.rejects(api.officeRequest(base+'/invalid'),SyntaxError);
 const denied=await api.officeRequest(base+'/denied');assert.equal(denied.status,403);assert.equal(denied.data.error,'Denied');
}finally{server.closeAllConnections();await new Promise(r=>server.close(r))}
console.log('Office request: stalled headers/body bounded; invalid JSON rejected; HTTP status and error preserved');
