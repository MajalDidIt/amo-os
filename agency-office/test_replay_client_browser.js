// Playwright. Fresh disposable 127.0.0.1:8767 fixture only.
async page=>{
 const base='http://127.0.0.1:8767',seen=[];
 await page.route('**/api/office',async route=>{
  if(route.request().method()==='POST'){
   const body=route.request().postDataJSON();
   if(body.action==='profile-start')seen.push({kind:'owner',body});
  }
  await route.continue();
 });
 await page.context().route('**/api/agents/v1/decision',async route=>{
  if(route.request().method()==='POST')seen.push({kind:'seat',body:route.request().postDataJSON()});
  await route.continue();
 });
 await page.goto(base+'/office.html');
 const owner={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
 const issued=await page.evaluate(async headers=>{
  const r=await fetch('/api/office',{method:'POST',headers,
   body:JSON.stringify({action:'agent-issue',seat_id:'design/worker-1'})});return r.json();
 },owner);
 await page.getByLabel('Private launch key').fill('disposable-browser-owner');
 await page.getByRole('button',{name:'Open office',exact:true}).click();
 const form=page.locator('#profile-commission');
 await form.getByLabel('Invite department CEOs').uncheck();
 await form.getByLabel('Profile name').fill('Mina');
 await form.getByLabel('Approved role').fill('Designer');
 await form.getByLabel('Brief',{exact:true}).fill('Draft a profile from approved facts.');
 await form.getByRole('button',{name:'Commission profile'}).click();
 await page.getByRole('heading',{name:'Coworker profile · Worker'}).waitFor();
 const seat=await page.context().newPage();
 try{
  await seat.goto(base+'/seat-desk.html');
  await seat.getByLabel('Seat key').fill(issued.token);
  await seat.getByRole('button',{name:'Open seat'}).click();
  await seat.getByRole('heading',{name:'Coworker profile'}).waitFor();
  await seat.getByLabel('Name in profile').fill('Mina');
  await seat.getByLabel('Role in profile').fill('Designer');
  await seat.getByLabel('Profile summary').fill('Drafts interfaces.');
  await seat.getByLabel('Next step').fill('Ask QA to review.');
  await seat.getByLabel('Decision note').fill('Checked the source.');
  await seat.getByRole('button',{name:'Send to Observer'}).click();
  await seat.getByText('Sent to Observer.').waitFor();
 }finally{await seat.close()}
 const pattern=/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/;
 if(seen.length!==2||seen.some(x=>!pattern.test(x.body.request_id||'')))
  throw Error('Owner and worker decisions did not carry distinct UUIDv4 request IDs');
 if(seen[0].body.request_id===seen[1].body.request_id)throw Error('Two decisions shared a request ID');
 const repeated=await page.evaluate(async ({ownerBody,seatBody,owner,token})=>{
  const send=async(path,body,headers)=>{
   const r=await fetch(path,{method:'POST',headers,body:JSON.stringify(body)});
   return {status:r.status,receipt:await r.json()};
  };
  return [await send('/api/office',ownerBody,owner),
          await send('/api/agents/v1/decision',seatBody,
           {Authorization:'Bearer '+token,'Content-Type':'application/json'})];
 },{ownerBody:seen[0].body,seatBody:seen[1].body,owner,token:issued.token});
 if(repeated.some(x=>x.status!==200||x.receipt.request_id!==seen[repeated.indexOf(x)].body.request_id))
  throw Error('The original UI request did not return a stable replay receipt');
 const ledger=await page.evaluate(async h=>(await (await fetch('/api/office',{headers:h})).json()).runs,owner);
 if(ledger.length!==1||ledger[0].profile_versions.length!==1||ledger[0].status!=='Observer')
  throw Error('The replay created another order, version or stage transition');
 return 'Owner and worker UI writes carry distinct request IDs; repeated HTTP requests return receipts without reapplying.';
}
