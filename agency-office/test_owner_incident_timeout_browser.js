// Playwright. A held incident feed must report uncertainty within a deadline.
async page=>{
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#incident-feed-status[data-state="current"]').waitFor();
 let release,mark;
 const arrived=new Promise(resolve=>mark=resolve);
 const held=async route=>{mark();await new Promise(resolve=>release=resolve);try{await route.continue()}catch{}};
 await page.route('**/api/incidents',held);
 try{
  await page.evaluate(()=>{loadIncidents()});await arrived;
  await page.locator('#incident-feed-status[data-state="disconnected"]').waitFor({timeout:8000});
  if(await page.locator('#incident-list .incident').count())throw Error('Old incidents survived timeout');
 }finally{if(release)release();await page.unroute('**/api/incidents',held)}
 await page.evaluate(()=>loadIncidents());await page.locator('#incident-feed-status[data-state="current"]').waitFor();
 return 'Held incident feed clears stale entries after five seconds and recovers.';
}
