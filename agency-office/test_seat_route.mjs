import assert from 'node:assert/strict';
const {routeFields}=await import('./seat-route.js');
const sample={seat_id:'design/worker-9',model_route:'codex/gpt-5.6-luna',state:'bound — not yet checked',credential_reference:'DO-NOT-RENDER',gateway_key_id:'PRIVATE-ID'};
const fields=routeFields(sample,'design/worker-9');
assert.deepEqual(fields.slice(0,2),[['Model route','codex/gpt-5.6-luna'],['Catalog evidence','bound — not yet checked']]);
assert.ok(JSON.stringify(fields).includes('Not recorded'));
assert.ok(!JSON.stringify(fields).includes('DO-NOT-RENDER'));assert.ok(!JSON.stringify(fields).includes('PRIVATE-ID'));
assert.throws(()=>routeFields(sample,'qa/worker-9'));
assert.throws(()=>routeFields({...sample,model_route:null},sample.seat_id));
assert.ok(JSON.stringify(routeFields({...sample,assigned_model_listed:true,state:'authenticated — inference gated'},sample.seat_id)).includes('does not prove generation quality'));
console.log('Seat evidence: exact identity, sanitized route, unknown check date and no catalog-quality claim');
const {seatRoute}=await import('./seat-route.js');
class Element{
 constructor(tag){this.tagName=tag;this.children=[];this.value='';}
 set textContent(value){this.value=String(value);this.children=[];}
 get textContent(){return this.value+this.children.map(n=>n.textContent).join('');}
 append(...nodes){this.children.push(...nodes);}
 replaceChildren(...nodes){this.value='';this.children=nodes;}
 setAttribute(name,value){this[name]=value;}
}
const originalDocument=globalThis.document,originalFetch=globalThis.fetch;
globalThis.document={createElement:tag=>new Element(tag)};
const pending=()=>{let resolve;const promise=new Promise(r=>resolve=r);return {promise,resolve};};
const response=(data,status=200)=>({ok:status===200,status,json:async()=>data});
try{
 let key='synthetic-owner';const root=new Element('section'),view=seatRoute(root,()=>key),p=pending();
 globalThis.fetch=()=>p.promise;const read=view.read(sample.seat_id);view.clear();p.resolve(response(sample));await read;
 assert.ok(!root.textContent.includes(sample.model_route));
 const old=pending(),current=pending();let count=0;globalThis.fetch=()=>++count===1?old.promise:current.promise;
 const a=view.read(sample.seat_id),b=view.read('qa/worker-9');current.resolve(response({...sample,seat_id:'qa/worker-9',model_route:'codex/gpt-6-luna'}));await b;old.resolve(response(sample));await a;
 assert.ok(root.textContent.includes('codex/gpt-6-luna'));assert.ok(!root.textContent.includes('codex/gpt-5.6-luna'));
 globalThis.fetch=async()=>response(sample);await view.read('qa/worker-9');assert.ok(root.textContent.includes('unavailable'));assert.ok(!root.textContent.includes(sample.model_route));
 globalThis.fetch=async()=>response({},404);await view.read(sample.seat_id);assert.ok(root.textContent.includes('unavailable'));
 const late=pending();globalThis.fetch=()=>late.promise;const c=view.read(sample.seat_id);key='changed-owner';late.resolve(response(sample));await c;assert.ok(!root.textContent.includes(sample.model_route));
 console.log('Seat read lifecycle: close, changed seat/key, mismatched response and unsupported endpoint passed');
}finally{globalThis.document=originalDocument;globalThis.fetch=originalFetch;}
