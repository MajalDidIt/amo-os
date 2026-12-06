// Disposable fixture only: scoped worker state must not survive failed reads.
async page=>{
 await page.goto('http://127.0.0.1:8767/seat-desk.html');
 const token=await page.evaluate(async()=>{
  const headers={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  await fetch('/api/office',{method:'POST',headers,body:JSON.stringify({action:'tower-start',section:'Research',seat:2,brief:'Check the supplied source.'})});
  const r=await fetch('/api/office',{method:'POST',headers,body:JSON.stringify({action:'agent-issue',seat_id:'research/worker-2'})});return (await r.json()).token;
 });
 const login=async()=>{await page.getByLabel('Seat key').fill(token);await page.getByRole('button',{name:'Open seat'}).click();await page.getByRole('heading',{name:'Section review',exact:true}).waitFor()};
 await login();
 const fail=route=>route.abort('connectionfailed');
 await page.route('**/api/agents/v1/inbox',fail);
 try{
  await page.locator('#desk-refresh').click();
  await page.locator('#desk-status').getByText(/unavailable.*Open the seat/i).waitFor({timeout:2000});
  if(!await page.locator('#desk-inbox').isHidden()||await page.locator('#desk-assignments').textContent())throw Error('Failed refresh retained stale assignments');
 }finally{await page.unroute('**/api/agents/v1/inbox',fail)}
 await login();let writes=0;
 const lose=async route=>{writes++;await route.fetch();await route.abort('connectionfailed')};
 await page.route('**/api/agents/v1/decision',lose);
 try{
  await page.getByLabel('Decision note').fill('Source checked; ready for Observer.');
  await page.getByRole('button',{name:'Advance',exact:true}).click();
  await page.locator('#desk-status').getByText(/outcome.*unknown.*Open the seat/i).waitFor({timeout:2000});
  if(!await page.locator('#desk-inbox').isHidden()||writes!==1)throw Error('Unknown outcome retained controls or replayed write');
 }finally{await page.unroute('**/api/agents/v1/decision',lose)}
 await page.getByLabel('Seat key').fill(token);await page.getByRole('button',{name:'Open seat'}).click();
 await page.getByText('No work assigned to this seat.',{exact:true}).waitFor();
 const recover=page.getByRole('button',{name:'Recover original receipt'});
 await recover.waitFor();
 let explicit=0;
 const observe=async route=>{explicit++;await route.continue()};
 await page.route('**/api/agents/v1/decision',observe);
 try{
  await recover.click();
  await page.locator('#desk-status').getByText(/Recovered original receipt/i).waitFor();
 }finally{await page.unroute('**/api/agents/v1/decision',observe)}
 if(explicit!==1||await recover.isVisible())throw Error('Seat recovery was not one explicit same-ID request');
 await page.getByRole('button',{name:'Lock seat',exact:true}).click();
 return 'Seat failed read clears private assignments; committed handoff with lost response is unknown until explicit same-ID receipt recovery.';
}
