import assert from 'node:assert/strict';
const api=await import('./floor-workload.js').catch(()=>({}));
assert.equal(typeof api.floorWorkload,'function','Missing recorded floor workload');
const departments=['Design','QA','Research'];
assert.equal(api.floorWorkload(null,departments)[0].label,'Unlock for workload');
const runs=[
 {id:'draft',section:'Design',status:'Worker',assigned_seats:['design/worker-1'],execution:{state:'Claimed'}},
 {id:'review',section:'Design',status:'Independent QA',assigned_seats:['qa/worker-3']},
 {id:'council',section:'Design',status:'Consultant Room',assigned_seats:['design/ceo','qa/ceo','research/ceo']},
 {id:'waiting',section:'Research',status:'Waiting for prerequisites',assigned_seats:[]},
 {id:'stopped',section:'Design',status:'Stopped',assigned_seats:['design/worker-1']},
 {id:'strategy',section:'Design',status:'Head-Chef Engine',assigned_seats:['office/head-chef']},
];
const rows=api.floorWorkload(runs,departments);
assert.deepEqual(rows.slice(0,3).map(x=>[x.queued,x.claims,x.waiting]),[[1,1,0],[1,0,0],[0,0,1]]);
assert.equal(rows[3].queued,1,'One council case is not three delegates worth of workload');
assert.equal(rows[4].queued,1);
assert.equal(rows[0].label,'1 assigned · 1 claim held');
assert.equal(api.floorWorkload([],departments)[0].label,'No assigned work');
console.log('Floor workload: locked, scoped QA, council deduplication, head, waiting, Stop and claim distinctions passed');
