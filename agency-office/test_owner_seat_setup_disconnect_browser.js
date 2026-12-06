// Playwright. Owner disconnect must close any open Seat Setup dialog.
async page=>{
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#owner-key').press('Enter');
 await page.locator('#owner-status[data-state="current"]').waitFor();
 await page.locator('#worker-setup').evaluate(dialog=>dialog.showModal());
 if(!(await page.locator('#worker-setup').isVisible()))throw Error('Seat Setup did not open');
 const drop=route=>route.abort('connectionfailed');
 await page.route('**/api/office/heartbeat',drop);
 try{
  await page.locator('#owner-status[data-state="disconnected"]').waitFor({timeout:19000});
  if(await page.locator('#worker-setup').isVisible())throw Error('Seat Setup remained open after Owner lock');
 }finally{await page.unroute('**/api/office/heartbeat',drop)}
 return 'Owner heartbeat loss closes an open Seat Setup dialog.';
}
