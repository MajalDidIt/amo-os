import {node,profilePreview} from './profile-view.js';
import {councilView,roadmapEditor} from './council-view.js';
import {editor,readFields,artifactPreview} from './department-view.js';
import {executionStrip} from './execution-view.js';
import {roadmapDossier} from './roadmap-view.js';
import {notebook} from './notebook-view.js';
import {officeRequest} from './office-request.js';
import {statePanel,markState,clearState} from './office-state.js';
import {managerCase} from './coordination-view.js';

const $ = id => document.getElementById(id);
let key = '', generation = 0, pending = false, pendingRecovery = null;
const announce = (message,kind) => {if(kind)markState($('desk-status'),kind,message);else{clearState($('desk-status'));$('desk-status').textContent=message}};
const showRecovery=()=>{$('desk-recover').hidden=!pendingRecovery;$('desk-dismiss').hidden=!pendingRecovery};
const fields = [ ['name','Name in profile',80], ['role','Role in profile',100],
  ['summary','Profile summary',320], ['next_step','Next step',240] ];
const label = (title, control) => {
  const wrap = node('label', title);
  wrap.append(control);
  return wrap;
};
async function request(path, body) {
 const age=generation;
  const opts={cache:'no-store',headers:{Authorization:'Bearer '+key}};
  if(body){opts.method='POST';opts.headers['Content-Type']='application/json';opts.body=JSON.stringify(body)}
 try{
  const r=await officeRequest('/api/agents/v1/'+path,opts),d=r.data;
  if(!r.ok)throw Object.assign(Error(d.error||'Office request failed.'),
    {unavailable:path==='inbox'||[401,403].includes(r.status)||r.status>=500,unauthorized:[401,403].includes(r.status)});
  return d;
 }catch(error){
  const unavailable=error.unavailable||error.name==='AbortError'||error.name==='TimeoutError'||error instanceof TypeError||error instanceof SyntaxError;
  if(unavailable&&age===generation){
   if(path==='decision'&&body?.request_id&&!error.unauthorized){pendingRecovery={path,body};showRecovery()}
   lock();
   throw Object.assign(Error(error.unauthorized?'Seat key not authorized. Open the seat with a current key.':body?
    'Submission outcome is unknown. Open the seat again and inspect its current inbox before trying again. No submission was retried.':
    'Seat inbox unavailable. Open the seat again to load current assignments.'),{stateKind:error.unauthorized?'unauthorized':'offline'});
  }
  throw error;
 }
}
function lock(forgetRecovery=false){
  ++generation;
  if(forgetRecovery){pendingRecovery=null;showRecovery()}
  key='';
  $('desk-key').value='';
  $('desk-inbox').hidden=true;
  $('desk-assignments').replaceChildren();
  $('seat-login').hidden=false;
  announce('Seat locked.','locked');
  $('desk-key').focus();
}
function taskCard(task, seat) {
  const typed=task.kind==='department-artifact', profile=task.kind==='coworker-profile';
  const card=node('article','','desk-card'), title=typed?task.contract.label:profile?'Coworker profile':'Section review';
  const heading=node('h2',title);heading.id='seat-task-title-'+task.id;card.setAttribute('aria-labelledby',heading.id);
  card.append(node('small',task.section+' / '+task.status),heading,node('p',task.brief));
  if(task.status==='Worker'&&task.start_schedule&&task.start_schedule.state!=='ready'){
    const when=task.start_schedule.not_before.replace('T',' ').replace('Z',' UTC');
    card.append(node('p',task.start_schedule.state==='paused'?
     'Department paused. This scheduled order cannot start until the Owner resumes it.':
     'Scheduled start · '+when+'. Refresh the inbox when the order is due.'));
    card.append(notebook(task,request,{readOnly:true}));
    if(task.artifact)card.append(typed?artifactPreview(task.artifact,task.contract,task.source):profilePreview(task.artifact,task.profile_facts));
    return card;
  }
  card.append(notebook(task,request));
  if(task.status==='Worker'&&task.handoff?.stage&&task.handoff.stage!=='Worker')
    card.append(statePanel('returned','Returned to this worker',task.handoff.note||'Review the prior handoff before resubmitting.'));
  if(task.roadmap_link)card.append(roadmapDossier(task));
  if(task.handoff)card.append(node('p','Last handoff · '+task.handoff.note,'desk-handoff'));
  if(task.execution_policy&&task.status==='Worker'){
    const {strip,update}=executionStrip();update(task);card.append(strip);
    if(task.execution?.state==='Claimed'){
      card.append(node('p','A local execution holds this work. Refresh after it finishes or ask the owner to release the claim.'));
      return card;
    }
    if(task.execution?.state==='Expired'){
      card.append(node('p','The claim expired. Start a new local claim or ask the owner to release it for manual drafting.'));
      return card;
    }
  }
  if(task.artifact)card.append(typed?artifactPreview(task.artifact,task.contract,task.source):profilePreview(task.artifact,task.profile_facts));
  const room=task.council, conferencing=task.status==='Consultant Room'&&!!room;
  const advising=task.status==='Head-Chef Engine'&&!!room;
  if(room)card.append(councilView(room));
  const form=document.createElement('form');
  if(task.tester_lab){
    const lab=node('fieldset','','tester-panel');
    lab.append(node('legend','Tester Lab · synthetic audience'),node('p',task.tester_lab.question));
    if(task.status==='Independent QA'){
      const outcome=node('select'),quote=node('input'),observation=node('textarea');
      outcome.name='outcome';outcome.required=true;
      for(const [id,title] of [['','Choose the observed outcome'],['clear','Clear next step'],['friction','Friction found'],['inconclusive','Inconclusive']])outcome.add(new Option(title,id));
      Object.assign(quote,{name:'quote',required:true,maxLength:240,dir:'auto'});
      Object.assign(observation,{name:'observation',required:true,maxLength:400,rows:2,dir:'auto'});
      lab.append(label('Audience outcome',outcome),label('Exact next-step excerpt',quote),label('Tester observation',observation),
        node('small','Review the displayed version. Return friction or inconclusive results to Design.'));
    }else if(task.qa_review?.tester_result){
      const prior=task.qa_review;
      lab.append(node('p','QA on v'+prior.number+' · '+prior.tester_result.observation));
    }
    form.append(lab);
  }
  const building=(profile||typed)&&task.status==='Worker';
  if(building&&typed){
    const starter=task.artifact?.content||Object.fromEntries(Object.keys(task.contract.fields)
     .filter(key=>Object.hasOwn(task.source,key)).map(key=>[key,task.source[key]]));
    const source=node('details','','artifact-sources');
    source.append(node('summary','Approved source packet'));
    for(const [key,[label]] of Object.entries(task.contract.source))source.append(node('p',label+' · '+String(task.source[key])));
    form.append(source,editor(task.contract.fields,starter));
  }else if(building){
    const grid=node('div','','commission-fields');
    const source=task.artifact?.content||task.profile_facts;
    for (const [field,title,max] of fields){
      const input=document.createElement('input');
      Object.assign(input,{name:field,maxLength:max,required:true,value:source[field]||''});
      grid.append(label(title,input));
    }
    form.append(grid);
  }
  const note=document.createElement('textarea');
  Object.assign(note,{name:'note',maxLength:1500,required:true,rows:2});
  form.append(label('Decision note',note));
  const roadmap=advising?roadmapEditor(room.departments):null;
  if(roadmap)form.append(roadmap.element);
  const controls=node('div','','dossier-actions');
  const next=building?'Send to Observer':(profile||typed)&&task.status==='Observer'?'Send to independent QA':task.status==='Independent QA'?'Pass review':advising?'Send recommendation to Owner':'Advance';
  const choices=conferencing?[['comment','Post comment'],...(!room.positions[seat.section]?
    [['endorse','Endorse'],['dissent','Record dissent'],['needs-evidence','Request evidence']]:[])]:
    [['advance',next],...(!['Worker','Owner review'].includes(task.status)?
      [['return',profile||typed?'Return to '+task.section:'Return to worker']]:[])];
  for(const [decision,title] of choices){
    const b=node('button',title);
    if(advising&&decision==='return')b.formNoValidate=true;
    b.name='decision';b.value=decision;controls.append(b);
  }
  form.append(controls);card.append(form);
  const issue=node('p','');
  issue.setAttribute('role','alert');form.append(issue);
  form.onsubmit=async e=>{
    e.preventDefault();
    if(pending||!key)return;
    if(pendingRecovery){issue.textContent='Recover or dismiss the uncertain prior decision before sending another.';return}
    const age=generation, decision=e.submitter?.value||'advance', data=new FormData(form);
    const payload={id:task.id,revision:task.revision,decision,note:note.value.trim(),request_id:crypto.randomUUID()};
    if(building){
      try{
        payload.artifact=typed?readFields(task.contract.fields,data):Object.fromEntries(fields.map(([field])=>[field,data.get(field)]));
      }catch(error){issue.textContent=error.message;return}
    }
    if(task.artifact)payload.artifact_version=task.artifact.version;
    if(task.tester_lab&&task.status==='Independent QA')payload.tester_result=Object.fromEntries(['outcome','quote','observation'].map(k=>[k,data.get(k)]));
    if(roadmap&&decision==='advance')payload.roadmap=roadmap.read();
    pending=true;
    for(const b of controls.children)b.disabled=true;
    issue.textContent='';
    try {
      const receipt=await request('decision',payload);
      if(age===generation){
        card.remove();
        await refresh(conferencing?'Council contribution recorded.':'Sent to '+receipt.status+'.');
        if(age===generation&&key)$('desk-status').focus();
      }
    }catch(error){if(age===generation)issue.textContent=error.message;else if(!key)announce(error.message,error.stateKind)}
    finally{pending=false;for(const b of controls.children)b.disabled=false}
  };
  return card;
}
async function refresh(message){
  if(!key)return;
  const age=generation;
  try{
    const d=await request('inbox');
    if(age!==generation)return;
    $('desk-identity').textContent=d.seat.id;
    const cards=[...d.assignments.map(t=>taskCard(t,d.seat)),...(d.coordination_cases||[]).map(c=>managerCase(c,request,refresh,announce))];
    $('desk-assignments').replaceChildren(...(cards.length?cards:[statePanel('empty','No work assigned to this seat.','This seat inbox is current. Ask the Owner for an assignment when work is ready.')]));
    const opening=$('desk-inbox').hidden;
    $('desk-inbox').hidden=false;$('seat-login').hidden=true;
    announce(message||`${cards.length} open work or coordination items.`);
    if(opening)$('desk-identity').focus();
  }catch(error){if(age===generation||!key)announce(error.message,error.stateKind)}
}
$('seat-login').onsubmit=e=>{
  e.preventDefault();
  ++generation;
  key=$('desk-key').value.trim();$('desk-key').value='';
  refresh();
};
$('desk-recover').onclick=async()=>{
 const previous=pendingRecovery;
 if(!previous)return;
 if(!key){announce('Open this seat with its current key before recovering the original receipt.');return}
 $('desk-recover').disabled=true;
 try{
  const receipt=await request(previous.path,previous.body);
  if(pendingRecovery!==previous)return;
  pendingRecovery=null;showRecovery();
  await refresh('Recovered original receipt. Current inbox refreshed.');
 }catch(error){announce('Recovery did not return a receipt. The outcome remains unknown; inspect the inbox before another decision.')}
 finally{$('desk-recover').disabled=false}
};
$('desk-dismiss').onclick=()=>{
 if(!pendingRecovery)return;
 pendingRecovery=null;showRecovery();
 announce('Uncertain request dismissed locally. Inspect current work before deciding again.');
};
$('desk-lock').onclick=()=>lock(true);
$('desk-refresh').onclick=()=>refresh();
window.addEventListener('pagehide',()=>lock(true));
