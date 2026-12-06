// Playwright. Requires a fresh disposable listener on 127.0.0.1:8767.
async page => {
  const base='http://127.0.0.1:8767', errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base+'/office.html');
  if(!(await page.locator('#work-commission').count()))throw Error('Department work studio is missing');
  const issue=seat_id=>page.evaluate(async seat_id=>{
    const r=await fetch('/api/office',{method:'POST',
      headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},
      body:JSON.stringify({action:'agent-issue',seat_id})});
    return (await r.json()).token;
  },seat_id);
  const worker=await issue('web-dev/worker-1'), observer=await issue('web-dev/observer'), qa=await issue('qa/worker-3');
  await page.getByLabel('Private launch key').fill('disposable-browser-owner');
  await page.getByRole('button',{name:'Open office',exact:true}).click();
  const studio=page.locator('#work-commission');
  await studio.getByLabel('Work template').selectOption('web-preview');
  await studio.getByLabel('Subject').fill('Intake preview');
  await studio.getByLabel('Approved headline').fill('Review new briefs');
  await studio.getByLabel('Approved action label').fill('See the steps');
  await studio.getByLabel('Department brief').fill('Explain the intake flow using the approved headline and action.');
  await studio.getByRole('button',{name:'Commission department work'}).click();
  await page.getByRole('heading',{name:'Local page preview · Worker'}).waitFor();
  const desk=await page.context().newPage();
  desk.on('pageerror',e=>errors.push(e.message));
  async function seat(token){
    await desk.goto(base+'/seat-desk.html');
    await desk.getByLabel('Seat key').fill(token);
    await desk.getByRole('button',{name:'Open seat'}).click();
    await desk.getByRole('heading',{name:'Local page preview',exact:true}).waitFor();
  }
  await seat(worker);
  await desk.getByLabel('Page headline').fill('Review new briefs');
  await desk.getByLabel('Intro', {exact:true}).fill('This page shows the office intake steps.');
  await desk.getByLabel('Action label',{exact:true}).fill('See the steps');
  await desk.getByLabel('Detail sections, one per line').fill('Read the brief.\nSend it for review.');
  await desk.getByLabel('Decision note').fill('The local page is ready for preview.');
  await desk.getByRole('button',{name:'Send to Observer'}).click();
  await desk.getByText('Sent to Observer.').waitFor();
  await seat(observer);
  await desk.getByLabel('Decision note').fill('Forward the page to independent QA.');
  await desk.getByRole('button',{name:'Send to independent QA'}).click();
  await desk.getByText('Sent to Independent QA.').waitFor();
  await seat(qa);
  const preview=desk.getByRole('region',{name:'Local page preview'});
  await preview.getByRole('heading',{name:'Review new briefs'}).waitFor();
  if(await preview.getByText('Send it for review.').isVisible())throw Error('Preview details did not start collapsed');
  await preview.getByRole('button',{name:'See the steps'}).click();
  await preview.getByText('Send it for review.').waitFor();
  await desk.getByLabel('Decision note').fill('Verified the displayed heading and that the disclosure reveals the intake steps.');
  await desk.getByRole('button',{name:'Pass review'}).click();
  await desk.getByText('Sent to Section CEO.').waitFor();
  await page.getByRole('button',{name:'Refresh work ledger'}).click();
  await page.getByRole('heading',{name:'Local page preview · Section CEO'}).waitFor();
  await page.getByText('Primary action label: matched source',{exact:true}).waitFor();
  const download=page.waitForEvent('download');
  await page.getByRole('button',{name:'Export reviewed artifact'}).click();
  if(!(await download).suggestedFilename().endsWith('-v1.json'))throw Error('Missing reviewed version download');
  await desk.close();
  if(errors.length)throw Error(errors.join('; '));
  return 'Web Dev commission → typed browser preview → disclosure verified by QA → owner sees source-check receipt';
}
