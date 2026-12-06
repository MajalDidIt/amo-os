// Playwright. A stale briefing speech response must not play after a failed refresh.
async page=>{
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#briefing-list .priority').first().waitFor();
 let release,mark;
 const arrived=new Promise(resolve=>mark=resolve);
 const held=async route=>{mark();await new Promise(resolve=>release=resolve);await route.fulfill({status:200,contentType:'application/json',body:JSON.stringify({audio_url:'/stale-briefing.wav'})})};
 await page.route('**/api/speak',held);
 const fail=route=>route.abort('connectionfailed');
 try{
  await page.evaluate(()=>{window.__speechDone=document.querySelector('#speak-briefing').onclick()});await arrived;
  await page.route('**/api/briefing',fail);
  await page.locator('#refresh-briefing').click();
  await page.locator('#briefing-source').getByText(/unavailable/i).waitFor();
  release();
  await page.evaluate(()=>window.__speechDone);
  if((await page.locator('#reply').getAttribute('src'))?.includes('stale-briefing'))throw Error('Stale speech response played');
  if(await page.locator('#speak-briefing').isEnabled())throw Error('Speak remains enabled');
  await page.evaluate(()=>window.dispatchEvent(new Event('amo-correct-transcript')));
  if(await page.locator('#speak-briefing').isEnabled())throw Error('Stop re-enabled invalid briefing speech');
 }finally{if(release)release();await page.unroute('**/api/speak',held);await page.unroute('**/api/briefing',fail)}
 return 'Late briefing speech stays silent and conversation stop respects an invalidated briefing.';
}
