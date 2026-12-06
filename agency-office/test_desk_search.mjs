import assert from 'node:assert/strict';
const api=await import(new URL('./desk-search-data.js',import.meta.url)).catch(()=>({}));
assert.equal(typeof api.searchDesk,'function','Missing scoped desk search');
const seats=[{id:'design/worker-1',section:'Design',role:'Worker',number:1},
 {id:'office/head-chef',section:null,role:'Head-Chef Engine',number:null}];
const runs=[{id:'abc123',section:'Design',seat:1,job:'Coworker profile',brief:'A Persian onboarding guide',status:'Worker',
 profile_facts:{name:'Mina'},profile_versions:[{number:1,version:'oldhash',content:{summary:'obsolete term'}},
 {number:2,version:'newhash',content:{summary:'راهنمای همکار جدید'}}]},
 {id:'review456',section:'Research',seat:2,job:'Research source table',brief:'Review the draft',status:'Owner review',source:{subject:'Source review',source_text:'not indexed private source'}}];
const data={seats,names:{'design/worker-1':'Nova'},runs};
assert.equal(api.searchDesk(data,'design/worker-1').items[0].id,'design/worker-1');
assert.equal(api.searchDesk(data,'nova').items[0].id,'design/worker-1');
assert.equal(api.searchDesk(data,'head-chef').items[0].floor,20);
assert.equal(api.searchDesk(data,'abc123').items[0].id,'abc123');
assert.equal(api.searchDesk(data,'همکار جدید').items[0].version,'newhash');
assert.equal(api.searchDesk(data,'obsolete term').total,0);
assert.equal(api.searchDesk(data,'not indexed private source').total,0);
assert.equal(api.searchDesk(data,'Draft',{floor:1}).total,0);
assert.equal(api.searchDesk(data,'Draft',{floor:3}).items[0].id,'review456');
assert.equal(api.searchDesk(data,'  ').total,0);
const many={seats:[],runs:Array.from({length:26},(_,i)=>({id:'job'+i,job:'Review',brief:'Sample',status:'Worker'}))};
assert.equal(api.searchDesk(many,'Sample').items.length,12);
assert.equal(api.searchDesk(many,'Sample',{offset:24}).items.length,2);
assert.equal(new Set([...api.searchDesk(many,'Sample').items,...api.searchDesk(many,'Sample',{offset:12}).items].map(x=>x.id)).size,24);
assert.equal(api.searchDesk(data,'Nova',{kind:'work'}).total,0);
assert.throws(()=>api.searchDesk(data,'a'.repeat(161)),/160/);
const originalDepartments=['Design','QA','Research','Web Dev','Marketing','Operations','Knowledge',
 'Accessibility','Data Analysis','Customer Experience','Documentation','Product','Brand','Content',
 'Localization','Finance Review','Security Review','Independent Audit'];
const extensions=Array.from({length:82},(_,i)=>'Scale Test '+(i+19));
const expanded={departments:[...originalDepartments,...extensions],seats:[
 ...seats,...extensions.flatMap(section=>Array.from({length:12},(_,i)=>({
  id:section.toLowerCase().replaceAll(' ','-')+'/'+(i<10?'worker-'+(i+1):i===10?'observer':'ceo'),
  role:i<10?'Worker':i===10?'Observer':'Section CEO',number:i<10?i+1:null,section
 })))],runs:[{id:'room-work',section:'Scale Test 100',seat:10,brief:'Extension sample'}]};
assert.equal(api.searchDesk(expanded,'scale test',{floor:21}).total,12);
assert.equal(api.searchDesk(expanded,'scale test',{floor:102}).total,12);
assert.equal(api.searchDesk(expanded,'room-work',{floor:102}).items[0].station,10);
assert.equal(api.searchDesk(expanded,'head-chef',{floor:20}).total,1);
const pageIds=Array.from({length:82},(_,i)=>api.searchDesk(expanded,'scale test',{offset:i*12}).items).flat().map(x=>x.id);
assert.equal(new Set(pageIds).size,984);
console.log('Desk search: identity, name, job, current artifact, Persian, scope, pagination, bounds passed');
