import {node} from './profile-view.js';
import {editor,readFields} from './department-view.js';
import {attachment} from './notebook-view.js';
import {currentArtifact,deadlineLabel,dependencyList,dossierLink,runTitle,waitingState} from './roadmap-view.js';

const profileTemplate='coworker-profile';
const templatesFor=(department,contracts)=>Object.entries(contracts||{}).filter(([,spec])=>spec.section===department);
const eligible=(department,contracts)=>[
 ...templatesFor(department,contracts),
 ...(department==='Design'?[[profileTemplate,{label:'Coworker profile'}]]:[])
];
let catalog;
export async function publishedTemplates({signal}={}){
 if(catalog)return catalog;
 const response=await fetch('/work-contracts.json',{signal});
 if(!response.ok)throw Error('The local work-template catalog is unavailable. Refresh to try again.');
 catalog=await response.json();
 return catalog;
}

function dependencies(parent,item,byId){
 const current=byId.get(item.current_run_id);
 if(current?.status===waitingState)return current.roadmap_link.dependencies;
 const byItem=new Map(parent.accepted_roadmap.map(item=>[item.id,item]));
 return (item.prerequisite_ids||[]).map(id=>{
  const prior=byItem.get(id), run=byId.get(prior.current_run_id), latest=run&&currentArtifact(run);
  return {id,title:prior.title,department:prior.department,status:prior.status,run_id:run?.id,
   worker_seat:run?.seat,current_version:latest?.version,current_number:latest?.number,
   accepted_version:prior.accepted_artifact?.version,accepted_number:prior.accepted_artifact?.number};
 });
}

function attemptHistory(item){
 const attempts=item.attempts?.filter(attempt=>attempt.status==='Stopped')||[];
 if(!attempts.length)return null;
 const history=node('details','','roadmap-attempts'),list=node('ol');
 history.append(node('summary','Stopped attempts · '+attempts.length),list);
 for(const attempt of attempts){
  const row=node('li');
  row.append(dossierLink(attempt.run_id,'Open stopped order'),node('p',attempt.stop_reason));
  list.append(row);
 }
 return history;
}

