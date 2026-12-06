// Playwright. Open the seeded disposable Owner Walkthrough before running.
async page=>{
 const target=new URL(page.url());
 if(target.protocol!=='http:'||target.hostname!=='127.0.0.1'||!target.port||target.port==='8766')
  throw Error('Open the disposable loopback Owner Walkthrough, not the live office.');
 const p=await page.context().newPage(),errors=[];
 p.on('pageerror',err=>errors.push(err.message));
 try{
  for(const width of [1440,1024,768,390,375]){
   await p.setViewportSize({width,height:900});
   await p.goto(target.origin+'/');
   const desk=p.locator('#owner-decisions'),tower=p.locator('.lobby-architecture');
   await tower.waitFor();
   if(!await p.evaluate(()=>Boolean(document.getElementById('owner-decisions')
        .compareDocumentPosition(document.querySelector('.lobby-architecture'))&Node.DOCUMENT_POSITION_FOLLOWING)))
    throw Error('Owner desk must precede tower in assistive-technology order');
   const field=await p.locator('#owner-key').boundingBox();
   if(!field||field.y+field.height>900)throw Error('Owner unlock is below the first viewport at '+width);
   const a=await desk.boundingBox(),b=await tower.boundingBox();
   if(width>=1024?!(a.width>b.width&&a.x<b.x):!(a.y<b.y))
    throw Error('Wrong visual order at '+width);
   if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Horizontal overflow at '+width);
   await p.locator('.lobby-main-action').focus();
   await p.keyboard.press('Enter');
   if(!await p.locator('#owner-key').evaluate(el=>document.activeElement===el))
    throw Error('Primary link must set focus on the Owner unlock field');
  }
  await p.setViewportSize({width:1440,height:900});
  await p.locator('#owner-key').fill('disposable-browser-owner');
  await p.locator('#owner-key').press('Enter');
  await p.getByRole('region',{name:'Needs your decision'}).getByText(/Review Head-Chef recommendation/).waitFor();
  const scheduled=p.getByRole('region',{name:'Scheduled work'});
  await scheduled.getByText('Waiting for start time',{exact:true}).waitFor();
  const contrast=await scheduled.locator('.owner-work-card').first().evaluate(card=>{
   const luminance=color=>color.match(/\d+/g).slice(0,3).map(Number).map(n=>{
    const c=n/255;return c<=.04045?c/12.92:((c+.055)/1.055)**2.4;
   }).reduce((sum,c,i)=>sum+c*[.2126,.7152,.0722][i],0);
   const bg=luminance(getComputedStyle(card).backgroundColor);
   return Math.min(...[...card.querySelectorAll('a,small,p')].map(el=>{
    const fg=luminance(getComputedStyle(el).color);
    return (Math.max(fg,bg)+.05)/(Math.min(fg,bg)+.05);
   }));
  });
  if(contrast<4.5)throw Error('Scheduled work card has insufficient text contrast: '+contrast);
  if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Unlocked dashboard overflows');
  if(errors.length)throw Error(errors.join('; '));
  return 'Owner desk leads at five widths; keyboard unlock, review, schedule and scheduled-card contrast passed.';
 }finally{await p.close()}
}
