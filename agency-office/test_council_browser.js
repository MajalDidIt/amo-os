// Playwright. Requires a fresh disposable listener on 127.0.0.1:8767.
async page => {
  const base='http://127.0.0.1:8767', errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base+'/office.html');
  if(!(await page.locator('#commission-council').count()))throw Error('Council commission controls missing');
  const ownerHeader={'X-Office-Owner':'disposable-browser-owner'};
  const post=(path,body,headers=ownerHeader)=>page.evaluate(async ({path,body,headers})=>{
    const r=await fetch(path,{method:'POST',headers:{...headers,'Content-Type':'application/json'},body:JSON.stringify(body)});
    const d=await r.json();if(!r.ok)throw Error(d.error);return d;
  },{path,body,headers});
  const issued={};
  for(const seat_id of ['design/worker-1','design/observer','qa/worker-3','design/ceo','qa/ceo','office/head-chef']){
    issued[seat_id]=(await post('/api/office',{action:'agent-issue',seat_id})).token;
  }
  await page.getByLabel('Private launch key').fill('disposable-browser-owner');
  await page.getByRole('button',{name:'Open office',exact:true}).click();
  const form=page.locator('#profile-commission');
  await form.getByLabel('Invite department CEOs').check();
  await form.getByLabel('Council question').fill('Should Nova pilot the new internal profile?');
  await form.getByLabel('Profile name').fill('Nova');
  await form.getByLabel('Approved role').fill('Design specialist');
  await form.getByLabel('Brief').fill('Create a coworker profile using only the supplied facts.');
  await form.getByRole('button',{name:'Commission profile'}).click();
  await page.getByRole('heading',{name:'Coworker profile · Worker'}).waitFor();
  const assign=async (seat, extra)=>{
    const headers={Authorization:'Bearer '+issued[seat]};
    const t=await page.evaluate(async h=>(await (await fetch('/api/agents/v1/inbox',{headers:h})).json()).assignments[0],headers);
    return post('/api/agents/v1/decision',{id:t.id,revision:t.revision,decision:'advance',
      note:'Checked the profile against the approved brief.',artifact_version:t.artifact?.version,...extra},headers);
  };
  await assign('design/worker-1',{artifact:{name:'Nova',role:'Design specialist',summary:'Drafts interfaces.',next_step:'Submit a brief to QA.'}});
  await assign('design/observer');
  await assign('qa/worker-3');
  await assign('design/ceo',{note:'Propose a Design pilot.'});
  const desk=await page.context().newPage();
  desk.on('pageerror',e=>errors.push(e.message));
  async function login(seat){
    await desk.goto(base+'/seat-desk.html');
    await desk.getByLabel('Seat key').fill(issued[seat]);
    await desk.getByRole('button',{name:'Open seat'}).click();
    await desk.getByRole('heading',{name:'Coworker profile'}).waitFor();
  }
  await login('design/ceo');
  await desk.getByText('Should Nova pilot the new internal profile?',{exact:true}).waitFor();
  await desk.getByLabel('Decision note').fill('I endorse a limited pilot.');
  await desk.getByRole('button',{name:'Endorse',exact:true}).click();
  await desk.getByText('Council contribution recorded.').waitFor();
  await login('qa/ceo');
  await desk.getByText('I endorse a limited pilot.',{exact:true}).waitFor();
  await desk.getByLabel('Decision note').fill('The pilot needs a separate review checkpoint.');
  await desk.getByRole('button',{name:'Record dissent'}).click();
  await desk.getByText('Council contribution recorded.').waitFor();
  await page.getByRole('button',{name:'Refresh work ledger'}).click();
  const dossier=page.locator('.work-dossier');
  await dossier.getByRole('heading',{name:'Coworker profile · Consultant Room'}).waitFor();
  await dossier.getByLabel('Owner decision note').fill('Forward the checkpoint concern with the minutes.');
  await dossier.getByLabel('Acknowledge dissent and evidence requests').check();
  await dossier.getByRole('button',{name:'Record council minutes'}).click();
  await dossier.getByRole('heading',{name:'Coworker profile · Head-Chef Engine'}).waitFor();
  await login('office/head-chef');
  await desk.getByText('The pilot needs a separate review checkpoint.',{exact:true}).waitFor();
  await desk.getByLabel('Decision note').fill('Recommend one pilot with an independent checkpoint.');
  await desk.getByLabel('Roadmap title', {exact:true}).fill('Run the internal pilot');
  await desk.getByLabel('Acceptance check', {exact:true}).fill('QA approves a new profile against the source facts.');
  await desk.getByRole('button',{name:'Send recommendation to Owner'}).click();
  await desk.getByText('Sent to Owner review.').waitFor();
  await page.getByRole('button',{name:'Refresh work ledger'}).click();
  await dossier.getByText('Run the internal pilot',{exact:true}).waitFor();
  await dossier.getByLabel('Owner decision note').fill('Accepted as local planning, not execution.');
  await dossier.getByRole('button',{name:'Accept roadmap and close'}).click();
  await dossier.getByRole('heading',{name:'Coworker profile · Closed'}).waitFor();
  await dossier.getByText('Planned',{exact:true}).waitFor();
  await desk.goto(base+'/');
  await desk.locator('#owner-key').fill('disposable-browser-owner');
  await desk.locator('#inbox').click();
  const portfolio=desk.getByRole('region',{name:'Accepted roadmap'});
  await portfolio.getByRole('link',{name:'Run the internal pilot'}).waitFor({timeout:3000});
  await portfolio.getByText('QA approves a new profile against the source facts.',{exact:true}).waitFor();
  await desk.locator('#owner-key').fill('different');
  if(await portfolio.getByRole('link').count())throw Error('Changing the launch key retained the roadmap');
  await desk.close();
  if(errors.length)throw Error(errors.join('; '));
  return 'Two CEO seats recorded positions; Owner retained dissent; Head-Chef proposed; Owner accepted a planned item.';
}
