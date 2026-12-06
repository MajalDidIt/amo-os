// Playwright. Run only on a fresh disposable browser_fixture.py on port 8767.
async page=>{
 const p=await page.context().newPage(),errors=[];
 p.on('pageerror',error=>errors.push(error.message));
 try{
  await p.goto('http://127.0.0.1:8767/office.html');
  await p.locator('#office-key').fill('disposable-browser-owner');
  await p.locator('#office-open').click();
  const form=p.locator('#profile-commission');
  await form.locator('[name=name]').fill('Schedule Test');
  await form.locator('[name=profile_role]').fill('Designer');
  await form.locator('[name=brief]').fill('Synthetic scheduled profile.');
  await form.locator('[name=not_before]').fill('2090-01-01T09:00:00Z');
  await form.getByRole('button',{name:'Commission profile',exact:true}).click();
  await p.locator('#office-runs').getByText('Synthetic scheduled profile.',{exact:false}).first().waitFor();
  await p.goto('http://127.0.0.1:8767/');
  await p.locator('#owner-key').fill('disposable-browser-owner');
  await p.locator('#owner-key').press('Enter');
  const queue=p.getByRole('region',{name:'Scheduled work'});
  await queue.getByText('Waiting for start time',{exact:true}).waitFor();
  await queue.getByText('Not before 2090-01-01 09:00:00 UTC',{exact:true}).waitFor();
  const control=p.getByRole('region',{name:'Department claim control'});
  await control.getByLabel('Department').selectOption({label:'Design'});
  await control.getByLabel('Owner reason').fill('Synthetic schedule pause.');
  await control.getByRole('button',{name:'Pause model claims'}).click();
  await queue.getByText('Department paused',{exact:true}).waitFor();
  await p.locator('#owner-key').fill('');
  await queue.waitFor({state:'hidden'});
  if(errors.length)throw Error(errors.join('; '));
  return 'Schedule saved through Owner form, shown with UTC status, paused, and hidden on lock.';
 }finally{await p.close()}
}
