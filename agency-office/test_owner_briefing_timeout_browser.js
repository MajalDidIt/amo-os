// Playwright. A held briefing cannot leave stale advice indefinitely.
async page=>{
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#briefing-list .priority').first().waitFor();
 let release,mark;
 const arrived=new Promise(resolve=>mark=resolve);
 const held=async route=>{mark();await new Promise(resolve=>release=resolve);try{await route.continue()}catch{}};
 await page.route('**/api/briefing',held);
 try{
  await page.locator('#refresh-briefing').click();await arrived;
  await page.locator('#briefing-source[data-state="disconnected"]').waitFor({timeout:8000});
  if(await page.locator('#briefing-list .priority').count())throw Error('Old advice survived timeout');
  if(await page.locator('#speak-briefing').isEnabled())throw Error('Speech stayed enabled');
 }finally{if(release)release();await page.unroute('**/api/briefing',held)}
 await page.locator('#refresh-briefing').click();await page.locator('#briefing-list .priority').first().waitFor();
 return 'Held briefing clears old advice after five seconds and recovers.';
}
