import assert from 'node:assert/strict';
const api=await import('./handoff-timeline-data.js').catch(()=>({}));
assert.equal(typeof api.timelineRows,'function','Missing handoff timeline data');
const now=Date.parse('2026-12-04T10:00:00Z');
assert.equal(api.relativeAge('2026-12-04T09:58:00+00:00',now),'2 minutes ago');
assert.equal(api.relativeAge('2026-12-04T09:00:00Z',now),'1 hour ago');
assert.equal(api.relativeAge('2026-12-02T10:00:00Z',now),'2 days ago');
assert.equal(api.relativeAge('2026-12-04T09:59:50Z',now),'Less than a minute ago');
assert.equal(api.relativeAge('2026-12-04T10:01:00Z',now),'Ahead of this device clock');
assert.equal(api.relativeAge('2026-12-04T10:00:00',now),'Time not recorded');
assert.equal(api.relativeAge(null,now),'Time not recorded');
const r={trail:['Old undated handoff','New draft','Return requested'],timeline:[
 {trail_index:1,at:'2026-12-04T09:00:00Z',actor:'design/worker-1',from_stage:'Worker',to_stage:'Observer',artifact_version:'abc',artifact_number:1},
 {trail_index:2,at:'2026-12-04T09:30:00Z',actor:'design/observer',from_stage:'Observer',to_stage:'Worker'}]};
const before=JSON.stringify(r),rows=api.timelineRows(r);
assert.equal(rows.length,3);assert.equal(rows[0].at,null);assert.equal(rows[0].actor,'Actor not recorded');
assert.equal(rows[1].actor,'design/worker-1');assert.equal(rows[1].note,'New draft');
assert.equal(rows[1].artifact_version,'abc');assert.equal(rows[2].from_stage,'Observer');
assert.equal(JSON.stringify(r),before,'Rendering cannot backfill or reorder ledger evidence');
assert.deepEqual(api.timelineRows({trail:[]}),[]);
console.log('Timeline: order, missing dates, explicit timezone, relative ages, clock skew and immutable evidence passed');
