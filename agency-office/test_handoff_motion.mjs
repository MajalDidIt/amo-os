import assert from 'node:assert/strict';
const api = await import('./handoff-timeline-data.js').catch(() => ({}));
assert.equal(typeof api.recordedHandoffs, 'function', 'A recorded-handoff route is required');

const departments = ['Design', 'QA', 'Research'];
const run = {
 id: 'real-1', section: 'Design', trail: ['created', 'Worker → Observer', 'Observer → Independent QA',
  'Independent QA → Section CEO', 'Section CEO → Consultant Room', 'Consultant Room → Head-Chef Engine'],
 timeline: [
  {trail_index: 1, at: '2026-12-04T10:00:00Z', actor: 'design/worker-1', from_stage: 'Worker', to_stage: 'Observer'},
  {trail_index: 2, at: '2026-12-04T10:01:00Z', actor: 'design/observer', from_stage: 'Observer', to_stage: 'Independent QA'},
  {trail_index: 3, at: '2026-12-04T10:02:00Z', actor: 'qa/worker-3', from_stage: 'Independent QA', to_stage: 'Section CEO'},
  {trail_index: 4, at: '2026-12-04T10:03:00Z', actor: 'design/ceo', from_stage: 'Section CEO', to_stage: 'Consultant Room'},
  {trail_index: 5, at: '2026-12-04T10:04:00Z', actor: 'design/ceo', from_stage: 'Consultant Room', to_stage: 'Head-Chef Engine'},
  {trail_index: 999, at: '2026-12-04T10:05:00Z', actor: 'fake', from_stage: 'Worker', to_stage: 'Observer'},
 ],
};
const events = api.recordedHandoffs([run], departments);
assert.equal(events.length, 5, 'Only ledger-linked transitions with known endpoints are replayed');
assert.deepEqual(events.map(x => x.to_stage), ['Head-Chef Engine', 'Consultant Room', 'Section CEO', 'Independent QA', 'Observer']);
assert.deepEqual(events[3].from.floor, 1);
assert.deepEqual(events[3].to.floor, 2, 'Independent QA goes to QA, not the originating department');
assert.deepEqual(events[1].to.floor, 19);
assert.deepEqual(events[0].to.floor, 20);
assert.equal(events[0].run_id, 'real-1');
assert.equal(api.recordedHandoffs(null, departments).length, 0, 'Locked state shows no private route');
assert.equal(api.recordedHandoffs([{...run, timeline: []}], departments).length, 0, 'Trail text alone is not replay evidence');
console.log('Recorded handoff route: ledger linkage, QA/council/head floors, order and lock boundary passed');
