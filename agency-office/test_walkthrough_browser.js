// Playwright. Run against the disposable office on 127.0.0.1:8767.
async page=>{
 const view=await page.context().newPage();
 const errors=[];
 view.on('pageerror',e=>errors.push(e.message));
 try{
  await view.emulateMedia({reducedMotion:'reduce'});
  await view.setViewportSize({width:1440,height:920});
  await view.goto('http://127.0.0.1:8767/office.html?floor=3&seat=2');
  await view.locator('#dept').getByText('Research',{exact:true}).waitFor();
  await view.getByRole('button',{name:'Walkthrough',exact:true}).press('Enter',{timeout:4500});
  const route=view.getByRole('group',{name:'Walkthrough stops'});
  await route.getByRole('button',{name:'Entry',exact:true,pressed:true}).waitFor();
  const first=await view.locator('#scene').screenshot();
  await route.getByRole('button',{name:'Landmark',exact:true}).press('Enter');
  await view.locator('#tour-caption').getByText(/Evidence stacks/).waitFor();
  const second=await view.locator('#scene').screenshot();
  if(first.equals(second))throw Error('Landmark camera did not move');
  await route.getByRole('button',{name:'Workstations',exact:true}).press('Enter');
  const third=await view.locator('#scene').screenshot();
  if(second.equals(third))throw Error('Workstation camera did not move');
  await view.locator('#seats button[aria-pressed=true]').getByText('Worker 2',{exact:true}).waitFor();
  await view.setViewportSize({width:375,height:812});
  if(await view.locator('.viewport').evaluate(e=>e.scrollWidth>e.clientWidth+1))throw Error('Floor tour controls overflow');
  await view.getByRole('button',{name:'Back to floor map',exact:true}).press('Enter');
  await route.waitFor({state:'hidden'});
  await view.locator('#seats button[aria-pressed=true]').getByText('Worker 2',{exact:true}).waitFor();
  if(errors.length)throw Error(errors.join('; '));
  return 'Research floor walkthrough: three distinct camera views, keyboard and reduced motion, narrow layout, and seat preserved';
 }finally{await view.close()}
}
