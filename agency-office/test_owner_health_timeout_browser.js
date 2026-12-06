// Playwright. A held health response must time out, clear old cards and remain retryable.
async page=>{
 await page.unroute('**/api/health');
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#health-cards .health-card').first().waitFor();
 let release,mark;
 const arrived=new Promise(resolve=>mark=resolve);
 const hold=async route=>{mark();await new Promise(resolve=>release=resolve);try{await route.continue()}catch{}};
 await page.route('**/api/health',hold);
 try{
  await page.locator('#refresh-health').click();await arrived;
  await page.locator('#health-summary').getByText(/disconnected/i).waitFor({timeout:8000});
  if(await page.locator('#health-cards .health-card').count())throw Error('Timed-out health read retained stale cards');
 }finally{if(release)release();await page.unroute('**/api/health',hold)}
 await page.locator('#refresh-health').click();
 await page.locator('#health-cards .health-card').first().waitFor();
 return 'Held health read times out, clears old claims, and remains manually retryable.';
}
