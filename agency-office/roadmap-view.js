import {node} from './profile-view.js';
import {floors} from './atlas-interiors.js';

export const runTitle=run=>run.profile_facts?.name||run.source?.subject||run.job;
export const currentArtifact=run=>(run.profile_versions||run.artifact_versions||[]).at(-1);
export const waitingState='Waiting for prerequisites';

export function dossierLink(id, text, desk){
 const link=node('a',text);
 const floor=desk?floors.findIndex(([department])=>department===desk.section)+1:0;
 const route=new URLSearchParams();
 if(floor)route.set('floor',String(floor));
 if(floor&&Number.isInteger(desk.seat)&&desk.seat>=1&&desk.seat<=10)route.set('seat',String(desk.seat));
 link.href='/office.html'+(route.size?'?'+route:'')+'#run-'+encodeURIComponent(id);
 return link;
}

export function deadlineLabel(run){
 const due=run?.roadmap_link?.due_date;
 const state=run?.deadline_status;
 if(!due||!state)return null;
 const time=node('time',state==='Scheduled'?'Due '+due:state+' · '+due,'roadmap-deadline');
 time.dateTime=due;
 time.dataset.state=state;
 return time;
}

export function dependencyList(edges,{owner=false}={}){
 const list=node('ol','','roadmap-dependencies');
 list.setAttribute('aria-label','Prerequisite work');
 for(const edge of edges){
  const entry=node('li');
  entry.dataset.state=edge.accepted_version?'accepted':'waiting';
  const label=edge.department+' · '+edge.title;
  entry.append(owner&&edge.run_id?dossierLink(edge.run_id,label,{section:edge.department,seat:edge.worker_seat}):node('strong',label));
  const artifact=edge.accepted_version
   ? 'Accepted artifact v'+edge.accepted_number+' · '+edge.accepted_version.slice(0,12)
   : edge.current_version
    ? 'v'+edge.current_number+' · '+edge.current_version.slice(0,12)+' · not accepted'
    : edge.status==='Needs recommission'?'Stopped · needs recommission'
    : edge.run_id?'No artifact submitted yet':'Not commissioned';
  const seat=edge.worker_seat?edge.department+' worker '+edge.worker_seat+' · ':'';
  entry.append(node('p',seat+artifact));
  list.append(entry);
 }
 return list;
}

export function roadmapDossier(run,{owner=false}={}){
 const link=run.roadmap_link;
 const section=node('section','','roadmap-dossier');
 section.setAttribute('aria-label','Roadmap work order');
 section.append(node('small','ROADMAP FOLLOW-UP'),node('h3',link.title));
 const due=owner&&deadlineLabel(run);
 if(due)section.append(due);
 section.append(node('p','Current acceptance check · '+link.acceptance));
 if(link.acceptance!==link.roadmap_acceptance)
  section.append(node('p','Original roadmap check · '+link.roadmap_acceptance));
 if(link.dependencies.length)section.append(dependencyList(link.dependencies,{owner}));
 if(owner){
  section.append(dossierLink(link.parent_id,'Source council · round '+link.source_round+' · '+link.source_version.slice(0,12)));
  if(run.roadmap_acceptance){
   const acceptance=run.roadmap_acceptance;
   section.append(node('p','Amo accepted artifact v'+acceptance.number+' · '+acceptance.version.slice(0,12)),
    node('p',acceptance.reason));
  }
  if(run.roadmap_acceptance_history?.length){
   const history=node('details');
   history.append(node('summary','Acceptance revision history'));
   for(const revision of run.roadmap_acceptance_history){
    const change=node('div','','roadmap-history-item');
    change.append(node('small','Amo · '+revision.at),node('p',revision.reason),
     node('p','Before · '+revision.previous),node('p','Revised · '+revision.acceptance));
    history.append(change);
   }
   section.append(history);
  }
 }
 return section;
}

export function linkedReview(run,history,act,readError){
 const current=currentArtifact(run), picker=history.querySelector('select');
 const panel=node('section','','roadmap-review');
 panel.setAttribute('aria-label','Accept or return linked work');
 const note=node('textarea'), revised=node('input'), confirm=node('input');
 Object.assign(note,{rows:2,maxLength:1500});
 revised.maxLength=240;confirm.type='checkbox';
 const label=(title,field)=>{
  const wrapper=node('label',title);wrapper.append(field);return wrapper;
 };
 const confirmation=node('label','I verified the acceptance check on artifact v'+current.number,'roadmap-confirm');
 confirmation.prepend(confirm);
 const accept=node('button','Accept linked work'), sendBack=node('button','Return to '+run.section);
 accept.type='button';sendBack.type='button';
 const message=node('p','', 'roadmap-form-message');
 message.setAttribute('role','alert');message.tabIndex=-1;
 let busy=false;
 function update(){
  const showingCurrent=Number(picker?.value)===current.number;
  confirm.disabled=busy||!showingCurrent;
  accept.disabled=busy||!showingCurrent||!confirm.checked;
  sendBack.disabled=busy||!showingCurrent;
  if(!showingCurrent)message.textContent='Select artifact v'+current.number+' to record this decision.';
 }
 picker?.addEventListener('change',()=>{
  confirm.checked=false;message.textContent='';update();
 });
 confirm.addEventListener('change',update);
 const send=async returning=>{
  if(busy||Number(picker?.value)!==current.number)return;
  if(!note.value.trim()){message.textContent='Enter the reason for your decision.';note.focus();return}
  if(returning&&!revised.value.trim()){
   message.textContent='Enter a revised acceptance check, so the worker knows what must change.';
   revised.focus();return;
  }
  busy=true;update();message.textContent='Recording the decision…';
  const changed=await act(returning?'tower-return':'tower-next',{
   id:run.id,stage:run.status,revision:run.revision,note:note.value.trim(),artifact_version:current.version,
   ...(returning?{revised_acceptance:revised.value.trim()}:{acceptance_verified:confirm.checked})
  });
  if(!changed){
   message.textContent=readError()||'Decision was not recorded. Refresh and retry.';
   busy=false;update();message.focus();
  }
 };
 accept.onclick=()=>send(false);sendBack.onclick=()=>send(true);
 panel.append(node('h3','Owner decision'),node('p','Review the current artifact and the independent QA receipt above. Acceptance may queue dependent work, but does not start it.'),
  label('Owner decision note',note),confirmation,accept,
  label('Revised acceptance check',revised),node('p','Required only when returning this work.'),sendBack,message);
 update();
 return panel;
}
