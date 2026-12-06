// Playwright. Run against a disposable office on 127.0.0.1:8767.
async page=>{
 const fallback=await page.context().newPage();
 try{
  await fallback.addInitScript(()=>{
   const original=HTMLCanvasElement.prototype.getContext;
   HTMLCanvasElement.prototype.getContext=function(type,...args){
    return this.id==='scene'?null:original.call(this,type,...args);
   };
  });
  await fallback.emulateMedia({reducedMotion:'reduce'});
  await fallback.setViewportSize({width:375,height:812});
  await fallback.goto('http://127.0.0.1:8767/office.html?floor=2');
  await fallback.getByText('Directory only · Level 02',{exact:true}).waitFor({timeout:5000});
  await fallback.getByText('3D is unavailable. Use the floor directory and staff register.',{exact:true}).waitFor({timeout:5000});
  await fallback.locator('#directory').getByRole('button',{name:/^03.*Research/}).press('Enter');
  await fallback.locator('#floor-landmark').getByText('Evidence stacks',{exact:true}).waitFor();
  await fallback.locator('#seats').getByRole('button',{name:'Worker 2',exact:true}).press('Enter');
  if(await fallback.locator('#seats button[aria-pressed=true]').innerText()!=='Worker 2')throw Error('Keyboard selection failed');
  if(!await fallback.getByRole('button',{name:'Focus avatar'}).isDisabled())throw Error('Unavailable portrait remains enabled');
  await fallback.getByLabel('Private launch key').fill('disposable-browser-owner');
  await fallback.getByRole('button',{name:'Open office',exact:true}).press('Enter');
  await fallback.getByRole('button',{name:'Configure seat',exact:true}).press('Enter');
  await fallback.getByRole('dialog',{name:/research\/worker-2/}).getByLabel('Worker instructions').waitFor();
  await fallback.keyboard.press('Escape');
  await fallback.getByRole('link',{name:/Owner lobby/}).press('Enter');
  await fallback.getByRole('heading',{name:/Owner entrance/}).waitFor();
  if(await fallback.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Mobile Lobby overflows');
  return '3D-disabled at 375px: keyboard floor and seat selection, Owner setup and return to Lobby passed';
 }finally{await fallback.close()}
}
