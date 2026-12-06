// Playwright. Run against a fresh disposable office on 127.0.0.1:8767.
async page=>{
 const base='http://127.0.0.1:8767', errors=[], owner={'X-Office-Owner':'disposable-browser-owner'};
 const commissions=[];
 await page.route('**/api/office',async route=>{
  if(route.request().method()==='POST'){
   const body=route.request().postDataJSON();
   if(body.action==='roadmap-commission')commissions.push(body);
  }
  await route.continue();
 });
 page.setDefaultTimeout(7500);
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base+'/');
 const call=(path,body,headers=owner)=>page.evaluate(async ({path,body,headers})=>{
  const opts={headers:{...headers}};
  if(body){opts.method='POST';opts.headers['Content-Type']='application/json';opts.body=JSON.stringify(body)}
  const response=await fetch(path,opts), data=await response.json();
  if(!response.ok)throw Error(data.error);
  return data;
 },{path,body,headers});
 const admin=(action,data={})=>call('/api/office',{action,...data});
 const keys={};
 for(const seat_id of ['design/worker-1','design/observer','design/ceo','qa/worker-3','qa/ceo',
  'research/worker-2','research/observer','research/ceo','operations/worker-4','operations/ceo','office/head-chef']){
  keys[seat_id]=(await admin('agent-issue',{seat_id})).token;
 }
 const auth=seat=>({Authorization:'Bearer '+keys[seat]});
 const inbox=async seat=>(await call('/api/agents/v1/inbox',null,auth(seat))).assignments;
 const turn=async (seat,id,fields={})=>{
  const t=(await inbox(seat)).find(x=>x.id===id);
  if(!t)throw Error(seat+' cannot see '+id);
  return call('/api/agents/v1/decision',{id,revision:t.revision,decision:'advance',note:'Checked approved facts.',
   artifact_version:t.artifact?.version,...fields},auth(seat));
 };
 const lookup=async id=>(await call('/api/office')).runs.find(run=>run.id===id);
 const move=async (id,fields={})=>{
  const x=await lookup(id);
  return admin('tower-next',{id,revision:x.revision,stage:x.status,note:'Record local decision.',...fields});
 };
 const p=await admin('profile-start',{design_seat:1,qa_seat:3,name:'Nova',profile_role:'Design specialist',
  brief:'Draft a pilot profile.',council:{question:'Agree the two steps for the intake pilot.',
  departments:['Design','QA','Research','Operations']}});
 await turn('design/worker-1',p.id,{artifact:{name:'Nova',role:'Design specialist',summary:'Drafts interfaces.',next_step:'Compare with the brief.'}});
 for(const seat of ['design/observer','qa/worker-3','design/ceo'])await turn(seat,p.id);
 for(const seat of ['design/ceo','qa/ceo','research/ceo','operations/ceo'])await turn(seat,p.id,{decision:'endorse'});
 await move(p.id);

 const head=await page.context().newPage();
 head.setDefaultTimeout(7500);
 head.on('pageerror',e=>errors.push(e.message));
 try{
  await head.goto(base+'/seat-desk.html');
  await head.getByLabel('Seat key').fill(keys['office/head-chef']);
  await head.getByRole('button',{name:'Open seat'}).click();
  await head.getByLabel('Decision note').fill('Review the source before drafting the operating procedure.');
  await head.getByRole('button',{name:'Add roadmap item'}).click();
  const rows=head.locator('.council-editor-row');
  for(const [i,[department,title,check]] of [
   ['Research','Review the intake note','The excerpt must occur in the approved note.'],
   ['Operations','Draft the intake procedure','The trigger and failure path must match.']
  ].entries()){
   const row=rows.nth(i);
   await row.getByLabel('Department').selectOption(department);
   await row.getByLabel('Roadmap title').fill(title);
   await row.getByLabel('Acceptance check').fill(check);
  }
  await rows.nth(1).getByRole('checkbox',{name:/Research.*Review the intake note/}).check({timeout:4000});
  await head.getByRole('button',{name:'Send recommendation to Owner'}).click();
  await head.getByText('Sent to Owner review.').waitFor();
 } finally {await head.close()}

 await page.locator('#owner-key').fill('disposable-browser-owner');
 await page.getByRole('button',{name:'Refresh my inbox'}).click();
 await page.getByRole('region',{name:'Needs your decision'}).getByText(/Review Head-Chef recommendation/).waitFor();
 await move(p.id);
 const portfolio=page.getByRole('region',{name:'Accepted roadmap'});
 const refresh=async()=>{await page.getByRole('button',{name:'Refresh my inbox'}).click();await portfolio.waitFor()};
 const card=title=>portfolio.locator('article').filter({has:page.getByRole('link',{name:title,exact:true})});
 await refresh();
 const intake=card('Draft the intake procedure'), research=card('Review the intake note');
 await intake.getByText(/Research.*Review the intake note/).first().waitFor();
 await page.setViewportSize({width:375,height:812});
 await intake.getByRole('button',{name:'Commission follow-up'}).press('Enter');
 const setup=page.getByRole('dialog',{name:'Commission follow-up'});
 if(await setup.evaluate(e=>e.scrollWidth>e.clientWidth+1))throw Error('Commission form overflows at 375px');
 await page.keyboard.press('Escape');
 await setup.waitFor({state:'hidden'});
 await intake.getByRole('button',{name:'Commission follow-up'}).press('Enter');
 await setup.getByLabel('Worker seat',{exact:true}).fill('4');
 await setup.getByLabel('QA worker seat',{exact:true}).fill('3');
 await setup.getByLabel('Due date (optional)',{exact:true}).fill('2000-01-01');
 await setup.getByLabel('Work brief').fill('Draft the approved internal intake procedure.');
 await setup.getByLabel('Approved trigger').fill('When a brief is received');
 await setup.getByLabel('Approved failure route').fill('Escalate to Owner on failure.');
 await page.evaluate(()=>{document.querySelector('#owner-key').value='invalid-owner-key'});
 await setup.getByRole('button',{name:'Create local work order'}).click();
 await setup.getByText('Local owner key required').waitFor();
 if(await setup.getByRole('button',{name:'Recover original receipt'}).isVisible())
  throw Error('A definitive Owner 403 was treated as an uncertain commission');
 await page.evaluate(()=>{document.querySelector('#owner-key').value='disposable-browser-owner'});
 let lost=0;
 let reached,release;
 const committed=new Promise(resolve=>reached=resolve),held=new Promise(resolve=>release=resolve);
 const lose=async route=>{
  if(route.request().method()==='POST'&&route.request().postDataJSON().action==='roadmap-commission'){
   lost++;commissions.push(route.request().postDataJSON());await route.fetch();reached();await held;
   await route.abort('connectionfailed');
  }else await route.continue();
 };
 await page.route('**/api/office',lose);
 await setup.getByRole('button',{name:'Create local work order'}).click();
 await committed;
 await setup.getByRole('button',{name:'Lock desk and keep recovery'}).click();
 await setup.waitFor({state:'hidden'});
 release();
 await page.locator('#owner-key').fill('disposable-browser-owner');
 await refresh();
 await setup.getByText(/outcome.*unknown/i).waitFor();
 if(lost!==1)throw Error('Ambiguous commission automatically retried');
 if(!await setup.getByRole('button',{name:'Create local work order'}).isDisabled())
  throw Error('Ambiguous commission left a fresh submission enabled');
 await page.unroute('**/api/office',lose);
 const recover=setup.getByRole('button',{name:'Recover original receipt'});
 await recover.click();
 await intake.getByText('Waiting for prerequisites',{exact:true}).waitFor();
 await intake.getByText('Overdue · 2000-01-01',{exact:true}).waitFor();
 if((await inbox('operations/worker-4')).length)throw Error('Waiting work reached a worker');

 await research.getByRole('button',{name:'Commission follow-up'}).click();
 await setup.getByLabel('Worker seat',{exact:true}).fill('2');
 await setup.getByLabel('QA worker seat',{exact:true}).fill('3');
 await setup.getByLabel('Work brief').fill('Draft a table with one approved source.');
 await setup.getByLabel('Approved source title').fill('Pilot note');
 await setup.getByLabel('Source date').fill('2026-01-15');
 await setup.getByLabel('Approved source excerpt').fill('The pilot includes two review steps.');
 await setup.getByRole('button',{name:'Create local work order'}).click();
 await research.getByRole('link',{name:'Open linked work'}).waitFor();
 if(commissions.length!==4||commissions[1].request_id!==commissions[2].request_id||
   commissions[3].request_id===commissions[1].request_id||
   commissions.some(x=>!/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/.test(x.request_id||'')))
  throw Error('Commission recovery did not reuse the original replay ID: '+JSON.stringify(commissions.map(x=>x.request_id)));
 const [r]=await inbox('research/worker-2');
 if(!r)throw Error('Research order was not queued');
 await turn('research/worker-2',r.id,{artifact:{source_title:'Pilot note',source_date:'2026-01-15',
  excerpt:'The pilot includes two review steps.',claim:'There are two review steps.',limitation:'One pilot only.'}});
 for(const seat of ['research/observer','qa/worker-3','research/ceo'])await turn(seat,r.id);
 await move(r.id);
 await turn('office/head-chef',r.id);
 await refresh();
 await page.getByRole('region',{name:'Needs your decision'}).getByText(/Review roadmap deliverable/).waitFor();
 const waiting=page.getByRole('region',{name:'Waiting for prerequisites',exact:true});
 await waiting.getByRole('link',{name:'Draft the intake procedure'}).waitFor();
 if(await page.getByRole('region',{name:'Needs your decision'}).getByText('Draft the intake procedure').count())
  throw Error('Held work was shown as an Owner decision');
 await intake.getByText('Operations worker 4',{exact:true}).waitFor();
 const v1=(await lookup(r.id)).artifact_versions[0].version;
 await intake.getByText(new RegExp('Research worker 2.*'+v1.slice(0,12)+'.*not accepted')).waitFor();
 const dossierPath=await research.getByRole('link',{name:'Open linked work'}).getAttribute('href');
 const route=new URL(dossierPath,base);
 if(route.searchParams.get('floor')!=='3'||route.searchParams.get('seat')!=='2')
  throw Error('Linked work does not target the actual Research floor and worker');
 const office=await page.context().newPage();
 office.setDefaultTimeout(7500);
 office.on('pageerror',e=>errors.push(e.message));
 try{
  await office.goto(base+dossierPath);
  await office.locator('#dept').getByText('Research',{exact:true}).waitFor();
  await office.locator('#seats button[aria-pressed=true]').getByText('Worker 2',{exact:true}).waitFor();
  await office.getByLabel('Private launch key').fill('disposable-browser-owner');
  await office.getByRole('button',{name:'Open office',exact:true}).click();
  const dossier=office.locator('#run-'+r.id);
  await dossier.getByRole('heading',{name:'Research source table · Owner review'}).waitFor();
  const accept=dossier.getByRole('button',{name:'Accept linked work'});
  const check=dossier.getByLabel(/I verified the acceptance check on artifact v1/);
  if(!await accept.isDisabled())throw Error('Review can close without confirming acceptance');
  await dossier.getByLabel('Owner decision note').fill('The claim must say it applies to this pilot only.');
  await dossier.getByLabel('Revised acceptance check').fill('Keep the claim limited to this pilot.');
  await dossier.getByRole('button',{name:'Return to Research'}).click();
  await dossier.getByRole('heading',{name:'Research source table · Worker'}).waitFor();
  const updated=(await inbox('research/worker-2'))[0];
  if(updated.roadmap_link.acceptance!=='Keep the claim limited to this pilot.')throw Error('Revised check did not reach the worker');
  if((await inbox('operations/worker-4')).length)throw Error('Returned prerequisite released Operations');
  await turn('research/worker-2',r.id,{artifact:{source_title:'Pilot note',source_date:'2026-01-15',
   excerpt:'The pilot includes two review steps.',claim:'This pilot has two review steps.',limitation:'Not a general policy.'}});
  for(const seat of ['research/observer','qa/worker-3','research/ceo'])await turn(seat,r.id);
  await move(r.id);await turn('office/head-chef',r.id);
  await office.getByRole('button',{name:'Refresh work ledger'}).click();
  await dossier.getByRole('heading',{name:'Research source table · Owner review'}).waitFor();
  const newCheck=dossier.getByLabel(/I verified the acceptance check on artifact v2/);
  await newCheck.check();
  await dossier.getByLabel('Artifact version').selectOption('1');
  if(!await accept.isDisabled())throw Error('An older artifact is displayed but acceptance is enabled');
  await dossier.getByLabel('Artifact version').selectOption('2');
  if(!await accept.isDisabled())throw Error('Version changes must clear the confirmation');
  await newCheck.check();
  await dossier.getByLabel('Owner decision note').fill('Version 2 meets the revised condition.');
  await accept.click();
  await dossier.getByRole('heading',{name:'Research source table · Closed'}).waitFor();
 }finally{await office.close()}
 await refresh();
 await intake.getByText('Commissioned',{exact:true}).waitFor();
 const [released]=await inbox('operations/worker-4');
 const v2=(await lookup(r.id)).artifact_versions[1].version;
 if(released?.roadmap_link.dependencies[0].accepted_version!==v2||released.execution)
  throw Error('Released order was not pinned to v2 or started automatically');
 await intake.getByText(new RegExp('Accepted artifact v2.*'+v2.slice(0,12))).waitFor();
 for(const width of [1440,768,390,375]){
  await page.setViewportSize({width,height:900});
  if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Roadmap overflows at '+width);
 }
 if(errors.length)throw Error(errors.join('; '));
 return 'Head-Chef dependency → Owner commission → blocked worker → returned v1 → accepted v2 → version-linked queued successor, with no automatic model launch';
}
