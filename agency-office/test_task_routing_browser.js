// Playwright. Fresh disposable 127.0.0.1:8767 fixture only.
async page=>{
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8767/office.html');
 await page.getByLabel('Private launch key').fill('disposable-browser-owner');
 await page.getByRole('button',{name:'Open office',exact:true}).click();
 const form=page.locator('#work-commission');
 await form.getByLabel('Work template').selectOption('data-totals');
 await form.getByLabel('Analysis title').fill('Route rehearsal');
 await form.getByLabel('Approved dataset label').fill('Synthetic');
 await form.getByLabel('Whole-number values, one per line').fill('5\n8');
 await form.getByLabel('Department brief').fill('Total these approved synthetic figures.');
 await form.getByLabel('Task difficulty').selectOption('3');
 await form.getByLabel('Data sensitivity').selectOption('confidential');
 await form.getByLabel('Needs web access').check();
 await form.getByRole('button',{name:'Commission department work'}).click();
 const card=page.locator('.work-dossier').filter({has:page.getByRole('heading',{name:'Reproducible total · Worker'})});
 await card.getByText(/Manual only.*web_access/i).waitFor();
 const owner={'X-Office-Owner':'disposable-browser-owner'};
 const issue=await page.evaluate(async h=>{
  const r=await fetch('/api/office',{method:'POST',headers:{...h,'Content-Type':'application/json'},
   body:JSON.stringify({action:'agent-issue',seat_id:'data-analysis/worker-1'})});return r.json();
 },owner);
 const result=await page.evaluate(async token=>{
  const h={Authorization:'Bearer '+token,'Content-Type':'application/json'};
  const inbox=await (await fetch('/api/agents/v1/inbox',{headers:h})).json();
  const task=inbox.assignments[0];
  const response=await fetch('/api/agents/v1/execution',{method:'POST',headers:h,
   body:JSON.stringify({operation:'claim',id:task.id,revision:task.revision})});
  return {status:response.status,body:await response.json(),route:task.execution_policy.route};
 },issue.token);
 if(result.status!==400||result.route.decision!=='manual_only'||!result.body.error.includes('cannot run'))
  throw Error('Unsupported requirement started a local model claim');
 const profile=page.locator('#profile-commission');
 await profile.getByLabel('Profile name').fill('Nima');
 await profile.getByLabel('Approved role').fill('Design specialist');
 await profile.getByLabel('Brief',{exact:true}).fill('Draft a second internal profile.');
 await profile.getByRole('button',{name:'Commission profile'}).click();
 await page.locator('.work-dossier').getByRole('heading',{name:'Coworker profile · Worker'}).waitFor();
 await page.setViewportSize({width:390,height:844});
 const sizes=await page.evaluate(()=>({body:document.body.scrollWidth,viewport:innerWidth,
  forms:[...document.querySelectorAll('.commission')].map(e=>[e.scrollWidth,e.clientWidth])}));
 if(sizes.body>sizes.viewport+1||sizes.forms.some(([scroll,client])=>scroll>client+1))
  throw Error('Route classification controls overflow the 390px office');
 if(errors.length)throw Error(errors.join('; '));
 return 'Owner-declared difficulty, privacy and capability shown; unsupported model claim denied.';
}
