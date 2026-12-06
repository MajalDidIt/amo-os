// Playwright. A failed read must remove stale Owner health and briefing claims.
async page=>{
 await page.unroute('**/api/health');
 await page.unroute('**/api/briefing');
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#health-cards .health-card').first().waitFor();
 await page.locator('#briefing-list .priority').first().waitFor();
 const drop=route=>route.abort('connectionfailed');
 await page.route('**/api/health',drop);
 await page.route('**/api/briefing',drop);
 try{
  await page.locator('#refresh-health').click();
  await page.locator('#health-summary').getByText(/Failed|disconnected|fetch/i).waitFor();
  if(await page.locator('#health-cards .health-card').count())throw Error('Stale healthy cards survived a failed health read');
  if(await page.locator('#readiness-checks .readiness-check').count())throw Error('Stale readiness checks survived a failed health read');
  if(!(await page.locator('#health-summary').textContent()).toLowerCase().includes('disconnected'))throw Error('Failed health read lacks a clear disconnect state');
  if(!(await page.locator('#health-summary').evaluate(element=>getComputedStyle(element).borderInlineStartWidth!=='0px')))throw Error('Disconnect state lacks a visible alert marker');
  await page.locator('#refresh-briefing').click();
  await page.locator('#briefing-source').getByText(/unavailable/i).waitFor();
  if(await page.locator('#briefing-list .priority').count())throw Error('Stale recommendations survived a failed briefing read');
  if(await page.locator('#speak-briefing').isEnabled())throw Error('Stale briefing can still be spoken');
 }finally{
  await page.unroute('**/api/health',drop);
  await page.unroute('**/api/briefing',drop);
 }
 await page.locator('#refresh-health').click();
 await page.locator('#health-cards .health-card').first().waitFor();
 await page.locator('#refresh-briefing').click();
 await page.locator('#briefing-list .priority').first().waitFor();
 await page.route('**/api/health',drop);
 try{
  await page.locator('#health-summary').getByText(/disconnected/i).waitFor({timeout:19000});
  if(await page.locator('#health-cards .health-card').count())throw Error('Automatic health check retained stale cards');
 }finally{await page.unroute('**/api/health',drop)}
 return 'Owner health and briefing clear stale results on disconnect and recover only after a fresh read.';
}
