// Playwright. Focus must follow the visible seat workspace after unlock and lock.
async page=>{
 await page.goto('http://127.0.0.1:8767/seat-desk.html');
 const token=await page.evaluate(async()=>{
  const response=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},
   body:JSON.stringify({action:'agent-issue',seat_id:'research/worker-1'})});return (await response.json()).token;
 });
 await page.getByLabel('Seat key').fill(token);
 await page.getByLabel('Seat key').press('Enter');
 await page.locator('#desk-inbox').waitFor({state:'visible'});
 if(!(await page.locator('#desk-identity').evaluate(element=>element===document.activeElement)))throw Error('Unlock did not move focus into the visible assignment workspace');
 await page.locator('#desk-lock').focus();await page.keyboard.press('Enter');
 await page.locator('#seat-login').waitFor({state:'visible'});
 if(!(await page.locator('#desk-key').evaluate(element=>element===document.activeElement)))throw Error('Lock left focus in hidden workspace');
 await page.getByLabel('Seat key').fill('invalid-seat-key');await page.getByLabel('Seat key').press('Enter');
 await page.locator('#desk-status.office-state[data-kind="unauthorized"]').waitFor();
 if(!(await page.locator('#desk-key').evaluate(element=>element===document.activeElement)))throw Error('Rejected key did not return focus to visible login');
 return 'Seat unlock, lock and denied-key flow keep keyboard focus on visible controls.';
}
