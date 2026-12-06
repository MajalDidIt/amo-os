// Existing Office visual system; no new model, key, or execution control.
const node=(tag,text='')=>{const n=document.createElement(tag);n.textContent=text;return n};
function field(form,title,name,values){
 const input=values?document.createElement('select'):document.createElement('input');
 input.name=name;if(!values){input.maxLength=1200;input.required=true}
 if(values)for(const value of values)input.add(new Option(value,value));
 const label=node('label',title);label.append(input);form.append(label);return input;
}
export function ownerCoordination(data,act){
 const panel=node('section');panel.id='office-coordination';panel.setAttribute('aria-label','Portfolio coordination');
 panel.append(node('h2','Portfolio coordination'),node('p','Routine work stays on its floor. Managers recommend; Owner decisions do not execute actions or grant access.'));
 for(const [key,departments] of Object.entries(data.portfolios||{}))panel.append(node('p',key+' · '+departments.join(', ')));
 const form=node('form'),sources=(data.runs||[]).filter(r=>r.section&&!['Stopped','Quarantined'].includes(r.status));
 if(sources.length){
  const source=field(form,'Source assignment','source_id',[]);
  for(const run of sources)source.add(new Option(run.section+' · '+run.brief.slice(0,65),run.id));
  const involved=node('fieldset');involved.append(node('legend','Departments involved'));
  const departments=Object.values(data.portfolios||{}).flat();
  for(const d of departments){const label=node('label',d),input=document.createElement('input');input.type='checkbox';input.value=d;label.prepend(input);involved.append(label)}
  form.append(involved);
  const risk=field(form,'Coordination risk','risk',['unknown','low','medium','high']);
  const action=field(form,'Requested action','requested_action',['coordinate','spending','publishing','access-change']);
  const evidence=field(form,'Coordination evidence','evidence'),options=field(form,'Proposed options','options');
  const subject=field(form,'Review subject ID (optional)','review_subject');subject.required=false;
  const submit=node('button','Route coordination');submit.type='submit';form.append(submit);
  form.onsubmit=async event=>{event.preventDefault();submit.disabled=true;
   const run=sources.find(r=>r.id===source.value),selected=[...involved.querySelectorAll('input:checked')].map(i=>i.value);
   try{await act('coordination-open',{source_id:run.id,source_revision:run.revision,
    departments:[...new Set([run.section,...selected])],risk:risk.value,requested_action:action.value,
    evidence:evidence.value,options:options.value,...(subject.value.trim()?{review_subject:subject.value.trim()}:{})})}
   finally{submit.disabled=false}
  };panel.append(form);
 }
 for(const c of data.coordination_cases||[]){
  const card=node('article');card.setAttribute('aria-label','Coordination '+c.id);
  card.append(node('h3',c.coordinator+' · '+c.status),node('p','Source '+c.source_id+' · revision '+c.source_revision),
   node('p',c.departments.join(' ↔ ')),node('p',c.evidence),node('p',c.options));
  if(c.recommendation)card.append(node('p',c.recommendation.actor+' recommends: '+c.recommendation.note));
  for(const [actor,note] of Object.entries(c.positions||{}))card.append(node('p',actor+' position: '+note));
  if(c.owner_decision)card.append(node('p','Owner decision: '+c.owner_decision.note));
  if(c.stop_reason)card.append(node('p','Stopped: '+c.stop_reason));
  if(!['Stopped','Resolved'].includes(c.status)){
   const controls=node('form'),note=field(controls,'Owner coordination note','note');
   for(const [action,title] of [['coordination-stop','Stop coordination'],...(c.status==='Owner review'?[['coordination-resolve','Record planning decision']]:[])]){
    const b=node('button',title);b.type='submit';b.value=action;controls.append(b);
   }
   controls.onsubmit=async e=>{e.preventDefault();const button=e.submitter;button.disabled=true;
    try{await act(button.value,{id:c.id,revision:c.revision,note:note.value})}finally{button.disabled=false}};
   card.append(controls);
  }panel.append(card);
 }
 return panel;
}

export function managerCase(c,request,refresh,announce){
 const card=node('article');card.className='desk-card';card.setAttribute('aria-label','Coordination '+c.id);
 card.append(node('h2','Portfolio coordination'),node('p',c.coordinator+' · '+c.departments.join(' ↔ ')),
  node('p',c.evidence),node('p',c.options),node('p','Source '+c.source_id+' · revision '+c.source_revision));
 for(const [actor,note] of Object.entries(c.positions||{}))card.append(node('p',actor+' position: '+note));
 if(c.status==='Portfolio consultation')card.append(node('p','Affected portfolio position requested. Head Chef must wait for all affected managers.'));
 const form=node('form'),note=field(form,'Coordinator recommendation','note'),submit=node('button','Send recommendation to Owner');
 submit.type='submit';form.append(submit);form.onsubmit=async e=>{e.preventDefault();submit.disabled=true;
  try{await request('decision',{coordination_id:c.id,revision:c.revision,note:note.value,request_id:crypto.randomUUID()});await refresh('Recommendation sent; no action executed.')}
  catch(error){announce(error.message,error.stateKind)}finally{submit.disabled=false}};
 card.append(form);return card;
}
