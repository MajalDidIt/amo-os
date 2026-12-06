// Playwright. A failed incident read must not leave a stale recovery record visible as current.
async page=>{
 await page.unroute('**/api/incidents');
 let disconnected=false;
 const service=route=>disconnected?route.abort('connectionfailed'):route.fulfill({
  status:200,contentType:'application/json',body:JSON.stringify({incidents:[{
   id:'INC-REHEARSAL',impact:'high',status:'open',summary:'Disposable network interruption',
   next_actions:['Check the local source before acting.']
  }]})
 });
 await page.route('**/api/incidents',service);
 try{
  await page.goto('http://127.0.0.1:8767/');
  await page.locator('#workbench').evaluate(element=>element.open=true);
  await page.locator('#incident-list').getByText('Disposable network interruption').waitFor();
  disconnected=true;
  await page.locator('#refresh-incidents').click();
  await page.locator('#incident-feed-status').getByText(/disconnected/i).waitFor();
  if(await page.locator('#incident-list .incident').count())throw Error('Stale incident survived a failed feed read');
  disconnected=false;
  await page.locator('#refresh-incidents').click();
  await page.locator('#incident-list').getByText('Disposable network interruption').waitFor();
  if((await page.locator('#incident-feed-status').textContent()).toLowerCase().includes('disconnected'))throw Error('Incident feed did not clear its stale warning');
 }finally{await page.unroute('**/api/incidents',service)}
 return 'Incident feed removes stale records on disconnect and restores them only from a new read.';
}
