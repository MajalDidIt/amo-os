import {node} from './profile-view.js';
import {createRoadmapDesk,publishedTemplates} from './roadmap-lobby.js';
import {currentArtifact,deadlineLabel,dossierLink,runTitle,waitingState} from './roadmap-view.js';
import {deskSearch} from './desk-search.js';
import {officeRequest} from './office-request.js';
import {statePanel,markState,clearState} from './office-state.js';
import {ownerRunnerOverview} from './owner-runner-overview.js';

const el=id=>document.getElementById(id);
let generation=0;
let monitoring=false;
const search=deskSearch(el('desk-search'));
const modelHandoffs=ownerRunnerOverview(el('owner-model-handoffs'),()=>el('owner-key').value);
let currentRuns=null;
let departmentControls=null,selectedDepartment='Design',departmentBusy=false;
document.addEventListener('lobby-directory',e=>{
 if(currentRuns)search.load({...e.detail,runs:currentRuns});
});
document.addEventListener('lobby-directory-failed',()=>search.unavailable());
const desk=createRoadmapDesk({
 root:el('owner-roadmap-items'),dialog:el('roadmap-commission'),refresh:loadInbox,
 async post(body){
  try{
   const response=await officeRequest('/api/office',{method:'POST',
    headers:{'X-Office-Owner':el('owner-key').value,'Content-Type':'application/json'},body:JSON.stringify(body)});
   if(!response.ok)throw Object.assign(Error(response.data.error||'Work order could not be created.'),
    {uncertain:response.status>=500});
   return response.data;
  }catch(error){
   if(['AbortError','TimeoutError','TypeError','SyntaxError'].includes(error.name))error.uncertain=true;
   throw error;
  }
 }
});
const clear=()=>{
 modelHandoffs.clear();
 el('requests').replaceChildren();desk.clear();el('owner-roadmap').hidden=true;
 currentRuns=null;search.clear();
 departmentControls=null;el('department-control').hidden=true;
 el('department-control-message').textContent='';
};
function renderDepartmentControl(){
 const sections=Object.keys(departmentControls||{}),picker=el('department-control-section');
 if(!sections.length){el('department-control').hidden=true;return}
 if(!sections.includes(selectedDepartment))selectedDepartment=sections[0];
 picker.replaceChildren(...sections.map(section=>new Option(section,section)));
 picker.value=selectedDepartment;
 const paused=departmentControls[selectedDepartment].paused;
 el('department-control-state').textContent=paused?'Paused':'Available';
 el('department-control-submit').textContent=paused?'Resume model claims':'Pause model claims';
 el('department-control-submit').disabled=departmentBusy;
 el('department-control').hidden=false;
}
el('department-control-section').addEventListener('change',event=>{
 selectedDepartment=event.target.value;el('department-control-reason').value='';
 el('department-control-message').textContent='';renderDepartmentControl();
});
el('launch').onclick=()=>window.open('/office.html','amoRobotOffice','popup=yes,width=1140,height=850,resizable=yes,scrollbars=yes');
document.querySelector('a[href="#workbench"]').addEventListener('click',()=>{el('workbench').open=true});
el('owner-key').addEventListener('input',()=>{
 ++generation;el('inbox').disabled=false;clear();desk.lock();el('owner-status').textContent='Refresh to open the owner inbox.';
 el('owner-status').dataset.state='locked';
 markState(el('owner-status'),'locked',el('owner-status').textContent);
 document.dispatchEvent(new Event('lobby-locked'));
});
const councilMissing=x=>x.council_rounds?.at(-1)?.departments
 .filter(d=>!Object.hasOwn(x.council_rounds.at(-1).positions,d))||[];
