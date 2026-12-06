// Playwright. A worker handoff must not strand focus on the removed decision card.
async page=>{
 await page.goto('http://127.0.0.1:8767/seat-desk.html');
 const token=await page.evaluate(async()=>{
  const headers={'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'};
  await fetch('/api/office',{method:'POST',headers,body:JSON.stringify({action:'tower-start',section:'Research',seat:2,brief:'Review approved local source.'})});
  const response=await fetch('/api/office',{method:'POST',headers,body:JSON.stringify({action:'agent-issue',seat_id:'research/worker-2'})});
  return (await response.json()).token;
 });
 await page.getByLabel('Seat key').fill(token);await page.getByLabel('Seat key').press('Enter');
 await page.getByRole('heading',{name:'Section review',exact:true}).waitFor();
 await page.getByLabel('Decision note').fill('Reviewed the approved local source.');
 await page.getByRole('button',{name:'Advance',exact:true}).focus();await page.keyboard.press('Enter');
 await page.locator('#desk-status').getByText(/Sent to Observer/).waitFor();
 if(!(await page.locator('#desk-status').evaluate(element=>element===document.activeElement)))throw Error('Successful handoff left focus on the removed card');
 return 'Worker handoff moves focus to the announced receipt after the decision card closes.';
}
