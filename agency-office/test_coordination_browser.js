// Run only on a fresh disposable loopback fixture, never port 8766.
async page=>{
 const base=new URL(page.url()).origin;
 if(!base.startsWith('http://127.0.0.1:')||base.endsWith(':8766'))throw Error('Disposable fixture required');
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'/office.html');
 const post=body=>page.evaluate(async body=>{
  const r=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},body:JSON.stringify(body)});
  const d=await r.json();if(!r.ok)throw Error(d.error);return d;
 },body);
 const source=await post({action:'tower-start',section:'Design',seat:1,brief:'Synthetic manager browser check'});
 // Disposable credentials only, destroyed with this fixture's temporary ledger.
 const key=(await post({action:'agent-issue',seat_id:'office/portfolio-delivery'})).token;
 await page.getByLabel('Private launch key').fill('disposable-browser-owner');
 await page.getByRole('button',{name:'Open office',exact:true}).click();
 const panel=page.getByRole('region',{name:'Portfolio coordination',exact:true});
 await panel.getByLabel('Source assignment').selectOption(source.id);
 await panel.getByLabel('Web Dev',{exact:true}).check();
 await panel.getByLabel('Coordination risk').selectOption('medium');
 await panel.getByLabel('Coordination evidence').fill('Shared component contract needs agreement.');
 await panel.getByLabel('Proposed options').fill('Pin the interface before drafting.');
 await panel.getByRole('button',{name:'Route coordination',exact:true}).click();
 await panel.getByRole('heading',{name:'office/portfolio-delivery · Coordination',exact:true}).waitFor();
 const manager=await page.context().newPage();
 try{
  await manager.goto(base+'/seat-desk.html');
  await manager.getByLabel('Seat key').fill(key);
  await manager.getByRole('button',{name:'Open seat',exact:true}).click();
  await manager.getByLabel('Coordinator recommendation').fill('Use a pinned component contract.');
  await manager.getByRole('button',{name:'Send recommendation to Owner'}).click();
  await manager.getByText('Recommendation sent; no action executed.',{exact:true}).waitFor();
  await page.getByRole('button',{name:'Refresh work ledger',exact:true}).click();
  await panel.getByRole('heading',{name:'office/portfolio-delivery · Owner review',exact:true}).waitFor();
  await panel.getByLabel('Owner coordination note').fill('Accepted for planning, not execution.');
  await panel.getByRole('button',{name:'Record planning decision'}).click();
  await panel.getByRole('heading',{name:'office/portfolio-delivery · Resolved',exact:true}).waitFor();
  const next=await post({action:'coordination-open',source_id:source.id,source_revision:0,
   departments:['Design','Web Dev'],risk:'medium',evidence:'Second synthetic dependency.',options:'Review before proceeding.'});
  await manager.getByRole('button',{name:'Refresh inbox',exact:true}).click();
  await manager.getByLabel('Coordinator recommendation').fill('This late reply must not commit.');
  await post({action:'stop',id:source.id,note:'Owner stopped source during coordination.'});
  await manager.getByRole('button',{name:'Send recommendation to Owner'}).click();
  await manager.getByText('Coordination source changed, stopped, or paused.',{exact:true}).waitFor();
  await manager.getByRole('button',{name:'Refresh inbox',exact:true}).click();
  await manager.getByLabel('Coordinator recommendation').waitFor({state:'detached'});
  const receipt=await page.evaluate(async()=>await(await fetch('/api/office',{headers:{'X-Office-Owner':'disposable-browser-owner'}})).json());
  const held=receipt.coordination_cases.find(c=>c.id===next.id);
  if(held.recommendation||held.revision!==0)throw Error('Late reply changed stopped-source coordination');
  await post({action:'coordination-stop',id:next.id,revision:0,note:'End disposable rehearsal.'});
  const crossSource=await post({action:'tower-start',section:'Design',seat:2,brief:'Synthetic cross-portfolio priorities'});
  await post({action:'coordination-open',source_id:crossSource.id,source_revision:0,
   departments:['Design','Marketing'],risk:'medium',evidence:'Two competing priorities.',options:'Compare evidence before scheduling.'});
  const headKey=(await post({action:'agent-issue',seat_id:'office/head-chef'})).token;
  const growthKey=(await post({action:'agent-issue',seat_id:'office/portfolio-growth'})).token;
  const headCases=await page.evaluate(async key=>(await(await fetch('/api/agents/v1/inbox',{headers:{Authorization:'Bearer '+key}})).json()).coordination_cases,headKey);
  if(headCases.length)throw Error('Head Chef received the case before managers contributed');
  await manager.getByRole('button',{name:'Refresh inbox',exact:true}).click();
  await manager.getByLabel('Coordinator recommendation').fill('Delivery needs the reviewed component contract.');
  await manager.getByRole('button',{name:'Send recommendation to Owner'}).click();
  await manager.getByText('Recommendation sent; no action executed.',{exact:true}).waitFor();
  for(const [credential,note,needsPositions] of [[growthKey,'Growth needs the approved audience evidence.',false],[headKey,'Prioritize the evidence, then the contract.',true]]){
   const desk=await page.context().newPage();
   try{
    await desk.goto(base+'/seat-desk.html');await desk.getByLabel('Seat key').fill(credential);
    await desk.getByRole('button',{name:'Open seat',exact:true}).click();
    if(needsPositions){await desk.getByText('office/portfolio-delivery position: Delivery needs the reviewed component contract.',{exact:true}).waitFor();await desk.getByText('office/portfolio-growth position: Growth needs the approved audience evidence.',{exact:true}).waitFor()}
    await desk.getByLabel('Coordinator recommendation').fill(note);
    await desk.getByRole('button',{name:'Send recommendation to Owner'}).click();
    await desk.getByText('Recommendation sent; no action executed.',{exact:true}).waitFor();
   }finally{await desk.close()}
  }
  await page.getByRole('button',{name:'Refresh work ledger',exact:true}).click();
  await panel.getByRole('heading',{name:'office/head-chef · Owner review',exact:true}).waitFor();
  await panel.getByLabel('Owner coordination note').fill('Accept the sequence for planning only.');
  await panel.getByRole('button',{name:'Record planning decision'}).click();
  await panel.getByRole('heading',{name:'office/head-chef · Resolved',exact:true}).waitFor();
  for(const width of [1440,390,375]){
   await page.setViewportSize({width,height:900});
   if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Overflow at '+width);
  }
  if(errors.length)throw Error(errors.join('; '));
  return 'Same-portfolio handoff, two-manager positions before Head Chef, Owner-only resolutions, stopped-source late-write denial and responsive coordination passed.';
 }finally{await manager.close()}
}
