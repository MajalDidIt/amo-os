async page => {
 await page.goto('http://127.0.0.1:8767/office.html');
 for(const width of [1440,900,390]){
  await page.setViewportSize({width,height:900});
  const heading=await page.locator('.atlas aside h1').evaluate(e=>({content:e.clientWidth,ink:e.scrollWidth}));
  if(heading.ink>heading.content)throw Error('Floor directory heading clips at '+width+'px');
 }
 return 'Building directory heading fits its own column on desktop, tablet and mobile.';
}
