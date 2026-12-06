// Playwright. A late briefing cannot restore advice after a newer read failed.
async page=>{
 await page.unroute('**/api/briefing');
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#briefing-list .priority').first().waitFor();
 let releaseFirst,finishFirst,markFirst,count=0;
 const firstReceived=new Promise(resolve=>markFirst=resolve);
 const firstFinished=new Promise(resolve=>finishFirst=resolve);
 const stagger=async route=>{
  count++;
  if(count===1){
   markFirst();await new Promise(resolve=>releaseFirst=resolve);
   await route.continue();finishFirst();
  }else await route.abort('connectionfailed');
 };
 await page.route('**/api/briefing',stagger);
 try{
  await page.evaluate(()=>{window.__heldBriefing=loadBriefing()});await firstReceived;
  await page.locator('#refresh-briefing').click();
  await page.locator('#briefing-source').getByText(/unavailable/i).waitFor();
  releaseFirst();await firstFinished;
  await page.evaluate(()=>window.__heldBriefing);
  if(await page.locator('#briefing-list .priority').count())throw Error('Older briefing restored stale priorities');
  if(await page.locator('#speak-briefing').isEnabled())throw Error('Older briefing restored Speak');
 }finally{await page.unroute('**/api/briefing',stagger);if(releaseFirst)releaseFirst()}
 return 'A late briefing cannot replace a newer unavailable state.';
}
