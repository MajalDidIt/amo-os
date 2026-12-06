// Disposable local listener; no service connection or credential action.
async (page) => {
  await page.goto('http://127.0.0.1:8767/');
  const cards = page.locator('#integration-cards article.integration');
  await cards.first().waitFor({state:'attached'});
  if (await cards.count() !== 4) throw Error('Expected four distinct service cards.');
  for (const card of await cards.all()) {
    const text = await card.textContent();
    for (const expected of [
      'App configured: not configured',
      'Account authenticated: not verified',
      'End-to-end tested: not run',
    ]) if (!text.includes(expected)) throw Error('Missing independent evidence: '+expected);
    if (text.includes('connected · verified')) throw Error('Historical note promoted to live proof.');
  }
  const current = await (await page.request.get('http://127.0.0.1:8767/api/integrations')).json();
  const legacy = {requests:current.requests,services:current.services.map((service) => ({
    id:service.id,name:service.name,read:service.read,draft:service.draft,
    execute:service.execute,status:'connected',note:'Old status record',
  }))};
  await page.route('**/api/integrations', route => route.fulfill({json:legacy}));
  await page.reload();
  await cards.first().waitFor({state:'attached'});
  for (const card of await cards.all()) {
    const text = await card.textContent();
    if (text.includes('undefined') || !text.includes('App configured: not configured') ||
        !text.includes('Account authenticated: not verified') ||
        !text.includes('End-to-end tested: not run')) throw Error('Legacy API displayed as verified or broken evidence.');
  }
  await page.route('**/api/office/availability', route => route.fulfill({json:{
    model:'local-test',ready:false,generation:{state:'untested'},
    services:[{name:'Gmail',status:'connected'}],
  }}));
  await page.goto('http://127.0.0.1:8767/office.html');
  await page.locator('#services').filter({hasText:'Gmail'}).waitFor({state:'attached'});
  const monitor = await page.locator('#services').textContent();
  if (!monitor.includes('connection unverified') || monitor.includes('Gmail · connected'))
    throw Error('Robot Office promoted an old status record into a current connection claim.');
  return 'Four integration cards separated configuration, authentication and test evidence.';
}
