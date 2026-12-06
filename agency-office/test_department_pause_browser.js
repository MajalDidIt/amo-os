// Playwright. Fresh disposable 127.0.0.1:8767 fixture only.
async page=>{
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8767/');
 const setup=await page.evaluate(async()=>{
  const headers={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  const post=async data=>{
   const response=await fetch('/api/office',{method:'POST',headers,body:JSON.stringify(data)});
   if(!response.ok)throw Error('Fixture setup failed: '+response.status);
   return response.json();
  };
  const job=await post({action:'work-start',template:'data-totals',worker_seat:1,qa_seat:3,
   brief:'Add the approved synthetic values.',source:{subject:'Trial',dataset:'Synthetic',values:[5,8]}});
  const key=await post({action:'agent-issue',seat_id:'data-analysis/worker-1'});
  const bearer={Authorization:'Bearer '+key.token,'Content-Type':'application/json'};
  const claimResponse=await fetch('/api/agents/v1/execution',{method:'POST',headers:bearer,
   body:JSON.stringify({id:job.id,revision:0,operation:'claim'})});
  if(!claimResponse.ok)throw Error('Fixture claim failed: '+claimResponse.status);
  return {id:job.id,token:key.token,claim:await claimResponse.json()};
 });
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#owner-key').press('Enter');
 const panel=page.getByRole('region',{name:'Department claim control'});
 await panel.getByLabel('Department').selectOption({label:'Data Analysis'});
 await panel.getByLabel('Owner reason').fill('Hold drafts while source is reviewed.');
 await panel.getByRole('button',{name:'Pause model claims'}).click();
 await panel.getByText('Paused',{exact:true}).waitFor();
 const after=await page.evaluate(async values=>{
  const owner={'X-Office-Owner':'disposable-browser-owner'};
  const ledger=await (await fetch('/api/office',{headers:owner})).json();
  const row=ledger.runs.find(x=>x.id===values.id);
  const bearer={Authorization:'Bearer '+values.token,'Content-Type':'application/json'};
  const inbox=await (await fetch('/api/agents/v1/inbox',{headers:bearer})).json();
  const retry=await fetch('/api/agents/v1/execution',{method:'POST',headers:bearer,
   body:JSON.stringify({id:values.id,revision:row.revision,operation:'claim'})});
  return {state:row.execution.state,queued:inbox.assignments.some(x=>x.id===values.id),
   rejected:retry.status===400,paused:ledger.department_controls['Data Analysis'].paused};
 },setup);
 if(!after.paused||after.state!=='Canceled'||!after.queued||!after.rejected)
  throw Error('Paused department still claimed work or lost review evidence: '+JSON.stringify(after));
 await panel.getByLabel('Owner reason').fill('Source reviewed.');
 await panel.getByRole('button',{name:'Resume model claims'}).click();
 await panel.getByText('Available',{exact:true}).waitFor();
 await page.route('**/api/office',async route=>{
  if(route.request().method()==='POST'&&route.request().postDataJSON()?.action==='department-pause')
   await route.fulfill({status:403,contentType:'application/json',body:JSON.stringify({error:'Owner key required'})});
  else await route.continue();
 });
 await panel.getByLabel('Owner reason').fill('Attempt after access loss.');
 await panel.getByRole('button',{name:'Pause model claims'}).click();
 await panel.waitFor({state:'hidden'});
 await page.unroute('**/api/office');
 await page.setViewportSize({width:390,height:844});
 if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Control overflows at 390px');
 if(errors.length)throw Error(errors.join('; '));
 return 'Owner UI paused and resumed one floor; active claim canceled, review evidence retained, fresh claim denied';
}
