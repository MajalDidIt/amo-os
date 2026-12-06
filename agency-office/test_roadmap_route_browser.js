// Playwright. Open a seeded disposable Owner Walkthrough, not production.
async page=>{
 const url=new URL(page.url());
 if(url.protocol!=='http:'||url.hostname!=='127.0.0.1'||!url.port||url.port==='8766')
  throw Error('A disposable seeded Owner Walkthrough is required.');
 const p=await page.context().newPage();
 const reads=()=>p.evaluate(async()=>{
  const response=await fetch('/api/office',{headers:{'X-Office-Owner':'disposable-browser-owner'}});
  if(!response.ok)throw Error('Disposable Owner receipt unavailable');
  return (await response.json()).runs;
 });
 try{
  await p.setViewportSize({width:375,height:812});
  await p.goto(url.origin+'/');
  await p.locator('#owner-key').fill('disposable-browser-owner');
  await p.getByRole('button',{name:'Refresh my inbox'}).click();
  const title='Verify the approved pilot excerpt';
  const card=p.getByRole('region',{name:'Accepted roadmap'}).locator('article').filter({
   has:p.getByRole('link',{name:title,exact:true})
  });
  await card.getByRole('button',{name:'Commission follow-up'}).click();
  const dialog=p.getByRole('dialog',{name:'Commission follow-up'});
  const level=dialog.getByRole('combobox',{name:'Task difficulty',exact:true}),
        sensitivity=dialog.getByRole('combobox',{name:'Data sensitivity',exact:true});
  await level.waitFor({timeout:3000});
  await dialog.getByLabel('Approved Markdown note').setInputFiles({name:'review-note.md',mimeType:'text/markdown',buffer:Buffer.from('## Review boundary\nUse the supplied excerpt only.')});
  if(await dialog.evaluate(el=>el.scrollWidth>el.clientWidth+1))throw Error('Routing form overflows at 375px');
  await dialog.getByLabel('Worker seat',{exact:true}).fill('2');
  await dialog.getByLabel('QA worker seat',{exact:true}).fill('3');
  await dialog.getByLabel('Work brief',{exact:true}).fill('Review the supplied synthetic pilot note.');
  await dialog.getByLabel('Approved source title',{exact:true}).fill('Cedar sample note');
  await dialog.getByLabel('Source date',{exact:true}).fill('2026-12-05');
  await dialog.getByLabel('Approved source excerpt',{exact:true}).fill('This was a synthetic pilot. Do not generalize its result.');
  await level.selectOption('3');
  const create=dialog.getByRole('button',{name:'Create local work order'});
  await create.click();
  await dialog.getByRole('alert').filter({hasText:/difficulty.*sensitivity/i}).waitFor();
  if((await reads()).some(r=>r.roadmap_link?.title===title))throw Error('Partial classification created an order');
  await sensitivity.selectOption('confidential');
  await dialog.getByRole('checkbox',{name:'Needs long documents'}).check();
  await create.click();
  await dialog.waitFor({state:'hidden',timeout:4500});
  const order=(await reads()).find(r=>r.roadmap_link?.title===title);
  if(order?.markdown_note!=='## Review boundary\nUse the supplied excerpt only.')throw Error('Roadmap order lost the Owner-selected note');
  if(order?.task_requirements?.level!==3||order.task_requirements.sensitivity!=='confidential'||
     order.task_requirements.capabilities.join()!=='long_documents')throw Error('Ledger lost task requirements');
  if(order.execution||order.execution_policy?.route?.decision!=='manual_only'||
     order.execution_policy.route.cloud_allowed!==false)throw Error('Unsupported requirement did not preserve the manual-only boundary');
  return '375px roadmap form rejects a partial classification; recorded Level 3/confidential/long documents stays manual-only and unstarted.';
 }finally{await p.close()}
}
