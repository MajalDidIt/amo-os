// Playwright. Isolated ledger only; no live owner credentials or providers.
async page=>{
 const target=new URL(page.url()),errors=[];
 const base=target.protocol==='http:'&&target.hostname==='127.0.0.1'&&target.port&&target.port!=='8766'?
  target.origin:'http://127.0.0.1:8767';
 const ballotWrites=[];
 await page.route('**/api/office',async route=>{
  if(route.request().method()==='POST'){
   const body=route.request().postDataJSON();
   if(body.action==='trial-record'||body.action==='trial-exclude')ballotWrites.push(body);
  }
  await route.continue();
 });
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 const form=page.locator('#profile-commission');
 await form.getByLabel('Profile name').fill('Mina');
 await form.getByLabel('Approved role').fill('Designer');
 await form.getByLabel('Brief',{exact:true}).fill('Help a new visitor request a layout review.');
 await form.getByLabel('Tester Lab audience').selectOption('first-visit');
 await form.getByRole('combobox',{name:'Task difficulty'}).selectOption('2');
 await form.getByRole('combobox',{name:'Data sensitivity'}).selectOption('internal');
 await form.getByLabel('Comparison worker',{exact:true}).fill('2',{timeout:2000});
 await form.getByRole('button',{name:'Commission matched pair'}).click();
 const board=page.getByRole('region',{name:'Matched worker trials'});
 await board.getByText('In progress',{exact:true}).waitFor();
 await page.evaluate(async()=>{
   const owner={'X-Office-Owner':'disposable-browser-owner'};
   async function api(path,body,headers){
     const r=await fetch(path,{method:body?'POST':'GET',headers:{...headers,'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined});
     const d=await r.json();if(!r.ok)throw Error(d.error);return d;
   }
   const seat=async id=>({Authorization:'Bearer '+(await api('/api/office',{action:'agent-issue',seat_id:id},owner)).token});
   const trial=(await api('/api/office',{action:'trial-board'},owner)).trials[0],obs=await seat('design/observer'),qa=await seat('qa/worker-3');
   for(const c of trial.candidates){
     const worker=await seat('design/worker-'+c.seat);
     async function advance(h,data){
       const inbox=await api('/api/agents/v1/inbox',null,h),task=inbox.assignments.find(t=>t.id===c.run);
       return api('/api/agents/v1/decision',{id:c.run,revision:task.revision,decision:'advance',note:'Checked the draft.',...data},h);
     }
     const step=c.seat===1?'Send your draft to Mina.':'Circle the unclear part and send your sketch to Mina.';
     const v=(await advance(worker,{artifact:{name:'Mina',role:'Designer',summary:'Reviews layouts.',next_step:step}})).artifact.version;
     await advance(obs,{artifact_version:v});
     await advance(qa,{artifact_version:v,tester_result:{outcome:'clear',quote:step,observation:'Names the next action.'}});
   }
 });
 await board.getByRole('button',{name:'Refresh comparisons'}).click();
 await board.getByText('Ready',{exact:true}).waitFor();
 const lobby=await page.context().newPage();
 try{
  await lobby.goto(base+'/');await lobby.locator('#owner-key').fill('disposable-browser-owner');await lobby.locator('#inbox').click();
  const link=lobby.getByRole('link',{name:/Compare profiles.*Help a new visitor/});
  const target=await link.getAttribute('href',{timeout:2000});
  if(!(target||'').startsWith('/office.html?floor=2#trial-'))throw Error('Missing exact QA comparison route');
  const opening=lobby.waitForEvent('popup');await link.click();const room=await opening;
  try{
   await room.locator('#office-key').fill('disposable-browser-owner');await room.locator('#office-open').click();
   await room.waitForFunction(()=>location.hash.slice(1)===document.activeElement?.id,{},{timeout:2500});
  }finally{await room.close()}
 }finally{await lobby.close()}
 await board.getByLabel('A · exact excerpt').fill('Send your draft');
 await board.getByLabel('B · exact excerpt').fill('Circle the unclear part');
 await board.getByLabel('More useful').selectOption('tie');
 await board.getByLabel('More creatively useful').selectOption('b');
 await board.getByLabel('Reason for both choices').fill('Both say where to send the draft; marking the unclear part makes feedback more specific.');
 await board.getByLabel('I checked').check();
 await page.evaluate(()=>{document.querySelector('#office-key').value='invalid-owner-key'});
 await board.getByRole('button',{name:'Record comparison'}).click();
 await board.getByText('Local owner key required').waitFor();
 if(await board.getByRole('button',{name:'Recover original receipt'}).isVisible())
  throw Error('A definitive Owner 403 was treated as an uncertain ballot');
 await page.evaluate(()=>{document.querySelector('#office-key').value='disposable-browser-owner'});
 let lost=0;
 let reached,release;
 const committed=new Promise(resolve=>reached=resolve),held=new Promise(resolve=>release=resolve);
 const lose=async route=>{
  if(route.request().method()==='POST'&&route.request().postDataJSON().action==='trial-record'){
   lost++;ballotWrites.push(route.request().postDataJSON());await route.fetch();reached();await held;
   await route.abort('connectionfailed');
  }else await route.continue();
 };
 await page.route('**/api/office',lose);
 await board.getByRole('button',{name:'Record comparison'}).click();
 await committed;
 const exclusion=board.getByText('Exclude this case from comparisons');
 await exclusion.click();
 await board.getByLabel('Why this case is not comparable').fill('Do not exclude while a ballot is in flight.');
 if(!await board.getByRole('button',{name:'Exclude case'}).isDisabled())
  throw Error('A second ballot action remained enabled during the first write');
 if(!await board.getByRole('button',{name:'Record comparison'}).isDisabled())
  throw Error('In-flight ballot left a fresh submission enabled');
 if(ballotWrites.length!==2)throw Error('A second ballot action ran during the first write');
 await page.locator('#office-key').fill('');
 release();
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 await board.getByText(/outcome.*unknown/i).waitFor();
 if(lost!==1)throw Error('Ambiguous ballot automatically retried');
 await page.unroute('**/api/office',lose);
 await board.getByRole('button',{name:'Recover original receipt'}).click();
 await board.getByText('Recorded',{exact:true}).waitFor();
 if(ballotWrites.length!==3||ballotWrites[1].request_id!==ballotWrites[2].request_id||
  !/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/.test(ballotWrites[1].request_id||''))
  throw Error('Owner comparison recovery did not reuse the original replay ID');
 await board.getByText(/1 of 10.*no ranking/i).waitFor();
 await board.locator('.trial-summary').getByText(/Level 2 \/ internal.*2048 output token limit/).waitFor();
 await page.setViewportSize({width:390,height:844});
 if(await board.evaluate(e=>e.scrollWidth>e.clientWidth+1))throw Error('Trial panel overflows at mobile width');
 await page.locator('#office-key').fill('');
 if(await board.locator('article').count())throw Error('Locked office retained private trial details');
 if(errors.length)throw Error(errors.join('; '));
 return 'Paired order → independent QA → exact excerpts → recorded tie and creative preference → threshold held → lock clears board.';
}