export function createRoadmapDesk({root,dialog,post,refresh}){
 const form=dialog.querySelector('form'), close=dialog.querySelector('#commission-close'),
       scope=dialog.querySelector('#commission-scope'), facts=dialog.querySelector('#commission-source'),
       feedback=dialog.querySelector('#commission-status'), submit=form.querySelector('button[type=submit]'),
       recover=dialog.querySelector('#commission-recover'),dismiss=dialog.querySelector('#commission-dismiss'),
       lock=dialog.querySelector('#commission-lock');
 const template=form.elements.template;
 const routeNote=dialog.querySelector('#commission-routing-note'), defaultRouteNote=routeNote.textContent;
 const routeSelectors={level:form.elements.task_level,sensitivity:form.elements.data_sensitivity};
 const routeChecks=[...form.querySelectorAll('input[name=capability_needs]')];
 let selected, busy=false, dirty=false, discarding=false, generation=0, pendingRecovery=null, inFlight=null;

 function explain(message){feedback.textContent=message}
 function showRecovery(){recover.hidden=!pendingRecovery;dismiss.hidden=!pendingRecovery;
  lock.hidden=!(pendingRecovery||inFlight);submit.disabled=!!(pendingRecovery||inFlight)}
 function cancel(){
  if(busy)return;
  if(pendingRecovery){explain('Inspect the ledger, then recover the original receipt or dismiss this uncertain order.');return}
  if(!dirty||discarding){dialog.close();return}
  discarding=true;close.textContent='Discard draft';
  explain('There are unsaved changes. Select Discard draft to close, or keep editing.');
  close.focus();
 }
 close.addEventListener('click',cancel);
 dialog.addEventListener('cancel',e=>{e.preventDefault();cancel()});
 dialog.addEventListener('input',()=>{
  dirty=true;
  if(discarding){discarding=false;close.textContent='Cancel';explain('')}
 });
 function clearDialog(){
  ++generation;selected=null;dirty=false;busy=false;discarding=false;
  submit.disabled=false;close.disabled=false;close.textContent='Cancel';
  form.reset();template.replaceChildren();facts.replaceChildren();scope.replaceChildren();explain('');
  showRecovery();
  dialog.querySelector('.roadmap-limits').open=false;
 }
 dialog.addEventListener('close',()=>{if(!dialog.open)clearDialog()});
 recover.addEventListener('click',async()=>{
  if(!pendingRecovery||busy)return;
  const age=generation;
  busy=true;recover.disabled=true;dismiss.disabled=true;close.disabled=true;
  explain('Recovering the exact original request…');
  try{
   const {body,itemId}=pendingRecovery,result=await post(body);
   if(age!==generation)return;
   pendingRecovery=null;dialog.close();clearDialog();
   await refresh({focusItem:itemId,notice:result.status===waitingState?
    'Recovered original receipt. Work is waiting for prerequisites.':
    'Recovered original receipt. No new model run started.'});
  }catch(error){if(age===generation){explain('Recovery unresolved: '+error.message+' Inspect the ledger before dismissing.');feedback.focus()}}
  finally{busy=false;recover.disabled=false;dismiss.disabled=false;close.disabled=false;showRecovery()}
 });
 dismiss.addEventListener('click',()=>{
  if(busy||!pendingRecovery)return;
  pendingRecovery=null;dialog.close();clearDialog();
  refresh({notice:'Uncertain order dismissed locally. Inspect the ledger before making a new order.'});
 });
 lock.addEventListener('click',()=>{
  if(!pendingRecovery&&!inFlight)return;
  const key=document.getElementById('owner-key');key.value='';key.dispatchEvent(new Event('input',{bubbles:true}));
 });

 function evidenceFields(){
  const profile=template.value===profileTemplate;
  const brief=node(profile?'input':'textarea');
  Object.assign(brief,{name:'brief',required:true,maxLength:1500});
  if(!profile)brief.rows=3;
  const label=node('label','Work brief');
  label.append(brief);facts.replaceChildren(label);
  const spec=profile?{name:['Approved profile name','line',80],profile_role:['Approved profile role','line',100]}:
    selected.choices.find(([id])=>id===template.value)?.[1].source;
  if(spec){
   const approved=node('fieldset','','roadmap-source');
   approved.append(node('legend','Approved source facts'),editor(spec,{
    ...(Object.hasOwn(spec,'subject')?{subject:selected.item.title}:{})
   }));
   facts.append(approved);
  }
 }
 template.addEventListener('change',evidenceFields);

 function initializeRoute(parent){
  for(const [key,select] of Object.entries(routeSelectors)){
   const minimum=String(parent?.[key]??'');
   const index=[...select.options].findIndex(option=>option.value===minimum);
   [...select.options].forEach((option,i)=>{option.disabled=i<index});
   select.value=minimum;
  }
  for(const check of routeChecks){
   check.checked=check.disabled=Boolean(parent?.capabilities.includes(check.value));
  }
  routeNote.textContent=parent?'This follow-up inherits its source order’s requirements. You can make them stricter. '+defaultRouteNote:defaultRouteNote;
 }
 function routeFields(data,parent){
  const level=data.get('task_level'),privacy=data.get('data_sensitivity');
  const needs=[...new Set([...(parent?.capabilities||[]),...data.getAll('capability_needs')])];
  if(!level&&!privacy&&!needs.length)return {};
  if(!level||!privacy)throw Error('Choose both task difficulty and data sensitivity, or leave all routing fields empty.');
  return {task_level:Number(level),data_sensitivity:privacy,capability_needs:needs};
 }

 function configure(item,edges,choices,requirements){
  if(!choices.length||dialog.open||inFlight||pendingRecovery)return;
  clearDialog();
  selected={item,choices,requirements};
  scope.append(node('strong',item.department+' · '+item.title),
   node('p','Acceptance check · '+(item.working_acceptance||item.acceptance)));
  if(edges.length){
   scope.append(node('p',edges.every(edge=>edge.accepted_version)
    ? 'All prerequisites are accepted. This order will enter the worker queue.'
    : 'This order will wait until you accept every prerequisite.'));
  }
  for(const [id,spec] of choices)template.add(new Option(spec.label,id));
  initializeRoute(requirements);
  evidenceFields();
  dialog.showModal();
 }

 form.addEventListener('submit',async e=>{
  e.preventDefault();
  if(!selected||busy||pendingRecovery||inFlight)return;
  const age=generation,{item,choices,requirements}=selected, data=new FormData(form);
  const choice=template.value, profile=choice===profileTemplate;
  let body;
  try{
   busy=true;submit.disabled=true;
   const shared=await attachment(form);
   if(age!==generation||!dialog.open)return;
   body={
    ...shared,
    action:'roadmap-commission',request_id:crypto.randomUUID(),roadmap_id:item.id,expected_attempts:item.attempts?.length||0,
    template:choice,brief:String(data.get('brief')).trim(),worker_seat:Number(data.get('worker_seat')),
    qa_seat:Number(data.get('qa_seat')),due_date:data.get('due_date')||null,
    ...routeFields(data,requirements),
    execution_limits:{seconds:Number(data.get('seconds')),output_tokens:Number(data.get('output_tokens'))}
   };
   if(profile)Object.assign(body,{name:data.get('name'),profile_role:data.get('profile_role')});
   else body.source=readFields(choices.find(([id])=>id===choice)[1].source,data);
   inFlight={body,itemId:item.id};busy=true;close.disabled=true;showRecovery();
   explain('Recording the local work order…');
   const result=await post(body);
   inFlight=null;
   if(age!==generation){
    if(dialog.open){dialog.close();clearDialog();if(document.getElementById('owner-key').value)
     await refresh({focusItem:item.id,notice:'Work order recorded. Ledger refreshed.'})}
    return;
   }
   dialog.close();
   clearDialog();
   await refresh({focusItem:item.id,notice:result.status===waitingState?
    'Work order created. It is waiting for prerequisites.':'Work order created and queued. No model was started.'});
  }catch(error){
   const attempt=inFlight;inFlight=null;
   if(error.uncertain&&attempt)pendingRecovery=attempt;
   if(age===generation){
    if(error.uncertain){showRecovery();
     explain('Submission outcome is unknown. Inspect the ledger, then recover the original receipt. No retry was sent.');
    }else explain(error.message);
    feedback.focus();
   }else if(dialog.open&&pendingRecovery){showRecovery();
    explain('Submission outcome is unknown. Inspect the ledger, then recover the original receipt. No retry was sent.');
   }
  }finally{
   busy=false;
   if(dialog.open){close.disabled=false;showRecovery()}
  }
 });

 const card=(parent,item,index,byId,contracts)=>{
  const current=byId.get(item.current_run_id), edges=dependencies(parent,item,byId);
  const article=node('article','','roadmap-card');
  article.id='roadmap-'+item.id;
  article.tabIndex=-1;
  const heading=node('div','','roadmap-card-head'), state=node('span',item.status,'roadmap-state');
  state.dataset.state=item.status;
  heading.append(node('small',String(index+1).padStart(2,'0')+' / '+item.department),state);
  const name=node('h5');name.append(dossierLink(current?.id||parent.id,item.title,current));
  article.append(heading,name,node('p',item.working_acceptance||item.acceptance,'roadmap-condition'));
  if(item.working_acceptance)article.append(node('small','Acceptance revised by Owner'));
  if(current){
   const queue=node('div','','roadmap-seat');
   queue.append(node('strong',current.section+' worker '+current.seat),node('span','QA worker '+current.qa_seat));
   article.append(queue);
  }
  const due=deadlineLabel(current);
  if(due)article.append(due);
  if(edges.length)article.append(dependencyList(edges,{owner:true}));
  const actions=node('div','','roadmap-card-actions');
  if(['Planned','Needs recommission'].includes(item.status)){
   const choices=eligible(item.department,contracts);
   if(choices.length){
    const empower=node('button',item.status==='Planned'?'Commission follow-up':'Recommission');
    empower.type='button';empower.onclick=()=>configure(item,edges,choices,parent.task_requirements);actions.append(empower);
   }else actions.append(node('small',contracts?'Planning only · no published work template':'Work templates unavailable · refresh to retry'));
  }
  if(current)actions.append(dossierLink(current.id,'Open linked work',current));
  article.append(actions);
  const attempts=attemptHistory(item);
  if(attempts)article.append(attempts);
  return article;
 };

 return {
  lock(){
   if(dialog.open)dialog.close();
   clearDialog();
  },
  clear(){
   root.replaceChildren();
   if(pendingRecovery||inFlight)return;
   if(dialog.open)dialog.close();
   clearDialog();
  },
  render(runs,contracts){
   const groups=runs.filter(run=>run.accepted_roadmap?.length), byId=new Map(runs.map(run=>[run.id,run]));
   root.replaceChildren(...groups.map(parent=>{
    const group=node('section','','roadmap-plan'),
          head=node('header','','roadmap-plan-head'), grid=node('div','','roadmap-plan-grid');
    const first=parent.accepted_roadmap[0];
    head.append(node('div'),dossierLink(parent.id,'Source artifact '+first.artifact_version.slice(0,12),parent));
    head.firstChild.append(node('small','ACCEPTED STRATEGY / COUNCIL '+first.source_round),
     node('h4',parent.council_rounds?.at(-1)?.question||runTitle(parent)));
    grid.append(...parent.accepted_roadmap.map((item,index)=>card(parent,item,index,byId,contracts)));
    group.append(head,grid);
    return group;
   }));
   if((pendingRecovery||inFlight)&&!dialog.open){
    scope.replaceChildren(node('strong','Uncertain local work order'),
     node('p','The original request is held only in this tab. Inspect the ledger before recovering or dismissing it.'));
    explain(inFlight?'Waiting for the original server response. No retry was sent.':
     'Submission outcome is unknown. No retry was sent.');
    showRecovery();dialog.showModal();
   }
   return groups.length>0;
  }
 };
}
