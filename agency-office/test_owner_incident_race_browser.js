// Playwright. An older incident response must not restore entries after a newer disconnect.
async page=>{
 await page.unroute('**/api/incidents');
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#incident-feed-status').getByText(/loaded/i).waitFor();
 let releaseFirst,finishFirst,markFirst,count=0;
 const firstReceived=new Promise(resolve=>markFirst=resolve);
 const firstFinished=new Promise(resolve=>finishFirst=resolve);
 const stagger=async route=>{
  count++;
  if(count===1){
   markFirst();await new Promise(resolve=>releaseFirst=resolve);
   await route.fulfill({status:200,contentType:'application/json',body:JSON.stringify({incidents:[{
    id:'INC-LATE',impact:'high',status:'open',summary:'Late stale incident',next_actions:['Do not trust this.']
   }]})});finishFirst();
  }else await route.abort('connectionfailed');
 };
 await page.route('**/api/incidents',stagger);
 try{
  await page.evaluate(()=>{window.__heldIncidents=loadIncidents()});await firstReceived;
  await page.evaluate(()=>loadIncidents());
  await page.locator('#incident-feed-status').getByText(/disconnected/i).waitFor();
  releaseFirst();await firstFinished;
  await page.evaluate(()=>window.__heldIncidents);
  if(await page.locator('#incident-list .incident').count())throw Error('Older incident read restored stale entries');
  if(!(await page.locator('#incident-feed-status').textContent()).includes('DISCONNECTED'))throw Error('Older incident read replaced disconnect state');
 }finally{await page.unroute('**/api/incidents',stagger);if(releaseFirst)releaseFirst()}
 return 'Late incident data cannot replace a newer disconnect.';
}
