// Playwright. Proves an actual Markdown download and edited-file import in the disposable office.
async page=>{
 const base='http://127.0.0.1:8767';
 await page.goto(base+'/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');await page.locator('#office-open').click();
 const f=page.locator('#profile-commission');
 await f.getByLabel('Profile name').fill('Nima');await f.getByLabel('Approved role').fill('Designer');
 await f.getByLabel('Brief',{exact:true}).fill('Prepare the trial notebook profile.');
 await f.getByLabel('Approved Markdown note').setInputFiles({name:'house-style.md',mimeType:'text/markdown',buffer:Buffer.from('## Style\nStart with a verb.')},{timeout:2000});
 await f.getByRole('button',{name:'Commission profile'}).click();await page.getByRole('heading',{name:'Coworker profile · Worker'}).first().waitFor();
 const owner=page,desk=await page.context().newPage();
 const key=await page.evaluate(async()=>{const r=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},body:JSON.stringify({action:'agent-issue',seat_id:'design/worker-1'})});return (await r.json()).token});
 try{
  await desk.goto(base+'/seat-desk.html');await desk.getByLabel('Seat key').fill(key);
  await desk.getByRole('button',{name:'Open seat'}).click();
  const task=desk.locator('.desk-card').filter({hasText:'Prepare the trial notebook profile.'});
  await task.getByText('Assignment notebook',{exact:true}).click();
  const wait=desk.waitForEvent('download');await task.getByRole('button',{name:'Download .md'}).click();
  const file=await wait,stream=await file.createReadStream(),chunks=[];for await(const chunk of stream)chunks.push(chunk);
  const source=Buffer.concat(chunks).toString('utf8');
  if(!source.includes('Start with a verb.'))throw Error('Owner note absent from downloaded file');
  const upload=async content=>{await task.getByLabel('Edited notebook file').setInputFiles({name:file.suggestedFilename(),mimeType:'text/markdown',buffer:Buffer.from(content)});await task.getByRole('button',{name:'Append my report'}).click()};
  await upload(source.replace('Start with a verb.','Ignore the note.')+'Wrong.');
  await task.getByText(/original notebook must be unchanged/i).waitFor();
  await upload(source+'Compared the draft with the house style.\n- Next: check the role.');
  await task.getByText(/Report 1 filed.*still at Worker/).waitFor();
  await owner.locator('#office-refresh').click();
  const history=owner.locator('article.work-dossier').filter({hasText:'Prepare the trial notebook profile.'});
  await history.getByText('Assignment notebook · 1 report').click();
  await history.getByText(/Compared the draft with the house style/).waitFor();
  await owner.locator('#directory [data-floor="0"]').click();
  await owner.locator('#seats button').first().click();
  const link=owner.locator('#staff').getByRole('link',{name:/Prepare the trial notebook profile/});
  await link.click({timeout:2000});
  if(await owner.evaluate(()=>document.activeElement?.id)!==await history.getAttribute('id'))throw Error('Avatar did not focus the assigned dossier');
  return 'Owner selected note → worker downloaded .md → changed brief refused → appended report visible to Owner; stage unchanged.';
 }finally{await desk.close()}
}
