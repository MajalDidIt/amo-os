import assert from 'node:assert/strict';
import {existsSync} from 'node:fs';
assert.ok(existsSync(new URL('./recorded-results-data.js',import.meta.url)),'Recorded receipt adapter is missing');
const {resultCards,seatLocation,recordedRoutes,cardForSeat,createReadGate,liveState,taskQuality}=await import(new URL('./recorded-results-data.js',import.meta.url));
const departments=['Design','QA','Research','Web Dev','Marketing','Operations','Knowledge','Accessibility','Data Analysis','Customer Experience','Documentation','Product','Brand','Content','Localization','Finance Review','Security Review','Independent Audit'];
const {savedRunId}=await import('./recorded-results-data.js');
assert.equal(savedRunId([{id:'work'},{id:'stop',stop_test:true}],null,null,'stop'),'stop');
assert.equal(savedRunId([{id:'work'},{id:'stop',stop_test:true}],null,'work','stop'),'work');
assert.equal(savedRunId([{id:'work'},{id:'stop',stop_test:true}],'stop','work',null),'stop');
assert.equal(savedRunId([{id:'work'}],null,null,'unknown'),'work');
assert.deepEqual(seatLocation('design/worker-9',departments),{floor:1,index:8,name:'Design worker 9'});
assert.deepEqual(seatLocation('qa/ceo',departments),{floor:2,index:11,name:'QA CEO'});
assert.deepEqual(seatLocation('office/portfolio-delivery',departments),{floor:20,index:1,name:'Delivery manager'});
assert.equal(seatLocation('unknown/worker-1',departments),null);
assert.equal(seatLocation('constructor',departments),null);
const job={id:'saved',status:'Owner review',artifact:{name:'Cedar',role:'Coordinator',summary:'Internal work.',next_step:'Human QA.'},artifact_version:'v2',receipts:[
 {seat:'design/worker-9',stage:'Design draft',at:'2026-12-05T07:36:47Z',artifact_version:'v1',content:{name:'Cedar',role:'Coordinator',summary:'Original draft.',next_step:'QA.'},model:'model-a',usage:{prompt_tokens:2,completion_tokens:3}},
 {seat:'qa/worker-9',stage:'Independent QA',at:'2026-12-05T07:38:24Z',artifact_version:'v2',content:{findings:[]},model:'model-b'},
 {seat:'office/head-chef',stage:'Head Chef synthesis',at:'2026-12-05T07:40:00Z',artifact_version:'v2',content:{position:'recommend',note:'Human review remains required.'},model:'model-c'}]};
const cards=resultCards(job,departments);
assert.equal(cards.length,3);assert.equal(cards[0].stale,true);assert.equal(cards[0].profile.summary,'Original draft.');
assert.equal(cards[1].summary,'No model findings recorded. Human QA is still required.');
assert.equal(cards[2].summary,'Human review remains required.');assert.equal(cards[2].location.floor,20);
assert.deepEqual(resultCards({id:'stopped',status:'Stopped',receipts:[]},departments),[]);
const routes=recordedRoutes(job,departments);assert.equal(routes.length,2);
assert.equal(routes[0].from.floor,1);assert.equal(routes[0].to.floor,2);assert.equal(routes[1].to.floor,20);
assert.equal(routes[1].recorded,true);
assert.deepEqual(recordedRoutes({...job,receipts:[job.receipts[0],{...job.receipts[1],seat:'unknown'},job.receipts[2]]},departments),[]);
assert.equal(typeof cardForSeat,'function','Exact receipt selection is missing');
const repeated=[...cards,{...cards[0],id:'saved:3',version:'v2',stale:false}];
assert.equal(cardForSeat(repeated,{id:'design/worker-9',recordedCardId:'saved:0'}).version,'v1');
assert.equal(cardForSeat(repeated,{id:'design/worker-9'}).version,'v2');
assert.equal(cardForSeat(repeated,{id:'qa/worker-9',recordedCardId:'saved:0'}).seat,'qa/worker-9');
assert.equal(typeof createReadGate,'function','Serialized session-bound polling is missing');
const gate=createReadGate(),old=gate.begin();assert.equal(gate.begin(),null);
gate.invalidate();const fresh=gate.begin();assert.equal(gate.current(old),false);assert.equal(gate.current(fresh),true);
gate.end(old);assert.equal(gate.begin(),null);gate.end(fresh);assert.ok(gate.begin());
const owner={id:'owner',status:'Running',seat:'qa/worker-9',task:{title:'Guide',criteria:['Name QA','Name Stop']},artifact_version:'v1',receipts:[
 {seat:'design/worker-9',stage:'Design draft',artifact_version:'v1',content:{title:'Guide',body:'Draft guide.',next_step:'Human review.'}},
 {seat:'qa/worker-9',stage:'Independent QA',artifact_version:'v1',content:{checks:[{criterion:1,outcome:'pass',quote:'QA',note:'Named.'},{criterion:2,outcome:'issue',quote:'',note:'Stop missing.'}]}}]};
const ownerCards=resultCards(owner,departments);
assert.equal(ownerCards[0].draft?.body,'Draft guide.','Owner draft must be rendered as its actual text');
assert.equal(ownerCards[1].checks?.[1].criterionText,'Name Stop');
assert.equal(typeof liveState,'function','Live state mapper missing');
assert.equal(liveState(owner,departments).isCalling,false);assert.equal(liveState(owner,departments).location.floor,2);
assert.equal(liveState({...owner,events:[{event:'Model request authorized',seat:'qa/worker-9'},{event:'Request dispatched',seat:'qa/worker-9'}]},departments).isCalling,true);
assert.equal(liveState({...owner,events:[{event:'Model request authorized',seat:'qa/worker-9'},{event:'Request dispatched',seat:'qa/worker-9'},{event:'Model request authorized',seat:'qa/worker-9'}]},departments).isCalling,false);
assert.equal(liveState({...owner,status:'Awaiting subscription check'},departments).isCalling,false);
assert.equal(liveState({...owner,status:'Stopped'},departments).active,false);
assert.equal(typeof taskQuality,'function','Version-bound task QA summary missing');
assert.equal(taskQuality({...owner,qa_checks:[],artifact_version:'v1'}).state,'pending');
assert.equal(taskQuality({...owner,qa_version:'v1',artifact_version:'v2',qa_checks:[{outcome:'pass'}]}).state,'pending');
assert.equal(taskQuality({...owner,qa_version:'v1',qa_checks:[{outcome:'issue'}]}).state,'hold');
assert.equal(taskQuality({...owner,qa_version:'v1',qa_checks:[{outcome:'pass'}]}).state,'review');
console.log('Recorded results: exact seats, preserved artifact versions, real receipt-only routes and stopped states passed');
