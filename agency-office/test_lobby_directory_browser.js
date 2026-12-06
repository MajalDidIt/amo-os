// Playwright. Run against a disposable office on 127.0.0.1:8767.
async page=>{
 const base='http://127.0.0.1:8767', errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'/');
 const floor=page.getByLabel('Choose floor');
 await floor.selectOption({label:'03 · Research'});
 await page.locator('#elevator-specialty').getByText('Source Library',{exact:true}).waitFor();
 const seat=page.getByLabel('Choose seat');
 await seat.selectOption({label:'Worker 2'});
 await page.getByRole('button',{name:'Configure selected seat'}).click();
 await page.locator('#owner-key').evaluate(e=>{
  if(document.activeElement!==e)throw new Error('Locked setup did not send focus to the Owner field');
 });
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#owner-key').press('Enter');
 await page.locator('#owner-status').getByText('No outstanding decisions or mentions.',{exact:true}).waitFor();
 await page.getByRole('button',{name:'Configure selected seat'}).click();
 const dialog=page.getByRole('dialog',{name:/research\/worker-2/});
 await dialog.getByLabel('Worker display name').fill('Directory Review');
 await dialog.getByLabel('Worker instructions').fill('Start from verified facts.');
 await dialog.getByLabel('Search skills').fill('graphify');
 await dialog.locator('[data-picker=skills] input[type=checkbox]').first().check();
 await dialog.getByLabel(/Playbook for/).fill('State whether evidence is inferred or directly observed.');
 await dialog.getByRole('button',{name:'Save seat setup'}).click();
 await dialog.getByText('Saved · revision 1.',{exact:true}).waitFor();
 await dialog.getByRole('button',{name:'Close',exact:true}).click();
 await page.getByRole('button',{name:'Configure selected seat'}).click();
 await dialog.getByText('Seat setup revision 1.',{exact:true}).waitFor();
 if(await dialog.getByLabel(/Playbook for/).inputValue()!=='State whether evidence is inferred or directly observed.')throw Error('Playbook did not persist');
 await dialog.getByRole('button',{name:'Close',exact:true}).click();
 const popupPromise=page.waitForEvent('popup');
 await page.getByRole('button',{name:'Visit selected floor'}).click();
 const popup=await popupPromise;
 await popup.locator('#dept').getByText('Research',{exact:true}).waitFor();
 await popup.locator('#seats button[aria-pressed=true]').getByText('Worker 2',{exact:true}).waitFor();
 if(new URL(popup.url()).searchParams.has('key'))throw Error('Owner key transferred to Tower');
 await popup.close();
 for(const width of [1440,768,390,375]){
  await page.setViewportSize({width,height:900});
  if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Lobby overflows at '+width);
 }
 if(errors.length)throw Error(errors.join('; '));
 return 'Lobby elevator, guarded Owner setup, persisted playbook, separate floor with exact selected worker and responsive widths passed';
}
