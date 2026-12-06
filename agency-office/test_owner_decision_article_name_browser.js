// Playwright. Owner decision articles must identify the request when read out of context.
async page=>{
 await page.goto('http://127.0.0.1:8767/');
 const brief='Approve nothing yet '+crypto.randomUUID();
 await page.evaluate(async brief=>{
  const response=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},
   body:JSON.stringify({action:'assign',job:'Spending',brief})});if(!response.ok)throw Error('Disposable Owner order failed');
 },brief);
 await page.locator('#owner-key').fill('disposable-browser-owner');await page.locator('#owner-key').press('Enter');
 const card=page.locator('#requests article.owner-work-card').filter({hasText:brief});await card.waitFor();
 const name=await card.getAttribute('aria-label');
 if(!name?.includes('Spending')||!name.includes(brief))throw Error('Owner decision article lacks a distinct accessible name');
 return 'Owner decision articles identify their job and brief in screen-reader article navigation.';
}
