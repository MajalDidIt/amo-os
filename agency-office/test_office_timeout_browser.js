// Disposable Office. A pending ledger read must eventually clear stale work.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');await page.locator('#office-open').click();
 await page.locator('#execution-feed').getByText('No active execution claims',{exact:true}).waitFor();
 let release;const held=new Promise(r=>release=r);
 const stall=async route=>{await held;try{await route.abort()}catch{}};
 await page.route('**/api/office',stall);
 try{
  await page.locator('#office-refresh').click();
  await page.locator('#office-status').getByText(/current work.*Reopen/i).waitFor({timeout:20000});
  if(!await page.locator('#office-panel').isHidden())throw Error('Timeout left stale decision controls');
 }finally{release();await page.unroute('**/api/office',stall)}
 await page.locator('#office-open').click();
 await page.locator('#execution-feed').getByText('No active execution claims',{exact:true}).waitFor();
 await page.locator('#office-key').fill('');
 return 'Stalled ledger read times out, clears private controls, and recovers only after explicit reopen.';
}
