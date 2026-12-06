// Playwright. Run against a disposable office on 127.0.0.1:8767.
async page=>{
 const base='http://127.0.0.1:8767', errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'/');
 await page.getByRole('heading',{name:/Owner entrance/}).waitFor();
 await page.getByRole('button',{name:/Enter the 3D office/}).waitFor();
 for(const width of [1440,390,375]){
  await page.setViewportSize({width,height:900});
  if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Lobby overflows at '+width);
 }
 await page.getByRole('link',{name:'Workbench',exact:true}).click();
 if(!await page.locator('#workbench').evaluate(e=>e.open))throw Error('Workbench is not accessible');
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.locator('#owner-key').press('Enter');
 await page.getByText('No outstanding decisions or mentions.',{exact:true}).waitFor();
 await page.goto(base+'/office.html');
 await page.setViewportSize({width:1440,height:900});
 if(await page.locator('#directory button').count()!==20)throw Error('Incorrect floor count');
 const specialties=new Set(), landmarks=new Set();
 for(const button of await page.locator('#directory button').all()){
  await button.click();
  specialties.add(await page.locator('#floor-specialty').innerText());
  landmarks.add(await page.locator('#floor-landmark').innerText({timeout:2000}));
 }
 if(specialties.size!==20)throw Error('Floors do not have individual room designations');
 if(landmarks.size!==20||landmarks.has(''))throw Error('Each floor needs a distinct landmark');
 await page.locator('#directory').getByRole('button',{name:/^01.*Design/}).click();
 await page.getByText('MATERIAL STUDIO',{exact:true}).waitFor();
 if(await page.locator('#seats button').count()!==12)throw Error('Incorrect worker count');
 await page.locator('#seats').getByRole('button',{name:'Worker 1',exact:true}).click();
 await page.getByRole('button',{name:'Focus avatar'}).click();
 await page.locator('#level').getByText('Worker 1',{exact:true}).waitFor();
 await page.getByText('DESIGN / W01',{exact:true}).waitFor();
 const first=await page.locator('#scene').screenshot();
 await page.locator('#seats').getByRole('button',{name:'Worker 2',exact:true}).click();
 await page.locator('#level').getByText('Worker 2',{exact:true}).waitFor();
 await page.getByText('DESIGN / W02',{exact:true}).waitFor();
 const second=await page.locator('#scene').screenshot();
 if(first.equals(second))throw Error('Avatar portraits are indistinguishable');
 await page.locator('#directory').getByRole('button',{name:/^02.*QA/}).click();
 await page.getByText('VERIFICATION LAB',{exact:true}).waitFor();
 await page.locator('#directory').getByRole('button',{name:/^01.*Design/}).click();
 await page.locator('#seats').getByRole('button',{name:'Worker 1',exact:true}).click();
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.getByRole('button',{name:'Open office',exact:true}).click();
 await page.getByRole('button',{name:'Configure seat',exact:true}).click();
 const dialog=page.getByRole('dialog',{name:/design\/worker-1/});
 await dialog.getByLabel('Worker display name').fill('Nima');
 await dialog.getByLabel('Worker instructions').fill('Start with an artifact and its acceptance check.');
 await dialog.getByLabel('Search skills').fill('graphify');
 await dialog.locator('[data-picker=skills] input[type=checkbox]').first().check();
 await dialog.getByLabel('Search plugins').fill('gmail');
 await dialog.locator('[data-picker=plugins] input[type=checkbox]').first().check();
 await dialog.getByRole('button',{name:'Save seat setup'}).click();
 await dialog.getByText('Saved · revision 1.',{exact:true}).waitFor();
 await dialog.getByRole('button',{name:'Close',exact:true}).click();
 await page.getByRole('button',{name:'Configure seat',exact:true}).click();
 await dialog.getByText('Seat setup revision 1.',{exact:true}).waitFor();
 if((await dialog.getByLabel('Worker display name').inputValue())!=='Nima')throw Error('Setup did not persist');
 if(errors.length)throw Error(errors.join('; '));
 return 'Lobby desktop/mobile, keyboard unlock, styled floors, different 3D portraits and persistent seat setup passed';
}
