// Playwright. Open a fresh disposable loopback Office, never production.
async page=>{
 const target=new URL(page.url());
 if(target.protocol!=='http:'||target.hostname!=='127.0.0.1'||!target.port||target.port==='8766')
  throw Error('Open the disposable Office first.');
 const p=await page.context().newPage();
 const owner={'X-Office-Owner':'disposable-browser-owner'};
 try{
  await p.setViewportSize({width:390,height:844});
  await p.goto(target.origin+'/office.html');
  await p.locator('#office-key').fill(owner['X-Office-Owner']);
  await p.locator('#office-open').click();
  const form=p.locator('#work-commission');
  await form.getByLabel('Work template').selectOption('marketing-draft');
  await form.getByLabel('Campaign name',{exact:true}).fill('Synthetic brand review');
  await form.getByLabel('Approved audience',{exact:true}).fill('Internal reviewers');
  await form.getByLabel('Approved claim',{exact:true}).fill('Draft feedback stays inside the review room.');
  const field=form.getByLabel('Approved call to action (optional)',{exact:true}),action='Mark one unclear label.';
  if(await field.evaluate(e=>e.required))throw Error('Legacy briefs cannot leave the new field blank');
  await field.fill(action);
  await form.getByLabel('Department brief',{exact:true}).fill('Write a short internal reminder.');
  if(await form.evaluate(el=>el.scrollWidth>el.clientWidth+1))throw Error('Marketing form overflows at 390px');
  await form.getByRole('button',{name:'Commission department work'}).click();
  await p.getByRole('heading',{name:'Campaign draft · Worker'}).waitFor();
  const call=(path,body,headers=owner)=>p.evaluate(async ({path,body,headers})=>{
   const response=await fetch(path,{headers:{...headers,'Content-Type':'application/json'},
    ...(body?{method:'POST',body:JSON.stringify(body)}:{})});
   return {status:response.status,data:await response.json()};
  },{path,body,headers});
  const asSeat=async(seat_id)=>({Authorization:'Bearer '+(await call('/api/office',{action:'agent-issue',seat_id})).data.token});
  const [worker,observer,qa]=await Promise.all(['marketing/worker-1','marketing/observer','qa/worker-3'].map(asSeat));
  const inbox=async headers=>(await call('/api/agents/v1/inbox',null,headers)).data.assignments[0];
  const decide=(row,headers,decision,extra={})=>call('/api/agents/v1/decision',{
   id:row.id,revision:row.revision,decision,note:'Compared the exact copy with its approved brief.',...extra
  },headers);
  const claim='Draft feedback stays inside the review room.';
  for(const includesAction of [false,true]){
   const job=await inbox(worker);
   if(job.source.approved_action!==action)throw Error('The saved order is missing its approved action');
   const submitted=await decide(job,worker,'advance',{artifact:{
    audience:'Internal reviewers',claim,copy:claim+(includesAction?' '+action:''),verify:'Does it say '+action}});
   const version=submitted.data.artifact.version;
   await decide(await inbox(observer),observer,'advance',{artifact_version:version});
   const current=await inbox(qa),review=await decide(current,qa,'advance',{artifact_version:version});
   if(!includesAction){
    if(review.status!==400||!review.data.error.includes('Copy contains approved action'))
     throw Error('QA advanced copy with no approved action');
    await decide(current,qa,'return',{artifact_version:version});
   }else if(review.data.status!=='Section CEO'||review.data.qa_review.checks['Copy contains approved action']!==true)
    throw Error('Corrected copy did not clear exact-version QA');
  }
  // The Office is a separate window; explicitly reload its cards after
  // another seat made the decision, instead of assuming auto-refresh.
  await p.reload();
  await p.locator('#office-key').fill(owner['X-Office-Owner']);
  await p.locator('#office-open').click();
  await p.getByRole('heading',{name:'Campaign draft · Section CEO'}).waitFor({timeout:8000});
  await p.getByText('Copy contains approved action: matched source',{exact:true}).waitFor();
  return '390px commissioning saved the approved action; QA rejected omission and forwarded only the corrected version.';
 }finally{await p.close()}
}
