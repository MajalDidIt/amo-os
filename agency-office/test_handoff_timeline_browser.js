// Fresh disposable fixture only. Tests the actual dossier and stored receipts.
async page=>{
 const errors=[];const listener=e=>errors.push(e.message);page.on('pageerror',listener);
 try{
  await page.goto('http://127.0.0.1:8767/office.html');
  const {uid,version}=await page.evaluate(async()=>{
   async function owner(data){const r=await fetch('/api/office',{method:'POST',headers:{'X-Office-Owner':'disposable-browser-owner','Content-Type':'application/json'},body:JSON.stringify(data)});if(!r.ok)throw Error((await r.json()).error);return r.json()}
   const run=await owner({action:'profile-start',design_seat:2,qa_seat:3,name:'Nima',profile_role:'Designer',brief:'Prepare the onboarding profile.'});
   const {token}=await owner({action:'agent-issue',seat_id:'design/worker-2'});
   const r=await fetch('/api/agents/v1/decision',{method:'POST',headers:{Authorization:'Bearer '+token,'Content-Type':'application/json'},body:JSON.stringify({id:run.id,revision:0,decision:'advance',note:'Ready for independent review.',artifact:{name:'Nima',role:'Designer',summary:'راهنمای همکار جدید',next_step:'Ask QA to check the approved facts.'}})});if(!r.ok)throw Error((await r.json()).error);
   const built=await r.json();
   await owner({action:'stop',id:run.id,note:'Pause this rehearsal after the recorded handoff.'});return {uid:run.id,version:built.artifact.version};
  });
  await page.locator('#office-key').fill('disposable-browser-owner');await page.locator('#office-open').click();
  const dossier=page.locator('#run-'+uid),timeline=dossier.locator('.handoff-timeline');
  await timeline.locator('summary').waitFor({timeout:2000});
  await timeline.locator('summary').press('Enter');
  await timeline.getByText('design/worker-2',{exact:true}).waitFor();
  await timeline.getByText('Worker → Observer',{exact:true}).waitFor();
  await timeline.getByText('Observer → Stopped',{exact:true}).waitFor();
  if(await timeline.locator('li').count()!==3)throw Error('Timeline omitted or duplicated a recorded event');
  const times=await timeline.locator('time').evaluateAll(a=>a.map(e=>({at:e.dateTime,text:e.textContent})));
  if(times.length!==3||times.some(t=>!t.at||!t.text.endsWith('UTC')))throw Error('Absolute UTC timestamps missing');
  const ages=await timeline.locator('.handoff-event-time>span').allTextContents();
  if(ages.length!==3||ages.some(t=>!/^(Less than a minute|\d+ (minute|hour|day)s?) ago$/.test(t)))throw Error('Relative ages not rendered beside recorded times');
  if(await timeline.getByText('Artifact v1 · '+version.slice(0,12),{exact:true}).count()!==2)throw Error('Submitted artifact identity missing from handoff or Stop');
  if(await timeline.getByText('Time not recorded',{exact:true}).count())throw Error('New handoffs lost timestamps');
  await page.setViewportSize({width:390,height:850});
  if(await timeline.evaluate(e=>e.scrollWidth>e.clientWidth+1))throw Error('Timeline overflows at 390px');
  // Pure historical data rendered by the same shipped component: never persisted.
  await page.evaluate(async()=>{
   const {handoffTimeline}=await import('/handoff-timeline.js');
   const old={trail:Array.from({length:11},(_,i)=>'Historical note '+(i+1))};
   const root=handoffTimeline(old);root.id='historical-render-check';document.body.append(root);
  });
  const old=page.locator('#historical-render-check');await old.locator('summary').click();
  if(await old.locator('li').count()!==8||await old.locator('time').count())throw Error('Old undated entries gained dates or ignored pagination');
  await old.getByRole('button',{name:'Show earlier records'}).press('Enter');
  if(await old.locator('li').count()!==11)throw Error('Earlier records not revealed');
  if(!await old.locator('li').first().evaluate(e=>e===document.activeElement))throw Error('Keyboard focus not moved to revealed record');
  await old.evaluate(e=>e.remove());await page.locator('#office-key').fill('');
  if(await page.locator('#office-runs').textContent())throw Error('Lock retained timeline data');
  if(errors.length)throw Error(errors.join('; '));
  return 'Stored worker/Stop events, actor, relative/UTC time, keyboard expansion, old unknown dates, mobile and lock passed.';
 }finally{page.off('pageerror',listener)}
}
