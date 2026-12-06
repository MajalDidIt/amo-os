// Playwright. Run against a disposable office on 127.0.0.1:8767.
async page=>{
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8767/');
 const blueprint=page.locator('#agency-blueprint');
 await blueprint.getByRole('heading',{name:'One building. Clear reporting.'}).waitFor();
 await blueprint.getByText('design/worker-1',{exact:true}).waitFor();
 await page.getByLabel('Choose floor').selectOption({label:'19 · Consultant Room'});
 await blueprint.getByText('design/ceo',{exact:true}).waitFor();
 if(await blueprint.getByText('office/head-chef',{exact:true}).count())throw Error('Floor 19 invented a Head-Chef attendee');
 if(await blueprint.locator('[data-inventory-seat]').count()!==18)throw Error('Council must reuse 18 existing CEOs');
 await page.getByLabel('Choose floor').selectOption({label:'20 · Head-Chef Engine'});
 await blueprint.getByText('office/head-chef',{exact:true}).waitFor();
 if(await blueprint.locator('[data-inventory-seat]').count()!==4)throw Error('Floor 20 must have one head and three distinct portfolio managers');
 const downloadPromise=page.waitForEvent('download');
 await blueprint.getByRole('button',{name:'Download seat inventory'}).click();
 const download=await downloadPromise;
 if(download.suggestedFilename()!=='amo-office-seat-inventory.md')throw Error('Inventory filename is wrong');
 let markdown='';
 for await(const chunk of await download.createReadStream())markdown+=chunk.toString('utf8');
 const ids=[...markdown.matchAll(/^\| `([^`]+)` \|/gm)].map(match=>match[1]);
 if(ids.length!==220||new Set(ids).size!==220)throw Error('Export did not enumerate 220 unique seats');
 if(markdown.includes('amo_agent_')||!markdown.includes('not active AI agents or model-provider keys'))throw Error('Export misrepresents key status');
 for(const width of [1440,390,375]){
  await page.setViewportSize({width,height:900});
  if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Blueprint overflows at '+width);
 }
 if(errors.length)throw Error(errors.join('; '));
 return 'Source-derived roster, meeting identity reuse, 220-ID Markdown export and responsive blueprint passed';
}
