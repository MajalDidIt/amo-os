// Playwright. Fresh disposable fixture at 127.0.0.1:8767 only.
async page => {
 const base='http://127.0.0.1:8767', errors=[];
 page.on('pageerror',error=>errors.push(error.message));
 await page.goto(base+'/office.html');
 const ownerHeader={'X-Office-Owner':'disposable-browser-owner'};
 const post=(path,body,headers=ownerHeader,allowFailure=false)=>page.evaluate(async ({path,body,headers,allowFailure})=>{
  const response=await fetch(path,{method:'POST',headers:{...headers,'Content-Type':'application/json'},
   body:JSON.stringify(body)});
  const data=await response.json();
  if(!response.ok&&!allowFailure)throw Error(data.error);
  return {status:response.status,data};
 },{path,body,headers,allowFailure});
 const issue=async seat_id=>(await post('/api/office',{action:'agent-issue',seat_id})).data.token;
 const design=await issue('design/worker-1');
 const writer=await issue('documentation/worker-2');
 const observer=await issue('documentation/observer');
 const qa=await issue('qa/worker-3');
 const run=(await post('/api/office',{action:'tower-start',section:'Design',seat:1,
  brief:'Disposable stop lesson: draft a single local note only.'})).data;
 const designHeader={Authorization:'Bearer '+design};
 const pending=await page.evaluate(async headers=>{
  const response=await fetch('/api/agents/v1/inbox',{headers});
  return (await response.json()).assignments[0];
 },designHeader);
 if(pending.id!==run.id)throw Error('Assigned worker could not see the rehearsal before Stop');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 const card=page.locator('#run-'+run.id);
 await card.getByRole('heading',{name:'Section review · Worker'}).waitFor();
 await card.getByLabel('Evidence, decision or requested correction').fill('Owner ended the disposable stop rehearsal.');
 await card.getByRole('button',{name:'Stop run'}).click();
 await card.getByRole('heading',{name:'Section review · Stopped'}).waitFor();
 const stopped=await page.evaluate(async headers=>{
  const response=await fetch('/api/office',{headers});
  return (await response.json()).runs;
 },ownerHeader);
 const receipt=stopped.find(entry=>entry.id===run.id);
 if(!receipt?.trail?.some(line=>line.includes('Owner ended the disposable stop rehearsal.')))
  throw Error('Stopped receipt omitted the Owner reason');
 const remaining=await page.evaluate(async headers=>{
  const response=await fetch('/api/agents/v1/inbox',{headers});
  return (await response.json()).assignments;
 },designHeader);
 if(remaining.some(task=>task.id===run.id))throw Error('Stopped run remains in the assigned seat inbox');
 const stale=await post('/api/agents/v1/decision',{id:run.id,revision:pending.revision,
  decision:'advance',note:'This old worker decision must be refused.'},designHeader,true);
 if(stale.status<400)throw Error('Stale worker decision advanced a stopped run');
 const before="Use **Stop run** and record why. Refresh the assigned seat's inbox.";
 const after='In the disposable Office, unlock the Owner console and inspect the exact run. Record a stop reason, activate Stop run, and confirm the same run shows Stopped with that reason. Refresh its assigned seat inbox: the run must be absent. Attempt an old decision with its captured revision; it must be rejected. Never rehearse against the live ledger.';
 const studio=page.locator('#work-commission');
 await studio.getByLabel('Work template').selectOption('docs-revision');
 await studio.getByLabel('Document title').fill('Owner stop rehearsal');
 await studio.getByLabel('Original step supplied by the owner').fill(before);
 await studio.getByLabel('Department worker').fill('2');
 await studio.getByLabel('Department brief').fill('Revise the stop lesson using only the observed disposable-browser procedure.');
 await studio.getByRole('button',{name:'Commission department work'}).click();
 await page.getByRole('heading',{name:'Documentation revision · Worker'}).waitFor();
 const desk=await page.context().newPage();
 desk.on('pageerror',error=>errors.push(error.message));
 async function login(token){
  await desk.goto(base+'/seat-desk.html');
  await desk.getByLabel('Seat key').fill(token);
  await desk.getByRole('button',{name:'Open seat'}).click();
  await desk.getByRole('heading',{name:'Documentation revision',exact:true}).waitFor();
 }
 await login(writer);
 await desk.getByLabel('Before').fill(before);
 await desk.getByLabel('After').fill(after);
 await desk.getByLabel('Verification steps, one per line').fill(
  'Confirm the exact run shows Stopped and the Owner reason.\nConfirm the assigned inbox is empty and an old revision is rejected.');
 await desk.getByLabel('Known caveat').fill('Executed on disposable port 8767 only; this checks ledger fencing, not immediate model-compute termination.');
 await desk.getByLabel('Decision note').fill('Revision follows the observed disposable stop, inbox and stale-decision results.');
 await desk.getByRole('button',{name:'Send to Observer'}).click();
 await desk.getByText('Sent to Observer.').waitFor();
 await login(observer);
 await desk.getByLabel('Decision note').fill('The exact before text and revised procedure are ready for independent QA.');
 await desk.getByRole('button',{name:'Send to independent QA'}).click();
 await desk.getByText('Sent to Independent QA.').waitFor();
 await login(qa);
 await desk.getByText('the run must be absent.',{exact:false}).first().waitFor();
 await desk.getByLabel('Decision note').fill('I observed the disposable Stop result, absent inbox assignment and rejected stale revision; the caveat limits the claim.');
 await desk.getByRole('button',{name:'Pass review'}).click();
 await desk.getByText('Sent to Section CEO.').waitFor();
 await page.getByRole('button',{name:'Refresh work ledger'}).click();
 await page.getByRole('heading',{name:'Documentation revision · Section CEO'}).waitFor();
 await desk.close();
 if(errors.length)throw Error(errors.join('; '));
 return 'Actual disposable Stop and stale-decision rejection → tested before/after guide → Observer → QA → Documentation CEO';
}
