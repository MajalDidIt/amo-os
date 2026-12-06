// Playwright. The same visible state treatment must span Owner, Office and Seat.
async page=>{
 const base='http://127.0.0.1:8767';
 await page.setViewportSize({width:390,height:844});
 await page.goto(base+'/');
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#owner-key').press('Enter');
 await page.locator('#requests .office-state[data-kind="empty"]').waitFor();
 await page.locator('#owner-key').fill('invalid-owner');
 await page.locator('#owner-key').press('Enter');
 await page.locator('#owner-status.office-state[data-kind="unauthorized"]').waitFor();
 const ownerVisual=await page.locator('#owner-status').evaluate(element=>({background:getComputedStyle(element).backgroundColor,border:getComputedStyle(element).borderInlineStartWidth}));
 await page.goto(base+'/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 await page.locator('#office-runs .office-state[data-kind="empty"]').waitFor();
 const lost=route=>route.abort('connectionfailed');
 await page.route('**/api/office/executions',lost);
 try{await page.locator('#office-status.office-state[data-kind="offline"]').waitFor({timeout:6000})}
 finally{await page.unroute('**/api/office/executions',lost)}
 await page.locator('#office-open').click();
 await page.locator('#office-runs .office-state[data-kind="empty"]').waitFor();
 const denied=route=>route.fulfill({status:403,contentType:'application/json',body:JSON.stringify({error:'Owner key required'})});
 await page.route('**/api/office/executions',denied);
 try{await page.locator('#office-status.office-state[data-kind="unauthorized"]').waitFor({timeout:6000})}
 finally{await page.unroute('**/api/office/executions',denied)}
 const issued=await page.evaluate(async()=>{
  const response=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},
   body:JSON.stringify({action:'agent-issue',seat_id:'research/worker-1'})});return (await response.json()).token;
 });
 await page.goto(base+'/seat-desk.html');
 await page.getByLabel('Seat key').fill(issued);
 await page.getByRole('button',{name:'Open seat'}).click();
 await page.locator('#desk-assignments .office-state[data-kind="empty"]').waitFor();
 await page.locator('#desk-lock').click();
 await page.getByLabel('Seat key').fill('not-a-seat-key');
 await page.getByRole('button',{name:'Open seat'}).click();
 await page.locator('#desk-status.office-state[data-kind="unauthorized"]').waitFor();
 const styles=await page.locator('#desk-status').evaluate(element=>({width:parseFloat(getComputedStyle(element).borderInlineStartWidth),height:element.getBoundingClientRect().height}));
 if(styles.width<4||styles.height<32)throw Error('Shared state lacks a legible marker');
 const seatVisual=await page.locator('#desk-status').evaluate(element=>({background:getComputedStyle(element).backgroundColor,border:getComputedStyle(element).borderInlineStartWidth}));
 if(JSON.stringify(ownerVisual)!==JSON.stringify(seatVisual))throw Error('Owner and Seat unauthorized states use different backgrounds or borders');
 const phone=await page.locator('#desk-status').evaluate(element=>({left:element.getBoundingClientRect().left,right:element.getBoundingClientRect().right,scroll:document.documentElement.scrollWidth}));
 if(phone.left<0||phone.right>390||phone.scroll>390)throw Error('Shared state clips in the phone viewport: '+JSON.stringify(phone));
 return 'Empty, unauthorized and offline states use one visual vocabulary across Owner, Office and Seat.';
}