const ownerWork=x=>[3,4].includes(x.workflow)&&['Consultant Room','Owner review'].includes(x.status);
function queueCard(run){
 const card=node('article','','owner-work-card'), missing=run.status==='Consultant Room'?councilMissing(run):[];
 card.setAttribute('aria-label',(run.job||'Owner work')+' · '+String(run.brief||runTitle(run)).slice(0,140));
 if(ownerWork(run)){
  const action=run.status==='Consultant Room'?(missing.length?'Council in progress':'Record council minutes'):
   run.roadmap_link?'Review roadmap deliverable':'Review Head-Chef recommendation';
  const artifact=currentArtifact(run), qa=(run.profile_reviews||run.artifact_reviews).findLast(r=>r.version===artifact?.version);
  card.append(node('small',missing.length?'TRACKING / CONSULTANT ROOM':run.section+' / OWNER DECISION'),
   dossierLink(run.id,action+' · '+runTitle(run),run),
   node('p',missing.length?'Awaiting '+missing.join(', '):qa?'Independent QA '+(qa.passed?'passed':'returned')+' v'+qa.number:'Artifact review'));
 }else if(run.status===waitingState){
  const missing=run.roadmap_link.dependencies.filter(x=>!x.accepted_version).map(x=>x.department);
  card.append(node('small',run.section+' / WAITING'),dossierLink(run.id,run.roadmap_link.title,run),
   node('p','Held for Owner acceptance · '+[...new Set(missing)].join(', ')));
 }else{
  card.append(node('small','OWNER INBOX'),node('p',(run.qa?'Review QA result':run.role==='Amo'?'Owner decision':'Mention')+' · '+run.brief));
 }
 if(run.project)card.append(node('p','Project · '+run.project,'owner-project-label'));
 const due=deadlineLabel(run);
 if(due)card.append(due);
 return card;
}
function inboxGroup(title,runs,kind){
 const group=node('section','','owner-inbox-group'), heading=node('h3',title),
       entries=node('div','','owner-inbox-grid');
 heading.id='owner-inbox-'+kind;
 group.setAttribute('aria-labelledby',heading.id);
 group.dataset.kind=kind;
 entries.append(...runs.map(queueCard));
 group.append(heading,entries);
 return group;
}
const priority=run=>run.deadline_status==='Overdue'?0:run.deadline_status==='Due today'?1:2;
async function loadInbox({focusItem,notice}={}){
 const age=++generation, key=el('owner-key').value;
 const controller=new AbortController(),timeout=setTimeout(()=>controller.abort(),5000);
 el('inbox').disabled=true;
 clear();el('owner-status').textContent='Reading the local ledger…';
 el('owner-status').dataset.state='checking';
 clearState(el('owner-status'));
 try{
  const r=await fetch('/api/office',{headers:{'X-Office-Owner':key},cache:'no-store',signal:controller.signal});
  if(age!==generation)return;
  if(!r.ok)throw Error(r.status===403?'Owner key required. Unlock the desk and refresh.':'Owner ledger unavailable. Check the local app and refresh.');
  const {runs,ready_trials:trials=[],department_controls:controls,scheduled_queue:scheduled=[]}=await r.json();
  if(age!==generation)return;
  currentRuns=runs;
  modelHandoffs.load(key);
  departmentControls=controls||null;
  renderDepartmentControl();
  const open=runs.filter(x=>!['Stopped','Closed',waitingState].includes(x.status)&&
   (ownerWork(x)||x.role==='Amo'||x.qa||[x.brief,...x.trail].some(t=>/@amo\b/i.test(t))));
  const tracking=open.filter(x=>x.status==='Consultant Room'&&councilMissing(x).length>0);
  const attention=open.filter(x=>!tracking.includes(x)).sort((a,b)=>priority(a)-priority(b));
  const waiting=runs.filter(x=>x.status===waitingState).sort((a,b)=>priority(a)-priority(b));
  document.dispatchEvent(new Event('lobby-unlocked'));
  const count=attention.length||tracking.length||waiting.length||trials.length?
   `${attention.length+trials.length} need attention · ${tracking.length} in discussion · ${waiting.length} waiting for prerequisites`:
   'No outstanding decisions or mentions.';
  el('owner-status').textContent=notice?notice+' '+count:count;
  el('owner-status').dataset.state='current';
  clearState(el('owner-status'));
  for(const [title,entries,kind] of [
   ['Needs your decision',attention,'decisions'],['In council discussion',tracking,'council'],['Waiting for prerequisites',waiting,'waiting']
  ])if(entries.length)el('requests').append(inboxGroup(title,entries,kind));
  if(!attention.length&&!tracking.length&&!waiting.length&&!trials.length&&!scheduled.length)
   el('requests').append(statePanel('empty','No decisions waiting','The Owner inbox is current. You can inspect the floor directory or commission approved work.'));
  if(scheduled.length){
   const section=node('section','','owner-inbox-group'),heading=node('h3','Scheduled work'),
         entries=node('div','','owner-inbox-grid'),byId=new Map(runs.map(run=>[run.id,run]));
   heading.id='owner-inbox-scheduled';section.setAttribute('aria-labelledby',heading.id);
   const labels={paused:'Department paused',waiting_for_time:'Waiting for start time',
    waiting_for_prerequisites:'Waiting for prerequisites',ready:'Ready for explicit start'};
   for(const schedule of scheduled){
    const run=byId.get(schedule.id);
    if(!run)continue;
    const card=node('article','','owner-work-card');
    card.append(node('small',schedule.section+' / SCHEDULE'),dossierLink(run.id,runTitle(run),run),
     node('p',labels[schedule.state]||'Refresh to check current state'),
     node('p','Not before '+schedule.not_before.replace('T',' ').replace('Z',' UTC')));
    entries.append(card);
   }
   section.append(heading,entries);el('requests').append(section);
  }
  if(trials.length){
   const section=node('section','','owner-inbox-group'),heading=node('h3','Ready for paired review'),grid=node('div','','owner-inbox-grid');
   section.setAttribute('aria-label','Ready for paired review');section.append(heading,grid);
   for(const t of trials){
    const card=node('article','','owner-work-card'),link=node('a','Compare profiles · '+t.brief);
    link.href='/office.html?floor=2#trial-'+encodeURIComponent(t.id);link.target='_blank';link.rel='noopener';
    card.append(node('small','QA FLOOR / OWNER BALLOT'),link,node('p','Both exact versions passed their assigned audience check.'));grid.append(card);
   }
   el('requests').prepend(section);
  }
  if(runs.some(run=>run.accepted_roadmap?.length)){
   const templates=await publishedTemplates({signal:controller.signal}).catch(()=>null);
   if(age!==generation)return;
   el('owner-roadmap').hidden=!desk.render(runs,templates);
   if(focusItem)el('roadmap-'+focusItem)?.focus();
  }
 }catch(e){
  if(age===generation){
   clear();desk.lock();document.dispatchEvent(new Event('lobby-locked'));
   el('owner-status').textContent='Owner desk unavailable. Check the local app and refresh.';
   if(e.message.startsWith('Owner key required'))el('owner-status').textContent=e.message;
   el('owner-status').dataset.state='disconnected';
   markState(el('owner-status'),e.message.startsWith('Owner key required')?'unauthorized':'offline',el('owner-status').textContent);
  }
 }finally{clearTimeout(timeout);if(age===generation)el('inbox').disabled=false}
}
el('lobby-key-form').onsubmit=event=>{event.preventDefault();loadInbox()};
el('department-control-form').onsubmit=async event=>{
 event.preventDefault();
 if(!departmentControls||departmentBusy||!currentRuns)return;
 const section=selectedDepartment,paused=departmentControls[section].paused;
 const note=el('department-control-reason').value.trim();
 if(!note){el('department-control-reason').focus();return}
 departmentBusy=true;el('department-control-submit').disabled=true;
 el('department-control-message').textContent=(paused?'Resuming ':'Pausing ')+section+'…';
 try{
  const response=await officeRequest('/api/office',{method:'POST',headers:{
   'X-Office-Owner':el('owner-key').value,'Content-Type':'application/json'},
   body:JSON.stringify({action:paused?'department-resume':'department-pause',section,note})});
  if(response.status===403){
   ++generation;clear();desk.lock();document.dispatchEvent(new Event('lobby-locked'));
   el('owner-status').textContent='Owner key required. Current work cleared; unlock and refresh.';
   el('owner-status').dataset.state='disconnected';
   markState(el('owner-status'),'unauthorized',el('owner-status').textContent);
  }
  if(!response.ok)throw Error(response.data.error||'Department control was not changed.');
  el('department-control-reason').value='';
  await loadInbox({notice:section+(paused?' resumed.':' paused.')});
  if(!el('department-control').hidden)
   el('department-control-message').textContent=section+(paused?' available. No model was started.':' paused. '+response.data.canceled_claims+' active claim(s) canceled.');
 }catch(error){
  el('department-control-message').textContent=error.message+' Refresh the Owner desk before retrying if the result is uncertain.';
 }finally{departmentBusy=false;if(!el('department-control').hidden)renderDepartmentControl()}
};
async function monitorInbox(){
 if(monitoring||currentRuns===null||!el('owner-key').value||document.visibilityState!=='visible')return;
 monitoring=true;
 const age=generation,key=el('owner-key').value;
 const controller=new AbortController(),timeout=setTimeout(()=>controller.abort(),5000);
 try{
  const response=await fetch('/api/office/heartbeat',{headers:{'X-Office-Owner':key},cache:'no-store',signal:controller.signal});
  if(age!==generation)return;
  if(!response.ok)throw Object.assign(Error('Owner access no longer available.'),{unauthorized:response.status===403});
  const snapshot=await response.json();
  if(snapshot.ledger!=='readable')throw Error('Owner ledger response unavailable.');
 }catch(error){
  if(age!==generation)return;
  ++generation;clear();desk.lock();document.dispatchEvent(new Event('lobby-locked'));
  el('owner-status').textContent=error.unauthorized?
   'Owner key required. Current work cleared; unlock and refresh.':
   'Owner desk disconnected. Current work cleared; refresh with the current launch key.';
  el('owner-status').dataset.state='disconnected';
  markState(el('owner-status'),error.unauthorized?'unauthorized':'offline',el('owner-status').textContent);
 }finally{clearTimeout(timeout);monitoring=false}
}
setInterval(monitorInbox,15000);
