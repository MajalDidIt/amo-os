// Playwright. Read-only readiness on a disposable local office.
async page=>{
 const errors=[];page.on('pageerror',error=>errors.push(error.message));
 await page.route('**/api/health',async route=>{
  const response=await route.fetch(),health=await response.json();
  const model=health.readiness.checks.find(row=>row.id==='local-model');
  model.state='missing';model.detail='Configured local model is not listed. Manual work remains available.';
  await route.fulfill({status:200,contentType:'application/json',body:JSON.stringify(health)});
 });
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#workbench').evaluate(element=>element.open=true);
 const panel=page.getByRole('region',{name:'Local readiness'});
 await panel.getByText('Office ledger').waitFor();
 await panel.getByRole('heading',{name:'Local model'}).waitFor();
 await panel.getByText('Speech input').waitFor();
 await panel.getByText('Speech output').waitFor();
 await panel.getByText(/not a generation test|Manual work remains available/).waitFor();
 await panel.getByText('Configured local model is not listed. Manual work remains available.').waitFor();
 await page.locator('#status').getByText(/configured model:/).waitFor();
 if(await panel.getByText('Voice ready', {exact:true}).count())throw Error('Files were presented as a verified voice test');
 for(const width of [1440,390]){
  await page.setViewportSize({width,height:850});
  if(await panel.evaluate(element=>element.scrollWidth>element.clientWidth+1))throw Error('Readiness panel overflows at '+width);
 }
 if(errors.length)throw Error(errors.join('; '));
 return 'Read-only readiness distinguishes local ledger, listed model and present voice files from generation, microphone and playback tests.';
}
