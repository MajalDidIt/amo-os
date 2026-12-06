import {node} from './profile-view.js';

const button=text=>Object.assign(node('button',text),{type:'button'});
const lens=id=>id==='persian-reader'?'Persian reader':'First-time visitor';
function conditionsLabel(conditions){
 if(!conditions)return 'Task conditions not reported by this build';
 const {requirements,limits}=conditions;
 const classification=requirements?'Level '+requirements.level+' / '+requirements.sensitivity+
  (requirements.capabilities.length?' / '+requirements.capabilities.map(x=>x.replaceAll('_',' ')).join(', '):' / text only'):
  'Unclassified difficulty and sensitivity';
 return classification+' · '+limits.seconds+'s / '+limits.output_tokens+' output token limit';
}
function control(label,input){
 const wrap=node('label',label);wrap.append(input);return wrap;
}
function input(max){return Object.assign(node('input'),{required:true,maxLength:max,dir:'auto'})}
function choice(){
 const select=node('select');select.required=true;
 for(const [id,title] of [['','Choose a result'],['a','A'],['b','B'],['tie','Tie / no preference']])select.add(new Option(title,id));
 return select;
}
export function trialDesk(root,key){
 let epoch=0,limit=12,focused=false,pendingRecovery=null,recovering=false,writing=false;
 const clear=()=>{epoch++;limit=12;focused=false;root.replaceChildren()};
 async function api(data){
  try{
   const res=await fetch('/api/office',{method:'POST',cache:'no-store',headers:{'X-Office-Owner':key.value,'Content-Type':'application/json'},body:JSON.stringify(data)});
   const out=await res.json();
   if(!res.ok)throw Object.assign(Error(out.error||'Comparison not available.'),
    {uncertain:res.status>=500});
   return out;
  }catch(error){
   if(['AbortError','TimeoutError','TypeError','SyntaxError'].includes(error.name))error.uncertain=true;
   throw error;
  }
 }
 function pendingBanner(){
  root.querySelector('[data-pending-recovery]')?.remove();
  if(!pendingRecovery)return;
  const banner=node('section','','trial-recovery'),message=node('p',
   'Submission outcome is unknown. Inspect the ledger, then recover the original receipt. No retry was sent.'),
   recover=button('Recover original receipt'),dismiss=button('Dismiss after inspecting ledger');
  banner.dataset.pendingRecovery='true';banner.setAttribute('role','status');
  recover.onclick=async()=>{
   if(recovering||!pendingRecovery)return;
   recovering=true;recover.disabled=true;dismiss.disabled=true;
   try{await api(pendingRecovery);pendingRecovery=null;await refresh()}
   catch(error){message.textContent='Recovery unresolved: '+error.message+' Inspect the ledger before dismissing.'}
   finally{recovering=false;recover.disabled=false;dismiss.disabled=false}
  };
  dismiss.onclick=async()=>{if(recovering)return;pendingRecovery=null;await refresh()};
  banner.append(message,recover,dismiss);root.prepend(banner);
  root.querySelectorAll('.trial-form button').forEach(b=>b.disabled=true);
 }
 async function refresh(){
  const current=++epoch;
  try{
   const data=await api({action:'trial-board'});if(current!==epoch)return;
   draw(data);
  }catch(e){if(current===epoch)root.replaceChildren(node('p','Comparisons unavailable: '+e.message))}
 }
 function action(form,data){
  const status=node('p','');status.setAttribute('role','status');form.append(status);
  form.onsubmit=async e=>{
   e.preventDefault();
   if(pendingRecovery||recovering||writing)return;
   const generation=epoch,submit=form.querySelector('button'),body={...data(),request_id:crypto.randomUUID()};
   writing=true;root.querySelectorAll('.trial-form button').forEach(b=>b.disabled=true);
   try{await api(body);if(key.value)await refresh()}
   catch(err){
    if(err.uncertain)pendingRecovery=body;
    if(epoch===generation){
     if(err.uncertain)pendingBanner();else status.textContent=err.message;
    }else if(pendingRecovery&&key.value&&root.childElementCount)pendingBanner();
   }finally{
    writing=false;
    if(!pendingRecovery)root.querySelectorAll('.trial-form button').forEach(b=>b.disabled=false);
   }
  };
 }
 function card(t){
  const article=node('article','','trial-case');
  article.id='trial-'+t.id;article.tabIndex=-1;
  article.append(node('small',lens(t.lens)+' · QA '+t.qa),node('h4',t.brief),node('p',conditionsLabel(t.conditions)),node('strong',t.state));
  const grid=node('div','','trial-pair');
  t.candidates.forEach((c,i)=>{
   const col=node('div'), label=i?'B':'A';
   col.append(node('small',label+' / DESIGN '+c.seat),node('p',c.phase));
   if(c.artifact){
    const a=c.artifact;
    col.append(node('strong',a.content.name+' · '+a.content.role),node('p',a.content.summary),node('blockquote',a.content.next_step),
      node('small','v'+a.number+' · '+a.version.slice(0,12)+' · '+(c.revisions-1)+' revisions'));
    if(c.review)col.append(node('p','QA: '+c.review.outcome+' · '+c.review.observation));
    col.append(node('p',c.model?c.model+' · '+(c.seconds??'unknown')+' s · reported tokens: '+
     (c.input_tokens??'unknown')+' input / '+(c.output_tokens??'unknown')+' output':'No measured model receipt for this version.'));
   }else col.append(node('p','Waiting for the first draft.'));
   grid.append(col);
  });article.append(grid);
  if(t.receipt){
   const r=t.receipt;
   article.append(node('p','Owner ballot · usefulness: '+vote(r.utility)+' · creativity: '+vote(r.creativity)),
     node('p',r.reason),node('p','Evidence A: “'+r.quotes[0]+'” · B: “'+r.quotes[1]+'”'));
  }
  if(t.state==='Ready'){
   const form=node('form','','trial-form'),quotes=[input(240),input(240)],u=choice(),c=choice(),reason=input(500),
         check=Object.assign(node('input'),{type:'checkbox',required:true});
   form.append(control('A · exact excerpt',quotes[0]),control('B · exact excerpt',quotes[1]),control('More useful',u),
    control('More creatively useful',c),control('Reason for both choices',reason),
    control('I checked both versions for source fidelity, privacy, and authority, and the working conditions were comparable.',check),node('button','Record comparison'));
   action(form,()=>({action:'trial-record',id:t.id,versions:t.candidates.map(c=>c.artifact.version),verified:check.checked,
     utility:u.value,creativity:c.value,quotes:quotes.map(q=>q.value),reason:reason.value}));article.append(form);
  }
  if(t.state==='Excluded')article.append(node('p',t.exclusion||'Work stopped, staffing changed, or reviewed versions no longer match.'));
  else{
   const details=node('details'), form=node('form','','trial-form'), reason=input(400);
   details.append(node('summary','Exclude this case from comparisons'));
   form.append(control('Why this case is not comparable',reason),node('button','Exclude case'));
   action(form,()=>({action:'trial-exclude',id:t.id,reason:reason.value}));details.append(form);article.append(details);
  }
  return article;
 }
 const vote=s=>s==='tie'?'tie':'Design '+s;
 function draw(data){
  const reload=button('Refresh comparisons');reload.onclick=refresh;
  root.replaceChildren(node('small','TESTER LAB / PAIRED REVIEW'),node('h3','Matched worker trials'),node('p',
   'Compare usefulness and creativity separately. Owner judgments on synthetic work are not audience engagement.'),reload);
  if(!data.trials.length)root.append(node('p','No paired work yet. In the profile form, choose a second Design worker and an audience.'));
  for(const g of data.groups){
   const row=node('section','','trial-summary');
   row.append(node('strong','Design '+g.seats.join(' vs ')+' · '+lens(g.lens)+' · QA '+g.qa),
    node('p',conditionsLabel(g.conditions)),
    node('p',g.count+' of '+data.minimum+' reviewed cases'+(g.results?' · directional evidence only':' · no ranking yet')),
    node('small',g.total+' commissioned · '+g.excluded+' excluded'));
   if(g.results)for(const [criterion,counts] of Object.entries(g.results)){
    row.append(node('p',criterion+': '+Object.entries(counts).map(([s,n])=>vote(s)+' '+n).join(' · ')));
   }root.append(row);
  }
  const idx=!focused?data.trials.findIndex(t=>location.hash==='#trial-'+t.id):-1;
  if(idx>=0)limit=Math.max(limit,idx+1);
  root.append(...data.trials.slice(0,limit).map(card));
  if(limit<data.trials.length){const more=button('Show older cases');more.onclick=()=>{limit+=12;draw(data)};root.append(more)}
  if(idx>=0){focused=true;document.getElementById('trial-'+data.trials[idx].id).focus()}
  pendingBanner();
  if(writing)root.querySelectorAll('.trial-form button').forEach(b=>b.disabled=true);
 }
 return {refresh,clear};
}
