// Playwright runner. Requires a disposable CommandCenterHandler bound to 127.0.0.1:8767.
async (page) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto('http://127.0.0.1:8767/office.html');
  await page.locator('#directory button').last().click();
  await page.locator('#seats button').first().click();
  const access = page.locator('#seat-access');
  if (!(await access.innerText()).includes('Unlock')) throw Error('Locked inspector did not explain access');
  await page.locator('#office-key').fill('disposable-browser-owner');
  await page.locator('#office-open').click();
  await access.getByRole('button', {name:'Issue seat key'}).click();
  await access.getByRole('button', {name:'Confirm issue'}).click();
  await access.getByRole('textbox', {name:'One-time seat key'}).waitFor();
  const call = (path, options) => page.evaluate(async ({path, options}) => {
    const secret = document.querySelector('#seat-key-once').value;
    const res = await fetch(path, {...options, headers: {
      Authorization: 'Bearer '+secret,
      'Content-Type': 'application/json',
      ...options?.headers,
    }});
    return {status:res.status, body:await res.json()};
  }, {path,options});
  const inbox = await call('/api/agents/v1/inbox');
  if (inbox.status !== 200 || inbox.body.seat.id !== 'design/worker-1') throw Error('Wrong seat on issued key');
  await page.locator('#tower-brief').fill('Verify the heading hierarchy.');
  await page.locator('#tower-start').click();
  await page.locator('#office-runs article').first().waitFor();
  const assigned = await call('/api/agents/v1/inbox');
  if (assigned.body.assignments.length !== 1) throw Error('Assignment missing from API inbox');
  const {id,revision} = assigned.body.assignments[0];
  const moved = await call('/api/agents/v1/decision', {method:'POST',
    body:JSON.stringify({id,revision,decision:'advance',note:'Heading hierarchy checked.'})});
  if (moved.body.status !== 'Observer') throw Error('Decision did not advance live ledger');
  await page.getByRole('button', {name:'Refresh work ledger'}).click();
  await page.getByRole('heading', {name:'Section review · Observer'}).waitFor();
  await access.getByRole('button', {name:'Hide key'}).click();
  if (await access.getByRole('textbox', {name:'One-time seat key'}).count()) throw Error('Secret still present');
  await access.getByRole('button', {name:'Revoke seat key'}).click();
  await access.getByRole('button', {name:'Confirm revoke'}).click();
  await access.getByText('Revoked', {exact:true}).waitFor();
  if (errors.length) throw Error(errors.join('; '));
  return 'Locked inspector → owner issue → worker inbox → live Observer handoff → hide → revoke passed';
}
