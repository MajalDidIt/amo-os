// Disposable ledger: filter floor work by persisted project, never the global Owner decision list.
async page => {
 await page.goto('http://127.0.0.1:8767/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 const ids = await page.evaluate(async () => {
  const headers={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  async function start(action, fields){
   const response=await fetch('/api/office',{method:'POST',headers,body:JSON.stringify({action,...fields})});
   if(!response.ok)throw Error((await response.json()).error);
   return (await response.json()).id;
  }
  return [
   await start('tower-start',{section:'Design',seat:1,brief:'North typography',project:'Agency North'}),
   await start('tower-start',{section:'Design',seat:1,brief:'South typography',project:'Agency South'}),
   await start('assign',{job:'Spending',brief:'Budget review remains Owner-only.',project:'Agency South'})
  ];
 });
 await page.locator('#office-refresh').click();
 if(await page.locator('#project-filter option').first().innerText()!=='All work')
  throw Error('All-scope label must include unlabeled legacy work');
 const floor=page.locator('#directory [data-floor="0"]');
 await floor.getByText('2 assigned',{exact:true}).waitFor();
 await page.locator('#project-filter').selectOption('Agency North');
 await floor.getByText('1 assigned',{exact:true}).waitFor();
 await floor.click();
 await page.locator('#seats button').first().click();
 const details=await page.locator('#details').innerText();
 if(!details.includes('North typography')||details.includes('South typography'))throw Error('Avatar inspection crossed the project filter');
 if(!await page.locator('#office-runs').getByText('Budget review remains Owner-only.').count())
  throw Error('A different project’s Owner decision was hidden');
 if(!await page.locator('#run-'+ids[0]).getByText('Agency North').count())throw Error('Run dossier lost its project label');
 await page.locator('#project-filter').selectOption('');
 await floor.getByText('2 assigned',{exact:true}).waitFor();
 await page.locator('#office-key').fill('');
 if(await page.locator('#project-filter option').count()!==1)throw Error('Lock retained private project choices');
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#inbox').click();
 const ownerCard=page.locator('#requests').getByText('Budget review remains Owner-only.').locator('..');
 await ownerCard.getByText('Project · Agency South').waitFor();
 return 'Project filter scopes tower work; Owner decision stays global and labelled; lock clears project names.';
}
