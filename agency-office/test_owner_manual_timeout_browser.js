// Playwright. A stuck explicit Owner read must time out and clear private controls.
async page=>{
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#owner-key').press('Enter');
 await page.locator('#owner-status[data-state="current"]').waitFor();
 let release,mark;
 const arrived=new Promise(resolve=>mark=resolve);
 const held=async route=>{mark();await new Promise(resolve=>release=resolve);try{await route.continue()}catch{}};
 await page.route('**/api/office',held);
 try{
  await page.locator('#inbox').click();await arrived;
  await page.locator('#owner-status[data-state="disconnected"]').waitFor({timeout:8000});
  if(await page.locator('#owner-roadmap').isVisible())throw Error('Private roadmap remained visible');
  if(!(await page.locator('#inbox').isEnabled()))throw Error('Owner refresh stuck disabled');
 }finally{if(release)release();await page.unroute('**/api/office',held)}
 await page.locator('#inbox').click();await page.locator('#owner-status[data-state="current"]').waitFor();
 return 'Held explicit Owner read times out, locks the desk, and can be retried.';
}
