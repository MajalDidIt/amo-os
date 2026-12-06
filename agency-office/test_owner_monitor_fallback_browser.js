// Playwright. Owner connection monitoring must work without AbortSignal.timeout.
async page=>{
 await page.unroute('**/api/office/heartbeat');
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#owner-key').press('Enter');
 await page.locator('#owner-status').getByText(/need attention|No outstanding/i).waitFor();
 await page.evaluate(()=>Object.defineProperty(AbortSignal,'timeout',{value:undefined,configurable:true}));
 let polls=0;
 const count=async route=>{polls++;await route.continue()};
 await page.route('**/api/office/heartbeat',count);
 try{
  await page.waitForTimeout(16000);
  if(polls<1)throw Error('Owner monitor stopped when AbortSignal.timeout was unavailable');
  if((await page.locator('#owner-status').textContent()).toLowerCase().includes('disconnected'))throw Error('Unsupported timeout API falsely disconnected Owner desk');
 }finally{await page.unroute('**/api/office/heartbeat',count)}
 return 'Owner heartbeat remains connected without AbortSignal.timeout.';
}
