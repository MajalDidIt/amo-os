// Real disposable mutation, then drop its response. Never use live credentials.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 const uid=await page.evaluate(async()=>{
  const r=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},body:JSON.stringify({action:'tower-start',section:'Research',seat:2,brief:'Lost-response rehearsal.'})});return (await r.json()).id;
 });
 await page.locator('#office-key').fill('disposable-browser-owner');await page.locator('#office-open').click();
 const card=page.locator('#run-'+uid);await card.getByRole('button',{name:'Stop run',exact:true}).waitFor();
 let writes=0;
 const lose=async route=>{
  if(route.request().method()==='POST'){
   writes++;await route.fetch();await route.abort('connectionfailed');
  }else await route.continue();
 };
 await page.route('**/api/office',lose);
 try{
  await card.getByRole('button',{name:'Stop run',exact:true}).click();
  await page.locator('#office-status').getByText(/outcome.*unknown.*Reopen/i).waitFor({timeout:3000});
  if(!await page.locator('#office-panel').isHidden())throw Error('Ambiguous write left stale decision controls');
  if(writes!==1)throw Error('Decision was automatically replayed');
 }finally{await page.unroute('**/api/office',lose)}
 await page.locator('#office-open').click();
 await page.locator('#run-'+uid).getByRole('heading',{name:'Section review · Stopped',exact:true}).waitFor();
 if(writes!==1)throw Error('Reopen replayed a mutation');
 const recover=page.getByRole('button',{name:'Recover original receipt'});
 await recover.waitFor();
 let explicit=0;
 const observe=async route=>{
  if(route.request().method()==='POST'&&route.request().postDataJSON().action==='stop')explicit++;
  await route.continue();
 };
 await page.route('**/api/office',observe);
 try{
  await recover.click();
  await page.locator('#office-status').getByText(/Recovered original receipt/i).waitFor();
 }finally{await page.unroute('**/api/office',observe)}
 if(explicit!==1||await recover.isVisible())throw Error('Recovery did not make exactly one explicit same-ID request');
 const runs=await page.evaluate(async()=>{
  const r=await fetch('/api/office',{headers:{'X-Office-Owner':'disposable-browser-owner'}});return (await r.json()).runs;
 });
 if(runs[0].trail.filter(x=>x.startsWith('Amo stopped the run:')).length!==1)
  throw Error('Explicit recovery added a second Stop event');
 await page.locator('#office-key').fill('');
 return 'Committed Stop with lost response is unknown; explicit read and same-ID recovery return the receipt without another Stop.';
}
