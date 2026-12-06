// Playwright. Disconnect messaging must remain visible and fit the phone viewport.
async page=>{
 await page.setViewportSize({width:390,height:844});
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 await page.locator('#health-cards .health-card').first().waitFor();
 const drop=route=>route.abort('connectionfailed');
 await page.route('**/api/health',drop);
 try{
  await page.locator('#refresh-health').click();
  await page.locator('#health-summary[data-state="disconnected"]').waitFor();
  const alert=await page.locator('#health-summary').evaluate(element=>{
   const box=element.getBoundingClientRect(),style=getComputedStyle(element);
   return {left:box.left,right:box.right,width:box.width,border:parseFloat(style.borderInlineStartWidth),height:box.height,scroll:document.documentElement.scrollWidth};
  });
  if(alert.left<0||alert.right>390||alert.width<200||alert.height<32||alert.border<4||alert.scroll>390)throw Error('Mobile disconnect alert clips or lacks its border: '+JSON.stringify(alert));
 }finally{await page.unroute('**/api/health',drop)}
 return 'Disconnect alert remains legible and within a 390px mobile viewport.';
}
