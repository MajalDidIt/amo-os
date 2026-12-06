// Playwright. Fresh disposable office, no live Owner credentials.
async page=>{
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('.owner-directory-tools>summary').click();
 const root=page.getByRole('region',{name:'Find office work'}),query=root.getByLabel('Search workers and work');
 await query.waitFor({timeout:2000});
 if(!await query.isDisabled())throw Error('Private search unlocked before Owner login');
 const ids=await page.evaluate(async()=>{
  async function post(data){const r=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},body:JSON.stringify(data)});if(!r.ok)throw Error((await r.json()).error);return r.json()}
  const run=await post({action:'profile-start',design_seat:2,qa_seat:3,name:'Nima',profile_role:'Designer',brief:'Prepare the Persian onboarding guide.'});
  const {token}=await post({action:'agent-issue',seat_id:'design/worker-2'});
  const r=await fetch('/api/agents/v1/decision',{method:'POST',headers:{Authorization:'Bearer '+token,'Content-Type':'application/json'},body:JSON.stringify({id:run.id,revision:0,decision:'advance',note:'Draft for review.',artifact:{name:'Nima',role:'Designer',summary:'راهنمای همکار جدید',next_step:'Send the draft for review.'}})});
  if(!r.ok)throw Error((await r.json()).error);
  await post({action:'assign',job:'Spending',brief:'Owner spending decision stays visible.'});
  return run.id;
 });
 await page.locator('#owner-key').fill('disposable-browser-owner');await page.locator('#inbox').click();
 await page.getByText('Owner spending decision stays visible.',{exact:false}).waitFor();
 if(await page.locator('#requests').evaluate(e=>e.getBoundingClientRect().top)>=await root.evaluate(e=>e.getBoundingClientRect().top))throw Error('Search pushes Owner decisions below discovery');
 await query.fill('design/worker-2');
 const seat=root.getByRole('link',{name:'design/worker-2',exact:true});await seat.waitFor();
 if(await seat.getAttribute('href')!=='/office.html?floor=1&seat=2')throw Error('Wrong seat route');
 await query.fill('همکار جدید');
 const work=root.getByRole('link',{name:'Nima',exact:true});await work.waitFor();
 if(!(await work.getAttribute('href')).endsWith('#run-'+ids))throw Error('Search result is not the submitted artifact');
 const open=page.waitForEvent('popup');await work.press('Enter');const office=await open;
 try{await office.locator('#office-key').fill('disposable-browser-owner');await office.locator('#office-open').click();
  await office.waitForFunction(()=>document.activeElement?.id===location.hash.slice(1));}
 finally{await office.close()}
 await root.getByLabel('Search floor').selectOption('3');
 await root.getByText('No matches in this snapshot.',{exact:true}).waitFor();
 await page.getByText(/Owner spending decision stays visible/).waitFor();
 await root.getByLabel('Search floor').selectOption('0');
 await query.fill(ids);await work.waitFor();
 await page.setViewportSize({width:390,height:850});
 if(await root.evaluate(e=>e.scrollWidth>e.clientWidth+1))throw Error('Search overflows mobile');
 await page.locator('#owner-key').fill('');
 if(await root.getByRole('link').count()||await query.inputValue())throw Error('Lock retained search data');
 if(errors.length)throw Error(errors.join('; '));
 return 'Exact seat → current Persian artifact → separate dossier → floor filter preserves decisions → mobile → lock clears.';
}
