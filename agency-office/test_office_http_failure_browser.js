// Disposable ledger only. Failed reads clear stale work; validation stays editable.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');
 for(const code of [401,403,500]){
  await page.locator('#office-open').click();
  await page.locator('#execution-feed').getByText('No active execution claims',{exact:true}).waitFor();
  const reject=route=>route.fulfill({status:code,contentType:'application/json',body:JSON.stringify({error:'Simulated unavailable ledger'})});
  await page.route('**/api/office',reject);
  try{
   await page.locator('#office-refresh').click();
   await page.locator('#office-status.office-state[data-kind="'+(code===500?'offline':'unauthorized')+'"]').waitFor({timeout:2000});
   if(!await page.locator('#office-panel').isHidden())throw Error('HTTP '+code+' left stale decision controls');
  }finally{await page.unroute('**/api/office',reject)}
 }
 await page.locator('#office-open').click();
 await page.locator('#execution-feed').getByText('No active execution claims',{exact:true}).waitFor();
 await page.locator('#office-brief').fill('');await page.locator('#office-assign').click();
 await page.locator('#office-status').getByText(/Choose a job and enter a short brief/).waitFor();
 if(await page.locator('#office-panel').isHidden())throw Error('Correctable validation incorrectly locked the Office');
 await page.locator('#office-key').fill('');
 return 'HTTP 401/403/500 ledger reads clear stale controls; reopen recovers; rejected brief remains editable.';
}
