import assert from 'node:assert/strict';
const {towerShellPlan}=await import('./atlas-interiors.js').catch(()=>({}));
assert.equal(typeof towerShellPlan,'function','Tower instancing plan is missing');

const designs=[
 ['Design','MATERIAL',0xdeaa84],
 ['QA','VERIFY',0x81d0af],
 ['Research','SOURCE',0xd1b87c],
];
const loads=[{queued:0,claims:0},{queued:2,claims:0},{queued:1,claims:1}];
const plan=towerShellPlan(designs,loads,1);
assert.equal(plan.length,3*22,'Each floor must have one slab, side and rear wall, facade, five columns, twelve furnishings and one signal');
assert.deepEqual([...new Set(plan.map(part=>part.floor))],[0,1,2],
 'Every instance must preserve its pickable floor');
assert.deepEqual(plan.filter(part=>part.part==='facade').map(part=>part.color),
 [0xdeaa84,0x81d0af,0xd1b87c],
 'The whole tower must show each department identity, not only the selected floor');
assert.deepEqual(plan.filter(part=>part.part==='signal').map(part=>part.color),
 [0x60796d,0x75edaf,0xffbe71],
 'No work, assigned work and held claims need distinct physical signals');
assert.equal(plan.find(part=>part.part==='slab'&&part.floor===1).color,0xffbe84,
 'Selection must remain visible after batching');
const expanded=towerShellPlan(Array.from({length:100},(_,index)=>['Department '+index,'',0x81d0af]),[],0);
assert.equal(expanded.length,2200,'One hundred department floors need a bounded instance count');
assert.equal(expanded.at(-1).floor,99,'A later department must retain a pickable floor ID');
console.log('Tower plan keeps floor identity, distinct facades, workload lights and selected floor.');
