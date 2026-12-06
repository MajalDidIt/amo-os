import assert from 'node:assert/strict';
import {ownerRunnerOverview} from './owner-runner-overview.js';
// Minimal DOM boundary for the real component, not a replacement component.
class Element{
 constructor(tag){this.tagName=tag;this.children=[];this.value='';this.disabled=false;this.dataset={};}
 set textContent(value){this.value=String(value);this.children=[];}
 get textContent(){return this.value+this.children.map(n=>n.textContent).join('');}
 append(...nodes){this.children.push(...nodes);}
 replaceChildren(...nodes){this.value='';this.children=nodes;}
 setAttribute(name,value){this[name]=value;}
}
const originalDocument=globalThis.document,originalFetch=globalThis.fetch,originalTimer=globalThis.setTimeout;
globalThis.document={createElement:tag=>new Element(tag)};
const pending=()=>{let resolve;const promise=new Promise(r=>resolve=r);return {promise,resolve};};
const response=(runs,status=200)=>({ok:status===200,status,json:async()=>({runs})});
const run=title=>({id:title,task:{title},status:'Owner review',stage:'Head Chef synthesis',calls:2,artifact_version:'v1',receipts:[]});
function fixture(){let key='synthetic-owner';const root=new Element('section'),view=ownerRunnerOverview(root,()=>key);return {root,view,key:value=>key=value,refresh:()=>root.children.find(e=>e.tagName==='button')};}
try{
 let f=fixture(),p=pending();globalThis.fetch=()=>p.promise;
 let loading=f.view.load();f.view.clear();p.resolve(response([run('Private late draft')]));await loading;
 assert.ok(!f.root.textContent.includes('Private late draft'));assert.equal(f.refresh().disabled,true);

 f=fixture();p=pending();globalThis.fetch=()=>p.promise;loading=f.view.load();f.key('changed-owner');p.resolve(response([run('Wrong-session draft')]));await loading;
 assert.ok(!f.root.textContent.includes('Wrong-session draft'));

 f=fixture();const first=pending(),second=pending();let reads=0;
 globalThis.fetch=()=>++reads===1?first.promise:second.promise;
 const old=f.view.load(),current=f.view.load();second.resolve(response([run('Current draft')]));await current;first.resolve(response([run('Obsolete draft')]));await old;
 assert.ok(f.root.textContent.includes('Current draft'));assert.ok(!f.root.textContent.includes('Obsolete draft'));assert.equal(f.refresh().disabled,false);

 f=fixture();globalThis.fetch=async()=>response([],404);await f.view.load();
 assert.ok(f.root.textContent.includes('does not expose'));assert.ok(!f.root.textContent.includes('0 saved work'));
 globalThis.fetch=async()=>response([]);await f.view.load();assert.ok(f.root.textContent.includes('No model work is recorded'));
 globalThis.fetch=async()=>response([{id:null,status:'Owner review'}]);await f.view.load();assert.ok(f.root.textContent.includes('unavailable'));assert.ok(!f.root.textContent.includes('No model work is recorded'));

 globalThis.fetch=async()=>response([run('Previously private')]);await f.view.load();
 globalThis.fetch=async()=>response([],403);await f.view.load();assert.ok(!f.root.textContent.includes('Previously private'));assert.ok(f.root.textContent.includes('unavailable'));

 globalThis.setTimeout=(callback,ms)=>originalTimer(callback,Math.min(ms,10));
 globalThis.fetch=(url,options)=>new Promise((resolve,reject)=>{
  assert.equal(options.method,undefined);assert.equal(options.cache,'no-store');
  options.signal.addEventListener('abort',()=>reject(new DOMException('Aborted','AbortError')),{once:true});
 });
 await f.view.load();assert.ok(f.root.textContent.includes('unavailable'));assert.equal(f.refresh().disabled,false);
 console.log('Owner handoff component: clear/key-change/overlap, unavailable vs empty, malformed, denied and timeout passed');
}finally{globalThis.document=originalDocument;globalThis.fetch=originalFetch;globalThis.setTimeout=originalTimer;}
