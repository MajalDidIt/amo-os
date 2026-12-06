// Real disposable ledger transition; the spatial replay follows only that record and can pause.
async page => {
 await page.emulateMedia({reducedMotion:'no-preference'});
 await page.goto('http://127.0.0.1:8767/office.html');
 if(!await page.locator('.viewport > #handoff-replay').count())throw Error('Replay controls must stay visible with the spatial tower');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 await page.evaluate(async () => {
  const headers = {'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  const started = await (await fetch('/api/office', {method:'POST',headers,
   body:JSON.stringify({action:'tower-start',section:'Design',seat:1,brief:'Recorded route rehearsal.'})})).json();
  const moved = await fetch('/api/office', {method:'POST',headers,
   body:JSON.stringify({action:'tower-next',id:started.id,stage:'Worker',note:'Draft recorded.'})});
  if(!moved.ok)throw Error((await moved.json()).error);
 });
 await page.locator('#office-refresh').click();
 await page.locator('#whole').click();
 const replay = page.locator('#handoff-replay');
 await replay.getByText('Worker → Observer').waitFor();
 await replay.getByRole('button',{name:'Play recorded handoff'}).click();
 await page.waitForTimeout(240);
 const moving = Number(await replay.getAttribute('data-progress'));
 if(!(moving > 0 && moving < 1))throw Error('Recorded route did not advance through the tower');
 await replay.getByRole('button',{name:'Pause recorded handoff'}).click();
 const paused = await replay.getAttribute('data-progress');
 await page.waitForTimeout(320);
 if(await replay.getAttribute('data-progress') !== paused)throw Error('Paused route continued moving');
 await page.locator('#office-key').fill('');
 await replay.getByText('Unlock to replay recorded handoffs').waitFor();
 if(await replay.getAttribute('data-progress') !== '0')throw Error('Lock retained private replay progress');
 await page.emulateMedia({reducedMotion:'reduce'});
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 await replay.getByText('Worker → Observer').waitFor();
 await replay.getByRole('button',{name:'Play recorded handoff'}).click();
 await replay.getByText(/Reduced motion: route shown without animation/).waitFor();
 if(await replay.getAttribute('data-progress') !== '1')throw Error('Reduced-motion route did not show its destination');
 return 'A real record drives the tower marker; pause, lock clearing and reduced-motion still work.';
}
