async page=>{
 const base=new URL(page.url()).origin;
 if(!base.startsWith('http://127.0.0.1:')||base.endsWith(':8766'))throw Error('Disposable fixture required');
 await page.goto(base+'/office.html?floor=20');
 await page.getByLabel('Private launch key').fill('disposable-browser-owner');
 await page.getByRole('button',{name:'Open office',exact:true}).click();
 for(const [name,id] of [['Delivery','delivery'],['Growth','growth'],['Operations','operations']]){
  await page.getByRole('button',{name:name+' portfolio manager',exact:true}).click();
  await page.locator('#seat-access code').filter({hasText:'office/portfolio-'+id}).waitFor();
  const actual=await page.locator('#seat-access code').innerText();
  if(actual!=='office/portfolio-'+id)throw Error('Wrong seat setup target: '+actual);
 }
 await page.getByRole('button',{name:'Head-Chef Engine',exact:true}).click();
 await page.locator('#seat-access code').filter({hasText:'office/head-chef'}).waitFor();
 return 'All three 3D manager selections target their exact unique IDs; Head Chef remains separate. No keys issued by this test.';
}
