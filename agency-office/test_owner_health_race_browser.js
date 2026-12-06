// Playwright. A late older health response must not erase a newer disconnect.
async page=>{
 await page.unroute('**/api/health');
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#health-cards .health-card').first().waitFor();
 let releaseFirst,finishFirst,markFirst,count=0;
 const firstReceived=new Promise(resolve=>markFirst=resolve);
 const firstFinished=new Promise(resolve=>finishFirst=resolve);
 const stagger=async route=>{
  count++;
  if(count===1){
   markFirst();
   await new Promise(resolve=>releaseFirst=resolve);
   await route.continue();finishFirst();
  }else await route.abort('connectionfailed');
 };
 await page.route('**/api/health',stagger);
 try{
  await page.evaluate(()=>{window.__heldHealth=loadHealth()});
  await firstReceived;
  if(!releaseFirst)throw Error('First health read was not held');
  await page.locator('#refresh-health').click();
  await page.locator('#health-summary').getByText(/disconnected/i).waitFor();
  releaseFirst();await firstFinished;
  await page.evaluate(()=>window.__heldHealth);
  if(!(await page.locator('#health-summary').textContent()).includes('DISCONNECTED'))throw Error('Late older success replaced newer disconnect');
  if(await page.locator('#health-cards .health-card').count())throw Error('Late older success restored stale cards');
 }finally{await page.unroute('**/api/health',stagger);if(releaseFirst)releaseFirst()}
 return 'A late earlier health response cannot replace a newer disconnect state.';
}
