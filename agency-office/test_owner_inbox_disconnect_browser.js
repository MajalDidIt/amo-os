// Playwright. An open Owner inbox cannot keep stale decision cards after a lost connection.
async page=>{
 await page.unroute('**/api/office/heartbeat');
 await page.goto('http://127.0.0.1:8767/');
 const brief='Disposable Owner-only approval rehearsal '+crypto.randomUUID();
 const order=await page.evaluate(async brief=>{
  const response=await fetch('/api/office',{method:'POST',headers:{
   'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json',
   'Origin':'http://127.0.0.1:8767'},body:JSON.stringify({
    action:'assign',job:'Spending',brief
   })});return response.status;
 },brief);
 if(order!==200)throw Error('Could not create disposable Owner decision');
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#owner-key').press('Enter');
 await page.locator('#requests').getByText(brief).waitFor();
 const drop=route=>route.abort('connectionfailed');
 await page.route('**/api/office/heartbeat',drop);
 try{
  await page.locator('#owner-status').getByText(/disconnected/i).waitFor({timeout:19000});
  if(!(await page.locator('#owner-status').evaluate(element=>getComputedStyle(element).borderInlineStartWidth!=='0px')))throw Error('Owner disconnect lacks a visible alert marker');
  if(await page.locator('#requests .owner-work-card').count())throw Error('Disconnected Owner desk retained a stale decision');
  if(await page.locator('#owner-roadmap').isVisible())throw Error('Disconnected Owner desk retained roadmap controls');
 }finally{await page.unroute('**/api/office/heartbeat',drop)}
 await page.locator('#owner-key').press('Enter');
 await page.locator('#requests').getByText(brief).waitFor();
 return 'Owner inbox detects a lost connection, clears decisions, and restores them only after explicit refresh.';
}
