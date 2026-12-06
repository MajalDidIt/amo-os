import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
class Element{
 constructor(tag){this.tagName=tag;this.children=[];this.value='';this.dataset={};}
 set textContent(value){this.value=String(value);this.children=[];}
 get textContent(){return this.value+this.children.map(n=>n.textContent).join('');}
 append(...nodes){this.children.push(...nodes);}
 replaceChildren(...nodes){this.value='';this.children=nodes;}
}
const source=JSON.parse(readFileSync(new URL('./qa-comparison.json',import.meta.url))),oldDocument=globalThis.document,oldFetch=globalThis.fetch;
let index=0;
async function render(data,{ok=true,invalidJSON=false}={}){
 const root=new Element('section');
 globalThis.document={createElement:tag=>new Element(tag),querySelector:selector=>selector==='#qa-results'?root:null};
 globalThis.fetch=async()=>({ok,status:ok?200:500,json:async()=>{if(invalidJSON)throw new SyntaxError('Synthetic invalid JSON');return data;}});
 await import('./qa-comparison.js?case='+index++);await new Promise(setImmediate);return root;
}
try{
 let root=await render(source);
 assert.ok(root.textContent.includes('Missed defect — recorded PASS is not a correct result'));
 assert.ok(root.textContent.includes(source.rows[1].qwen.finding));
 assert.ok(!root.textContent.includes('GPT · approved'));
 root=await render({...source,rows:[{...source.rows[0],qwen:null}]});assert.ok(root.textContent.includes('No recorded Qwen result'));
 root=await render({...source,rows:[{...source.rows[0],sha256:'unrecognized'}]});assert.ok(root.textContent.includes('Unscored — case expectation is not verified'));assert.ok(root.textContent.includes('GPT comparison: no recorded result'));
 for(const [data,options]of [[{rows:null},{}],[source,{ok:false}],[source,{invalidJSON:true}]]){
  root=await render(data,options);assert.equal(root.textContent,'Saved calibration unavailable. No benchmark or worker ranking can be inferred.');
 }
 console.log('Calibration renderer: missed defect, original evidence, absent/unknown data and malformed/failed reads passed');
}finally{globalThis.document=oldDocument;globalThis.fetch=oldFetch;}
