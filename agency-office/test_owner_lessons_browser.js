// Static lessons must stay usable locally without secrets or provider requests.
async page=>{
 const external=[];const track=req=>{if(!req.url().startsWith('http://127.0.0.1:8767/'))external.push(req.url())};
 page.on('request',track);
 try{
  await page.goto('http://127.0.0.1:8767/');
  await page.getByRole('link',{name:'Offline field guide',exact:true}).click({timeout:2000});
  await page.getByRole('heading',{name:'Run the office when the internet cannot help.',exact:true}).waitFor();
  for(const name of ['Know what is actually running','Write a brief QA can reject','Recover without guessing'])await page.getByRole('heading',{name,exact:true}).waitFor();
  await page.getByRole('link',{name:'Practice: a falsifiable brief',exact:true}).press('Enter');
  if(new URL(page.url()).hash!=='#brief')throw Error('Lesson navigation failed');
  for(const width of [1440,390]){await page.setViewportSize({width,height:900});if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Lesson overflows '+width)}
  if(external.length)throw Error('Lesson made external requests');
  if(await page.locator('input[type=password]').count())throw Error('Lesson unexpectedly asks for credentials');
  await page.getByRole('link',{name:'Return to Owner lobby',exact:true}).click();
  await page.getByRole('heading',{name:/Owner entrance/}).waitFor();
  return 'Local lesson link, three practical lessons, keyboard anchors, desktop/mobile, no credentials or external requests passed.';
 }finally{page.off('request',track)}
}
