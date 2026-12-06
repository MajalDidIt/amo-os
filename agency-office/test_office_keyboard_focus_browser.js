// Playwright. Focus must follow the visible Owner Office after unlock and disconnect.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').focus();await page.keyboard.press('Enter');
 await page.locator('#office-panel').waitFor({state:'visible'});
 if(!(await page.locator('#office-refresh').evaluate(element=>element===document.activeElement)))throw Error('Office unlock left keyboard outside the work panel');
 const drop=route=>route.abort('connectionfailed');
 await page.route('**/api/office/executions',drop);
 try{
  await page.locator('#office-status.office-state[data-kind="offline"]').waitFor({timeout:6000});
  if(!(await page.locator('#office-key').evaluate(element=>element===document.activeElement)))throw Error('Office disconnect left focus on hidden work controls');
 }finally{await page.unroute('**/api/office/executions',drop)}
 return 'Office unlock and disconnect keep keyboard focus on visible controls.';
}
