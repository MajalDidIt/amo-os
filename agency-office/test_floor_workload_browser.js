// Disposable ledger, real handoff and Stop update the operating directory.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 const design=page.locator('#directory [data-floor="0"]'),qa=page.locator('#directory [data-floor="1"]');
 await design.getByText('Unlock for workload',{exact:true}).waitFor({timeout:2000});
 const uid=await page.evaluate(async()=>{
  const h={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  const r=await fetch('/api/office',{method:'POST',headers:h,body:JSON.stringify({action:'profile-start',design_seat:1,qa_seat:3,name:'Mina',profile_role:'Designer',brief:'Directory load rehearsal.'})});return (await r.json()).id;
 });
 await page.locator('#office-key').fill('disposable-browser-owner');await page.locator('#office-open').click();
 await design.getByText('1 assigned',{exact:true}).waitFor();await qa.getByText('No assigned work',{exact:true}).waitFor();
 await page.evaluate(async uid=>{
  const h={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  for(const [stage,note,artifact] of [['Worker','Draft ready.',{name:'Mina',role:'Designer',summary:'Designs interfaces.',next_step:'Check source facts.'}],['Observer','Ready for independent QA.']]){
   const data=await (await fetch('/api/office',{headers:h})).json(),run=data.runs.find(x=>x.id===uid);
   const issued=await (await fetch('/api/office',{method:'POST',headers:h,body:JSON.stringify({action:'agent-issue',seat_id:stage==='Worker'?'design/worker-1':'design/observer'})})).json();
   const r=await fetch('/api/agents/v1/decision',{method:'POST',headers:{Authorization:'Bearer '+issued.token,'Content-Type':'application/json'},body:JSON.stringify({id:uid,decision:'advance',revision:run.revision,note,artifact,artifact_version:run.profile_versions.at(-1)?.version})});if(!r.ok)throw Error((await r.json()).error);
  }
 },uid);
 await page.locator('#office-refresh').click();
 await design.getByText('No assigned work',{exact:true}).waitFor();await qa.getByText('1 assigned',{exact:true}).waitFor();
 await page.evaluate(async uid=>{await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},body:JSON.stringify({action:'stop',id:uid,note:'End directory rehearsal.'})})},uid);
 await page.locator('#office-refresh').click();await qa.getByText('No assigned work',{exact:true}).waitFor();
 await page.locator('#office-key').fill('');await qa.getByText('Unlock for workload',{exact:true}).waitFor();
 return 'Locked counts unknown; real Design→QA handoff moves directory load; Stop removes it; lock clears counts.';
}
