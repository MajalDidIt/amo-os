// Disposable ledger only. Catches stale search results after a failed refresh,
// and pagination that loses/duplicates seats or fails to reset for a new query.
async page=>{
 await page.goto('http://127.0.0.1:8767/');
 await page.locator('.owner-directory-tools>summary').click();
 const root=page.getByRole('region',{name:'Find office work'}),query=root.getByLabel('Search workers and work');
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#inbox').click();await query.fill('worker');
 await root.getByLabel('Result type').selectOption('seat');
 await root.getByRole('status').getByText(/12 of 180 matches/).waitFor();
 await root.getByRole('button',{name:'More results'}).click();
 await root.getByRole('status').getByText(/24 of 180 matches/).waitFor();
 const hrefs=await root.getByRole('link').evaluateAll(a=>a.map(x=>x.href));
 if(hrefs.length!==24||new Set(hrefs).size!==24)throw Error('Pagination lost or duplicated seat routes');
 await query.fill('head-chef');
 await root.getByRole('link',{name:'office/head-chef',exact:true}).waitFor();
 if(await root.getByRole('link').count()!==1)throw Error('New query retained previous matches');
 const fail=route=>route.abort('connectionfailed');
 await page.route('**/api/office',fail);
 await page.locator('#inbox').click();
 await page.locator('#owner-status').getByText(/Owner desk unavailable/).waitFor();
 if(!await query.isDisabled()||await query.inputValue()||await root.getByRole('link').count())throw Error('Failed refresh retained private search state');
 await page.unroute('**/api/office',fail);
 await page.locator('#inbox').click();await query.fill('head-chef');
 await root.getByRole('link',{name:'office/head-chef',exact:true}).waitFor();
 await page.locator('#owner-key').fill('');
 return 'Pagination, query reset, failed refresh clearing and recovery passed.';
}
