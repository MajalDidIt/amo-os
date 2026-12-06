// Playwright. Disconnect removes already-playing briefing audio and its replay control.
async page=>{
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#briefing-list .priority').first().waitFor();
 const speech=route=>route.fulfill({status:200,contentType:'application/json',body:JSON.stringify({audio_url:'/disposable-briefing.wav'})});
 await page.route('**/api/speak',speech);
 const fail=route=>route.abort('connectionfailed');
 try{
  await page.locator('#speak-briefing').click();
  await page.locator('#reply[src="/disposable-briefing.wav"]').waitFor();
  await page.route('**/api/briefing',fail);
  await page.locator('#refresh-briefing').click();
  await page.locator('#briefing-source[data-state="disconnected"]').waitFor();
  if(await page.locator('#reply').getAttribute('src'))throw Error('Stale briefing audio remained replayable');
  if(!(await page.locator('#reply').isHidden()))throw Error('Old audio player remained visible');
  if(await page.locator('#speak-briefing').isEnabled())throw Error('Old speech could be requested during failure');
  await page.locator('#reply').evaluate(audio=>{audio.dataset.owner='conversation';audio.src='/disposable-conversation.wav'});
  await page.locator('#refresh-briefing').click();
  await page.locator('#briefing-source[data-state="disconnected"]').waitFor();
  if(!(await page.locator('#reply').getAttribute('src'))?.includes('disposable-conversation'))throw Error('Unrelated conversation audio was cleared');
 }finally{await page.unroute('**/api/speak',speech);await page.unroute('**/api/briefing',fail)}
 return 'Existing briefing playback and replay controls are removed on disconnect.';
}
