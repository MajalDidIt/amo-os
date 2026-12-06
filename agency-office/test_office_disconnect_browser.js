// Disposable ledger only. A lost feed must not leave stale decision controls.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 await page.locator('#execution-feed').getByText('No active execution claims',{exact:true}).waitFor();
 const fail=route=>route.abort('connectionfailed');
 await page.route('**/api/office/executions',fail);
 await page.locator('#office-status').getByText(/disconnected.*Reopen/i).waitFor({timeout:6000});
 if(!await page.locator('#office-panel').isHidden())throw Error('Stale decision controls remain active');
 if(await page.locator('#office-runs').textContent())throw Error('Disconnected dossier data retained');
 if(await page.locator('#execution-feed').textContent())throw Error('Stale execution status retained');
 await page.unroute('**/api/office/executions',fail);
 await page.locator('#office-open').click();
 await page.locator('#execution-feed').getByText('No active execution claims',{exact:true}).waitFor();
 if(await page.locator('#office-panel').isHidden())throw Error('Explicit reopen did not recover');
 await page.locator('#office-key').fill('');
 return 'Feed failure clears private work and stale status; explicit reopen recovers without replaying decisions.';
}
