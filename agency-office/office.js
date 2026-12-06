import {renderHistory} from './profile-view.js';
import {officeRequest} from './office-request.js';
import {handoffTimeline} from './handoff-timeline.js';
import {councilView,councilReady,councilHasDissent} from './council-view.js';
import {editor,readFields,artifactPreview} from './department-view.js';
import {executionStrip,ownerControls} from './execution-view.js';
import {linkedReview,roadmapDossier} from './roadmap-view.js';
import {trialDesk} from './trial-desk.js';
import {attachment,reportHistory} from './notebook-view.js';
import {statePanel,markState,clearState} from './office-state.js';
import {ownerCoordination} from './coordination-view.js';
(()=>{
const el=id=>document.getElementById('office-'+id);
let projectLabelsSupported=false;
let accessibilityAuditSupported=false;
let scheduledStartsSupported=false;
async function probeProjectLabels(){
 try{
  const response=await fetch('/api/office/features',{cache:'no-store'});
  const state=response.ok?await response.json():null;
  projectLabelsSupported=state?.project_labels===true;
  accessibilityAuditSupported=state?.accessibility_audit===true;
  scheduledStartsSupported=state?.scheduled_starts===true;
 }catch{projectLabelsSupported=scheduledStartsSupported=false}
 addAccessibilityAuditOption();
 for(const field of document.querySelectorAll('#office-panel input[name=project],#tower-project,#office-project')){
  field.disabled=!projectLabelsSupported;
  if(!projectLabelsSupported)field.value='';
 }
 for(const field of document.querySelectorAll('#office-panel input[name=not_before]')){
  field.disabled=!scheduledStartsSupported;
  if(!scheduledStartsSupported)field.value='';
 }
 document.getElementById('project-feature-status').textContent=projectLabelsSupported?
  'Project labels available · tower filtering does not change approvals or seat access.':
  'Project labels are staged but unavailable in this running server. A controlled restart is required; ordinary unlabelled work remains available.';
}
probeProjectLabels();
const trial=trialDesk(document.getElementById('trial-board'),el('key'));
document.querySelector('#tower-start').onclick=()=>act('tower-start',{section:document.querySelector('#tower-section').value,seat:Number(document.querySelector('#tower-seat').value),project:document.querySelector('#tower-project').value,brief:document.querySelector('#tower-brief').value});
const item=(tag,text)=>{const n=document.createElement(tag);n.textContent=text;return n};
const replayable=new Set(['profile-start','work-start','tower-start','assign','trial-start',
 'stop','tower-next','tower-return','build-profile','test-profile','handoff','close',
 'mentor','reassign-work','cancel-execution','coordination-open','coordination-stop','coordination-resolve']);
const executionViews=new Map(), feed=document.querySelector('#execution-feed');
let feedKey='', busyFeed=false, viewEpoch=0;
let pendingRecovery=null;
const recoverButton=el('recover'),dismissButton=el('dismiss');
const showRecovery=()=>{recoverButton.hidden=!pendingRecovery;dismissButton.hidden=!pendingRecovery};
el('key').addEventListener('input',()=>{
 const focusWasInside=el('panel').contains(document.activeElement);
 ++viewEpoch;
 document.getElementById('office-coordination')?.remove();
 feedKey='';executionViews.clear();el('panel').hidden=true;el('runs').replaceChildren();feed.textContent='';
 trial.clear();
 document.querySelectorAll('#office-panel input[type=file]').forEach(f=>{f.value=''});
 document.dispatchEvent(new CustomEvent('ledger-update',{detail:null}));
 showRecovery();
 if(focusWasInside)el('key').focus();
});
async function updateExecutions(){
 const key=feedKey;if(!key||busyFeed)return;
 busyFeed=true;
 try{
  const res=await officeRequest('/api/office/executions',{headers:{'X-Office-Owner':key}});
  if(!res.ok)throw Object.assign(Error('Execution feed unavailable.'),{unauthorized:[401,403].includes(res.status)});
  const data=res.data;
  if(feedKey!==key)return;
  for(const snapshot of data.runs)executionViews.get(snapshot.id)?.(snapshot);
  const active=data.runs.filter(r=>r.execution?.state==='Claimed').length;
  feed.textContent=active?active+' execution '+(active===1?'claim':'claims')+' held':'No active execution claims';
  document.dispatchEvent(new CustomEvent('execution-update',{detail:data.runs}));
 }catch(error){if(feedKey===key){
  el('key').dispatchEvent(new Event('input'));
  el('status').textContent=error.unauthorized?'Owner key required. Reopen the Office with the current launch key.':
   'Office disconnected or session unavailable. Reopen the Office to load current work. No decision was retried.';
  markState(el('status'),error.unauthorized?'unauthorized':'offline',el('status').textContent);
 }}
 finally{busyFeed=false}
}
setInterval(updateExecutions,2500);
async function downloadArtifact(id,version){
 const result=await fetch('/api/office',{method:'POST',
  headers:{'X-Office-Owner':el('key').value,'Content-Type':'application/json'},
  body:JSON.stringify({action:'artifact-export',id,artifact_version:version.version})});
 const contents=await result.json();if(!result.ok)throw Error(contents.error);
 const url=URL.createObjectURL(new Blob([JSON.stringify(contents,null,2)+'\n'],{type:'application/json'}));
 const anchor=document.createElement('a');anchor.href=url;anchor.download='amo-reviewed-'+id.slice(0,12)+'-v'+version.number+'.json';
 anchor.click();setTimeout(()=>URL.revokeObjectURL(url),2000);
}
const commission=document.querySelector('#profile-commission');
const challenger=commission.elements.challenger;
const syncPair=()=>{
 commission.querySelector('button').textContent=challenger.value?'Commission matched pair':'Commission profile';
 commission.elements.tester_lens.required=!!challenger.value;
};
challenger.oninput=syncPair;
const invite=document.querySelector('#commission-council'), agenda=document.querySelector('#commission-agenda');
const syncAgenda=()=>{agenda.hidden=!invite.checked;agenda.disabled=!invite.checked};
invite.onchange=syncAgenda;
const workStudio=document.querySelector('#work-commission'), kind=workStudio.elements.template;
const contractRequest=fetch('/work-contracts.json').then(r=>{if(!r.ok)throw Error('Work templates unavailable.');return r.json()});
let contracts={};
const workSource=document.querySelector('#work-source'), workSubmit=workStudio.querySelector('button');
function addAccessibilityAuditOption(){
 if(!accessibilityAuditSupported||!contracts['accessibility-audit']||
    [...kind.options].some(option=>option.value==='accessibility-audit'))return;
 const contract=contracts['accessibility-audit'];
 kind.add(new Option(contract.section+' · '+contract.label,'accessibility-audit'));
}
const routeDeclaration=data=>{
 const level=data.get('task_level'), sensitivity=data.get('data_sensitivity'), capabilities=data.getAll('capability_needs');
 return level||sensitivity||capabilities.length?{
  task_level:level?Number(level):null,data_sensitivity:sensitivity,capability_needs:capabilities
 }:{};
};
function changeTemplate(){
 const contract=contracts[kind.value];workSource.replaceChildren();
 if(contract)workSource.append(editor(contract.source));
 workSubmit.disabled=!contract;
}
kind.onchange=changeTemplate;
contractRequest.then(table=>{
 contracts=table;
 kind.add(new Option('Choose a department deliverable',''));
 for(const [template,contract] of Object.entries(table)){
  if(template!=='accessibility-audit')kind.add(new Option(contract.section+' · '+contract.label,template));
 }
 addAccessibilityAuditOption();
 changeTemplate();
}).catch(e=>{workSource.textContent=e.message});
workStudio.onsubmit=async e=>{
 e.preventDefault();
 const contract=contracts[kind.value];if(!contract)return;
 workSubmit.disabled=true;
 try{
  const began=el('key').value,shared=await attachment(workStudio);if(el('key').value!==began)return;
  const data=new FormData(workStudio), q=String(data.get('work_council_question')).trim();
  const order={...shared,template:kind.value,source:readFields(contract.source,data),project:data.get('project'),
   worker_seat:Number(data.get('worker_seat')),qa_seat:Number(data.get('qa_seat')),brief:data.get('brief'),
   execution_limits:{seconds:Number(data.get('max_seconds')),output_tokens:Number(data.get('max_tokens'))},
   ...routeDeclaration(data)};
  if(data.get('not_before')?.trim())order.not_before=data.get('not_before').trim();
  if(q)order.council={question:q,departments:[contract.section,'QA']};
  if(await act('work-start',order)){workStudio.reset();changeTemplate()}
 }catch(error){el('status').textContent=error.message}
 finally{workSubmit.disabled=!contracts[kind.value]}
};
fetch('/departments.json').then(r=>r.json()).then(depts=>{
 for(const name of depts.filter(d=>!['Design','QA'].includes(d))){
  commission.elements.council_extra.add(new Option(name,name))
 }
}).catch(()=>{});
commission.onsubmit=async e=>{
 e.preventDefault();
 const submit=commission.querySelector('button');
 submit.disabled=true;
 try{
  const began=el('key').value,shared=await attachment(commission);if(el('key').value!==began)return;
  const data=new FormData(commission), d={...Object.fromEntries(data),...shared};
  if(!d.not_before?.trim())delete d.not_before;
  else {
   if(d.challenger)throw Error('Paired trials do not accept a scheduled start.');
   d.not_before=d.not_before.trim();
  }
  delete d.task_level;delete d.data_sensitivity;delete d.capability_needs;
  Object.assign(d,routeDeclaration(data));
  if(invite.checked)d.council={question:d.council_question,departments:['Design','QA',...data.getAll('council_extra')]};
  delete d.council_question;delete d.council_extra;
  d.design_seat=Number(d.design_seat);d.qa_seat=Number(d.qa_seat);
  if(d.challenger)d.challenger=Number(d.challenger);else delete d.challenger;
  if(await act(d.challenger?'trial-start':'profile-start',d)){commission.reset();syncAgenda();syncPair()}
 }catch(error){el('status').textContent=error.message}finally{submit.disabled=false}
};
async function act(action,fields={}){
 const age=viewEpoch;
 const focusedRun=action&&action!=='ai-qa'&&el('runs').contains(document.activeElement)?fields.id:null;
 let attempted=null;
 try{
  if(fields.project?.trim()&&!projectLabelsSupported){
   el('status').textContent='This running server cannot save project labels. Do not commission labelled work until it is restarted.';
   return false;
  }
  if(fields.not_before&&!scheduledStartsSupported){
   el('status').textContent='This running server cannot save scheduled starts.';
   return false;
  }
  if(action&&pendingRecovery&&fields.request_id!==pendingRecovery.payload.request_id){
   el('status').textContent='Resolve the uncertain request before another decision. Recover its original receipt or inspect the ledger and dismiss it.';
   return false;
  }
  const key=el('key').value, headers={'X-Office-Owner':key,'Content-Type':'application/json'};
  if(action){
   const payload={action,...fields,...(['profile-start','work-start'].includes(action)?{coordination_policy:'portfolio-v1'}:{})};
   if(replayable.has(action))payload.request_id=fields.request_id||crypto.randomUUID();
   if(replayable.has(action))attempted=payload;
   const r=await officeRequest('/api/office',{method:'POST',headers,body:JSON.stringify(payload)});
   if(!r.ok)throw Object.assign(Error(r.data.error),{unavailable:[401,403].includes(r.status)||r.status>=500,unauthorized:[401,403].includes(r.status)});
  }
  const r=await officeRequest('/api/office',{headers});const d=r.data;
  if(!r.ok)throw Object.assign(Error(d.error),{unavailable:true,unauthorized:[401,403].includes(r.status)});
  if(el('key').value!==key||age!==viewEpoch)return false;
  if(attempted&&pendingRecovery?.payload.request_id===attempted.request_id){pendingRecovery=null;showRecovery()}
  feedKey=key;executionViews.clear();
  const lenses=commission.elements.tester_lens, previous=lenses.value;
  lenses.replaceChildren(new Option('Standard QA only',''),...Object.entries(d.tester_lenses||{}).map(([id,q])=>new Option(q,id)));
  if(Array.from(lenses.options).some(o=>o.value===previous))lenses.value=previous;
  lenses.disabled=!d.tester_lenses;
  challenger.disabled=!d.matched_trials;
  if(d.matched_trials)trial.refresh();else trial.clear();
  const unlocking=el('panel').hidden||action===undefined&&fields.unlock;
  el('panel').hidden=false;el('status').textContent='Owner: Amo · local Qwen profile studio';clearState(el('status'));
  if(unlocking){document.dispatchEvent(new Event('office-unlocked'));el('refresh').focus()}
  document.dispatchEvent(new CustomEvent('ledger-update',{detail:d.runs}));
  document.getElementById('office-coordination')?.remove();
  el('panel').append(ownerCoordination(d,act));
  el('job').replaceChildren(...d.jobs.map(x=>item('option',x)));
  const route=d.runs.find(x=>x.profile&&!['Closed','Stopped'].includes(x.status));
  el('roster').replaceChildren(...['CEO','Design','QA','Amo',...Object.keys(d.roles).filter(x=>!['CEO','Design','QA'].includes(x))].map((name,i)=>{const c=item('article','');c.className='health-card'+(route?.role===name?' active-desk':'');c.append(item('small',i<4?'HANDOFF 0'+(i+1)+(i<3?' →':''):'SUPPORT DESK'),item('h3',(name==='Amo'?'♛ ':'🤖 ')+name),item('p',d.roles[name]||'Owner review and stop authority'),item('strong',route?.role===name?'● '+route.status:d.runs.filter(x=>x.role===name&&!['Closed','Stopped'].includes(x.status)).length+' open'));return c}));
  el('runs').replaceChildren(...(d.runs.length?d.runs.map(x=>{const c=item('article',''),heading=item('h3',x.job+' · '+x.status);heading.id='run-title-'+x.id;c.setAttribute('aria-labelledby',heading.id);c.append(heading,item('p',x.brief),item('p',x.role+' · '+x.risk+' risk'));if(x.project)c.append(item('p','Project · '+x.project));c.append(handoffTimeline(x));
   if(x.status==='Stopped')c.append(statePanel('stopped','Run stopped',x.stop_reason||'The Owner stopped this run. No further work can be submitted.'));
   else if(x.status==='Worker'&&x.handoff?.stage&&x.handoff.stage!=='Worker')c.append(statePanel('returned','Returned to worker',x.handoff.note||'Review the prior handoff before resubmitting.'));
   c.id='run-'+x.id;c.tabIndex=-1;
   if(x.markdown_note||x.markdown_reports?.length)c.append(reportHistory(x));
   if(x.workflow===3||x.workflow===4){
    c.classList.add('work-dossier');c.id='run-'+x.id;c.tabIndex=-1;
    const contract=x.contract;
    const initial={...x,execution_policy:x.execution_policy||{model:'Local Qwen',limits:x.execution_limits||{seconds:90,output_tokens:320}}};
    let latest=initial;
    const execution=executionStrip();
    execution.update(initial);c.append(execution.strip);
    if(x.stop_reason)c.append(item('p','Stop reason · '+x.stop_reason));
    if(x.execution_history?.length){
     const history=item('details','');history.append(item('summary','Previous execution receipts'));
     for(const attempt of x.execution_history)history.append(item('p',attempt.state+
      (attempt.failure?' · '+attempt.failure:'')+' · '+attempt.actor+' · '+attempt.elapsed_seconds+'s'));
     c.append(history);
    }
    if(x.roadmap_link)c.append(roadmapDossier(x,{owner:true}));
    const history=renderHistory(x,contract?artifact=>artifactPreview(artifact,contract,x.source):undefined,
     version=>downloadArtifact(x.id,version));
    c.append(history);
    const room=x.council_rounds?.at(-1);
    if(room){
     for(const past of x.council_rounds.slice(0,-1)){
      const history=item('details','');history.append(item('summary','Council round '+past.round+' · artifact v'+past.artifact_number),councilView(past));c.append(history)
     }
     c.append(councilView(room,x.accepted_roadmap));
    }
    if(!['Stopped','Closed'].includes(x.status)){
     const controls=item('div','');controls.className='dossier-actions';
     if(x.roadmap_link&&x.status==='Owner review'){
      controls.append(linkedReview(x,history,act,()=>el('status').textContent));
     }else if(['Consultant Room','Owner review'].includes(x.status)){
      const n=item('textarea','');n.setAttribute('aria-label','Owner decision note');controls.append(n);
      const needsAck=x.status==='Consultant Room'&&councilHasDissent(room), ack=item('input','');
      const waiting=x.status==='Consultant Room'&&!!room&&!councilReady(room);
      if(needsAck){
       const label=item('label','Acknowledge dissent and evidence requests');label.className='council-checkbox';ack.type='checkbox';label.prepend(ack);controls.append(label)
      }
      if(waiting)controls.append(item('p','Minutes can be recorded after every invited CEO submits a position.'));
      for(const [a,title] of [['tower-next',x.status==='Owner review'?(room?'Accept roadmap and close':'Accept and close'):'Record council minutes'],['tower-return','Return to '+x.section]]){
       const b=item('button',title);b.disabled=a==='tower-next'&&waiting;b.onclick=()=>act(a,{id:x.id,stage:x.status,revision:x.revision,note:n.value,acknowledge_dissent:ack.checked});controls.append(b);
      }
     }
     const runActions=ownerControls(initial,act,()=>latest);
     controls.append(runActions.controls);c.append(controls);
     executionViews.set(x.id,snapshot=>{
      if(snapshot.revision<latest.revision)return;
      latest=snapshot;
      execution.update(snapshot);
      runActions.update(snapshot);
     });
    }
    return c;
   }
   if(x.section){if(!['Closed','Stopped'].includes(x.status)){const n=item('textarea','');n.placeholder='Evidence, decision or requested correction';n.setAttribute('aria-label',n.placeholder);c.append(n);for(const [action,title] of [['tower-next','Record decision and advance'],...(!['Worker','Owner review'].includes(x.status)?[['tower-return','Return to worker']]:[]),['stop','Stop run']]){const b=item('button',title);b.onclick=()=>act(action,{id:x.id,stage:x.status,revision:x.revision??0,note:n.value});c.append(b)}}return c}
   if(x.profile){const profile=item('section','');profile.className='systems';profile.append(item('small','COWORKER PROFILE / BUILT BY DESIGN'),item('h2','🤖 '+x.profile.name),item('p','Current assignment: '+x.profile.assignment),item('p','Source: '+x.profile.source+' · '+x.profile.evidence),item('p','Current desk: '+x.role+' · '+x.status));if(x.qa)for(const [name,ok] of Object.entries(x.qa))profile.append(item('p',(ok?'✓ ':'✗ ')+name));c.append(profile)}
   if(x.artifact){const card=item('section','');card.className='systems';card.dataset.version=x.version;
    for(const [key,value] of Object.entries({...x.artifact,assignment:x.brief,source:x.id})){const field=item(key==='headline'?'h2':'p',value);field.dataset.field=key;card.append(item('small',key.toUpperCase()),field)}c.append(card);
    if(x.ai_review)c.append(item('p','Qwen QA · '+(x.ai_review.passed?'PASS':'NEEDS REVISION')+' · '+x.ai_review.version.slice(0,10)+' · '+x.ai_review.finding));
    if(x.status==='Browser QA')requestAnimationFrame(()=>{if(!card.isConnected)return;const observed={};for(const f of card.querySelectorAll('[data-field]'))observed[f.dataset.field]=f.getClientRects().length?f.innerText:'';const stop=c.querySelector('[data-stop]');observed.stop=!!stop&&stop.getClientRects().length>0&&!stop.disabled;act('ai-qa',{id:x.id,version:card.dataset.version,observed})})}
   if(x.profile&&['Review','AI error'].includes(x.status)){const b=item('button','Design with local Qwen');b.onclick=()=>act('ai-design',{id:x.id});c.append(b)}
   if(!['Closed','Stopped'].includes(x.status)){const n=item('input','');n.placeholder='Mentoring note';n.setAttribute('aria-label','Mentoring note');c.append(n);
   if(x.job==='Interface draft'&&/coworker profile/i.test(x.brief)&&!x.profile&&['Design','QA'].includes(x.role)||x.profile&&x.role==='QA'){const b=item('button',x.profile?'QA: test profile':'Design: build profile');b.onclick=()=>act(x.profile?'test-profile':'build-profile',{id:x.id});c.append(b)}
   for(const [a,label] of [['mentor','Save feedback'],...(x.status==='Assigned'?[['handoff','Hand off']]:x.status==='Review'?[['close','Close review']]:[]),['stop','Stop run']]){const b=item('button',label);if(a==='stop')b.dataset.stop='';b.onclick=()=>act(a,{id:x.id,note:n.value});c.append(b)}}return c}):[statePanel('empty','No runs in this ledger','Commission a local work order when you have an approved brief and source facts.')]));
  if(unlocking&&/^#run-[a-f0-9]{32}$/.test(location.hash)){
   const target=document.getElementById(location.hash.slice(1));target?.focus({preventScroll:true});target?.scrollIntoView();
  }
  if(focusedRun)(document.getElementById('run-'+focusedRun)||el('status')).focus({preventScroll:true});
  updateExecutions();
  if(d.runs.some(x=>['Design working','QA working'].includes(x.status))){clearTimeout(window.officePoll);window.officePoll=setTimeout(()=>act(),1200)}
 return true;
 }catch(e){
  if(age!==viewEpoch)return false;
  if(e.unavailable||e.name==='AbortError'||e.name==='TimeoutError'||e instanceof TypeError||e instanceof SyntaxError){
   if(e.unauthorized){el('key').dispatchEvent(new Event('input'));markState(el('status'),'unauthorized','Owner key required. Reopen the Office with the current launch key.');return false}
   if(attempted){pendingRecovery={payload:attempted};showRecovery()}
   el('key').dispatchEvent(new Event('input'));
   el('status').textContent=action?
    'Decision outcome is unknown: its response was lost or unreadable. Reopen the Office and inspect current work before trying again. No decision was retried.':
    'Office disconnected: current work could not be loaded. Reopen the Office to retry the read.';
   markState(el('status'),'offline',el('status').textContent);
  }else el('status').textContent=e.message;
  return false;
 }
}
recoverButton.onclick=async()=>{
 const pending=pendingRecovery,key=el('key').value;
 if(!pending)return;
 if(!key){el('status').textContent='Enter the current Owner launch key to recover the original receipt.';return}
 recoverButton.disabled=true;
 try{
  const response=await officeRequest('/api/office',{method:'POST',headers:{'X-Office-Owner':key,'Content-Type':'application/json'},
   body:JSON.stringify(pending.payload)});
  if(!response.ok)throw Error(response.data.error||'Original receipt unavailable.');
  if(pendingRecovery!==pending)return;
  pendingRecovery=null;showRecovery();
  const loaded=await act(undefined,{unlock:true});
  el('status').textContent=loaded?'Recovered original receipt. Current ledger refreshed.':
   'Recovered original receipt; reopen the Office to verify current work.';
 }catch(error){if(pendingRecovery===pending)el('status').textContent='Recovery did not return a receipt. The outcome remains unknown; inspect the ledger before another decision.'}
 finally{recoverButton.disabled=false}
};
dismissButton.onclick=()=>{
 if(!pendingRecovery)return;
 pendingRecovery=null;showRecovery();
 el('status').textContent='Uncertain request dismissed locally. Confirm the ledger state before commissioning or deciding again.';
};
el('open').onclick=()=>act(undefined,{unlock:true});el('refresh').onclick=()=>act();el('assign').onclick=()=>act('assign',{job:el('job').value,project:el('project').value,brief:el('brief').value});
async function services(){try{const r=await fetch('/api/office/availability',{cache:'no-store'});const d=await r.json();const g=d.generation;document.querySelector('#services').textContent=d.model+(d.ready?" · listed by Ollama":" · not listed by Ollama")+' · '+(!g||g.state==='untested'?'generation untested':'last generation check: '+g.state)+"   |   "+d.services.map(s=>s.name+' · '+(s.status==='not connected in app'?s.status:'connection unverified (historical local record)')).join('   |   ')+' · checked '+new Date().toLocaleTimeString()}catch{document.querySelector('#services').textContent='Status unavailable'}}services();setInterval(services,10000);
const probe=document.querySelector('#model-probe'), probeStatus=document.querySelector('#model-probe-status');
probe.onclick=async()=>{
 const key=el('key').value;probe.disabled=true;probeStatus.textContent='Checking a short local reply…';
 try{
  const res=await fetch('/api/office',{method:'POST',
   headers:{'X-Office-Owner':key,'Content-Type':'application/json'},body:JSON.stringify({action:'model-probe'})});
  const d=await res.json();if(!res.ok)throw Error(d.error);
  if(el('key').value===key)probeStatus.textContent=d.state==='verified'?
   `Reply verified in ${d.elapsed_seconds}s · no cloud fallback.`:'Local check ended: '+d.state+'.';
  services();
 }catch(error){if(el('key').value===key)probeStatus.textContent=error.message}
 finally{probe.disabled=false}
};
})();
