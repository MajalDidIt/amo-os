// Playwright. Screen-reader article navigation must identify each run in both desks.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 const brief='Review labeled source packet '+crypto.randomUUID();
 const created=await page.evaluate(async brief=>{
  const headers={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  const response=await fetch('/api/office',{method:'POST',headers,body:JSON.stringify({action:'tower-start',section:'Research',seat:3,brief})});
  const run=await response.json();
  const issued=await fetch('/api/office',{method:'POST',headers,body:JSON.stringify({action:'agent-issue',seat_id:'research/worker-3'})});
  return {id:run.id,token:(await issued.json()).token};
 },brief);
 await page.locator('#office-key').fill('disposable-browser-owner');await page.locator('#office-open').click();
 await page.locator('#run-'+created.id).waitFor();
 const ownerName=await page.locator('#run-'+created.id).getAttribute('aria-label')||await page.locator('#run-'+created.id).getAttribute('aria-labelledby');
 if(!ownerName)throw Error('Owner run article has no accessible name');
 await page.goto('http://127.0.0.1:8767/seat-desk.html');
 await page.getByLabel('Seat key').fill(created.token);await page.getByLabel('Seat key').press('Enter');
 const worker=page.getByRole('article',{name:/Section review/}).filter({hasText:brief});await worker.waitFor();
 if(!(await worker.textContent()).includes(brief))throw Error('Named seat article did not identify the right run');
 return 'Owner and Seat run articles have names suitable for screen-reader article navigation.';
}
