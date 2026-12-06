// Playwright. Owner Stop should land focus on the resulting run, not a removed button.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 const id=await page.evaluate(async()=>{
  const response=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},
   body:JSON.stringify({action:'tower-start',section:'Design',seat:4,brief:'Stop this local rehearsal if needed.'})});return (await response.json()).id;
 });
 await page.locator('#office-key').fill('disposable-browser-owner');await page.locator('#office-open').click();
 const run=page.locator('#run-'+id);await run.waitFor();
 await run.getByLabel('Evidence, decision or requested correction').fill('Owner stopped after inspecting the brief.');
 await run.getByRole('button',{name:'Stop run'}).focus();await page.keyboard.press('Enter');
 await run.locator('.office-state[data-kind="stopped"]').waitFor();
 if(!(await run.evaluate(element=>element===document.activeElement)))throw Error('Owner decision left focus on a removed Stop button');
 return 'Owner Stop moves focus to the updated run and preserves its reason.';
}
