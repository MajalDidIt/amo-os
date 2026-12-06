// Playwright. Returned and stopped work must use the shared state treatment.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 const ids=await page.evaluate(async()=>{
  const headers={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  const post=async body=>{const response=await fetch('/api/office',{method:'POST',headers,body:JSON.stringify(body)}),data=await response.json();if(!response.ok)throw Error(data.error);return data};
  const get=async id=>{const response=await fetch('/api/office',{headers}),data=await response.json();return data.runs.find(run=>run.id===id)};
  const returned=(await post({action:'tower-start',section:'Research',seat:2,brief:'Review a local source and return it for revision.'})).id;
  await post({action:'tower-next',id:returned,stage:'Worker',revision:0,note:'Submitted the first source review.'});
  const review=await get(returned);
  await post({action:'tower-return',id:returned,stage:review.status,revision:review.revision,note:'Evidence needs one more source.'});
  const stopped=(await post({action:'tower-start',section:'Design',seat:1,brief:'Stop this disposable design order.'})).id;
  await post({action:'stop',id:stopped,note:'Owner stopped the rehearsal.'});
  return {returned,stopped};
 });
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 const returned=page.locator('#run-'+ids.returned),stopped=page.locator('#run-'+ids.stopped);
 await returned.locator('.office-state[data-kind="returned"]').waitFor();
 await stopped.locator('.office-state[data-kind="stopped"]').waitFor();
 if(!(await returned.textContent()).includes('Evidence needs one more source.'))throw Error('Return evidence missing');
 if(!(await stopped.textContent()).includes('Owner stopped the rehearsal.'))throw Error('Stop reason missing');
 if(await stopped.getByRole('button',{name:'Stop run'}).count())throw Error('Stopped run retained Stop action');
 const token=await page.evaluate(async()=>{
  const response=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},
   body:JSON.stringify({action:'agent-issue',seat_id:'research/worker-2'})});return (await response.json()).token;
 });
 await page.goto('http://127.0.0.1:8767/seat-desk.html');
 await page.getByLabel('Seat key').fill(token);
 await page.getByRole('button',{name:'Open seat'}).click();
 await page.locator('#desk-assignments .office-state[data-kind="returned"]').first().waitFor();
 return 'Returned and stopped runs use the same state treatment while preserving evidence and authority.';
}
