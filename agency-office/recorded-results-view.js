import {resultCards,recordedRoutes,cardForSeat,taskQuality,savedRunId} from './recorded-results-data.js';
const el=(tag,text='',cls='')=>Object.assign(document.createElement(tag),{textContent:text,className:cls});
const emit=(name,detail)=>document.dispatchEvent(new CustomEvent(name,{detail}));
export function profileCard(profile){
 const out=el('section','','recorded-profile');out.setAttribute('aria-label','Recorded coworker profile');
 out.append(el('h3',profile.name),el('p',profile.role,'recorded-role'),el('p',profile.summary),el('h4','Next step'),el('p',profile.next_step));return out;
}
export function textDraftCard(draft){
 const out=el('section','','recorded-profile');out.setAttribute('aria-label','Owner task draft');
 out.append(el('h3',draft.title),el('p',draft.body,'recorded-recommendation'),el('h4','Next step'),el('p',draft.next_step));return out;
}
export function receiptCard(card){
 const out=el('article','','receipt-card');out.setAttribute('aria-label',card.title+' result');
 out.append(el('h3',card.location?.name||card.seat),el('p',card.title+' · recorded result','recorded-role'));
 if(card.stale)out.append(el('p','Earlier artifact version — not a review of the current draft.','recorded-warning'));
 if(card.draft)out.append(textDraftCard(card.draft));
 else if(card.profile)out.append(profileCard(card.profile));
 else {if(card.position)out.append(el('p',card.position==='hold'?'Recommends a hold':'Recommends the next review','recorded-position'+(card.position==='hold'?' is-hold':'')));out.append(el('p',card.summary,'recorded-recommendation'));}
 for(const f of card.findings){const item=el('section','','recorded-finding');item.append(el('h4',f.field||'Finding'),el('blockquote',f.quote||''),el('p',f.issue||f.category||'Review required'));out.append(item);}
 for(const c of card.checks||[]){const item=el('section','','recorded-finding');item.append(el('h4',c.criterion+'. '+c.criterionText),el('p',({pass:'Supported — model advisory',issue:'Issue found — human review needed',uncertain:'Uncertain — human review needed'}[c.outcome]||'Not verified')));if(c.quote)item.append(el('blockquote',c.quote));item.append(el('p',c.note));out.append(item);}
 const meta=el('dl','','recorded-meta');
 for(const [label,value]of [['Model route',card.model||'Not recorded'],['Response time',Number.isFinite(card.elapsed)?card.elapsed+' seconds':'Not recorded'],['Reported tokens',card.usage?card.usage.prompt_tokens+' input · '+card.usage.completion_tokens+' output':'Not recorded'],['Evidence',card.provenance==='real-gateway'?'Real gateway response':card.provenance||'Unverified'],['Recorded at',card.at?new Date(card.at).toLocaleString():'Not recorded']])meta.append(el('dt',label),el('dd',value));
 out.append(meta);
 const evidence=el('details'),summary=el('summary','Artifact version and seat ID');evidence.append(summary,el('p',card.version||'Version not recorded','recorded-id'),el('p',card.seat,'recorded-id'));out.append(evidence);
 return out;
}
export function mountRecordedResults(departments){
 const root=el('section','','recorded-office');root.id='recorded-office';root.setAttribute('aria-label','Recorded model handoffs');
 const title=el('h2','Task handoffs'),notice=el('p','Completed cards are recorded evidence. Active stages show server-reported status; no word-by-word streaming. Human QA remains required.','recorded-notice');
 const state=el('p','Unlock the Owner office to view saved results.');state.setAttribute('role','status');
 const select=el('select');select.id='recorded-run';const label=el('label','Saved run ');label.append(select);
 const nav=el('nav','','recorded-steps');nav.setAttribute('aria-label','Recorded handoff steps');
 const controls=el('div','','recorded-controls');
 const prev=el('button','Previous result'),next=el('button','Next result'),replay=el('button','Show recorded route'),follow=el('button','Follow latest results');follow.type='button';controls.append(follow);
 select.disabled=true;for(const b of [prev,next,replay]){b.type='button';b.disabled=true;}controls.append(prev,next,replay);
 const body=el('div','','recorded-card-body');
 const creator=el('a','Creator Studio · media OFF');creator.href='#creator-studio';
 root.append(title,notice,state,label,nav,controls,body,creator);document.getElementById('staff').prepend(root);
 let jobs=[],job=null,cards=[],selectedId=null,signature='',jobSignature='',selectionSignature='',navSignature='',seatMissing=null,preferredId=null,following=false;
 const selected=()=>cards.find(c=>c.id===selectedId);
 function focusCard(card,scene=true){
  if(scene){following=false;emit('owner-follow-mode',{enabled:false});}
  selectedId=card.id;seatMissing=null;renderSelection();
  if(scene&&card.location)emit('recorded-seat-focus',{seat:card.seat,cardId:card.id});
 }
 function renderSelection(){
  const card=selected(),index=cards.indexOf(card);
  for(const b of nav.children)b.setAttribute('aria-pressed',String(b.dataset.card===selectedId&&!seatMissing));
  prev.disabled=index<=0;next.disabled=index<0||index>=cards.length-1;replay.disabled=!job||!recordedRoutes(job,departments).length;
  const fingerprint=JSON.stringify({card,seatMissing,status:card?null:job?.status});
  if(selectionSignature===fingerprint)return;selectionSignature=fingerprint;body.replaceChildren();
  if(seatMissing)body.append(el('h3',seatMissing),el('p','No recorded model result for this seat in the selected run. No call is being started.'));
  else if(card)body.append(receiptCard(card));
  else body.append(el('p',job?.status==='Stopped'?'Stopped. No model result was accepted.':'No model results recorded for this run.'));
 }
 function chooseRun(id){
  const next=jobs.find(j=>j.id===id)||null,fingerprint=JSON.stringify(next);
  if(jobSignature===fingerprint)return;jobSignature=fingerprint;
  if(job?.id!==next?.id){seatMissing=null;selectionSignature='';navSignature='';}
  job=next;cards=resultCards(job,departments);
  if(following&&cards.length){selectedId=cards.at(-1).id;seatMissing=null;}
  if(!cards.some(c=>c.id===selectedId))selectedId=cards[0]?.id||null;
  state.textContent=job?job.status+' · '+job.calls+' recorded request'+(job.calls===1?'':'s')+' · '+cards.length+' accepted results'+(job.task?' · '+taskQuality(job).text:''):'No saved model runs.';
  if(job?.error)state.textContent+=' · '+(job.error==='reported-output-budget-exceeded'?'The provider reported output above the configured ceiling. That response was rejected; no QA pass is claimed.':job.error);
  const navKey=JSON.stringify(cards.map(c=>[c.id,c.seat,c.title]));
  if(navKey!==navSignature){
   const focused=nav.contains(document.activeElement)?document.activeElement.dataset.card:null;
   navSignature=navKey;nav.replaceChildren();
   for(const c of cards){const b=el('button',c.location?.name||c.seat);b.type='button';b.dataset.card=c.id;b.onclick=()=>focusCard(cards.find(card=>card.id===b.dataset.card));nav.append(b);}
   if(focused)Array.from(nav.children).find(b=>b.dataset.card===focused)?.focus({preventScroll:true});
  }
  renderSelection();emit('recorded-evidence',{cards,routes:recordedRoutes(job,departments)});
 }
 prev.onclick=()=>{const i=cards.indexOf(selected());if(i>0)focusCard(cards[i-1]);};
 next.onclick=()=>{const i=cards.indexOf(selected());if(i>=0&&i<cards.length-1)focusCard(cards[i+1]);};
 replay.onclick=()=>{following=false;emit('owner-follow-mode',{enabled:false});emit('recorded-route-focus',{cardId:selectedId});};select.onchange=()=>{following=false;emit('owner-follow-mode',{enabled:false});selectedId=null;chooseRun(select.value);};
 follow.onclick=()=>{following=true;seatMissing=null;if(cards.length)focusCard(cards.at(-1),false);emit('owner-follow-mode',{enabled:true});};
 document.addEventListener('owner-task-created',e=>{preferredId=e.detail.id;following=true;emit('owner-follow-mode',{enabled:true});});
 document.addEventListener('atlas-seat',e=>{
  if(!e.detail?.id)return;
  if(!e.detail.recordedCardId){following=false;emit('owner-follow-mode',{enabled:false});}
  const card=cardForSeat(cards,e.detail);
  if(card)focusCard(card,false);else{seatMissing=e.detail.name||e.detail.id;renderSelection();}
 });
 document.addEventListener('recorded-replay-card',e=>{const card=cards.find(c=>c.id===e.detail.cardId);if(card)focusCard(card,false);});
 return {update(runs){
  const fingerprint=JSON.stringify(runs);if(signature===fingerprint)return;signature=fingerprint;
  const prior=job?.id;jobs=runs;
  const options=jobs.map(j=>[(j.stop_test?'Stop check':j.task?.title||'Design → QA → leadership')+' · '+j.status,j.id]);
  if(JSON.stringify(options)!==JSON.stringify(Array.from(select.options).map(o=>[o.text,o.value])))select.replaceChildren(...options.map(([text,id])=>new Option(text,id)));
  const identity=savedRunId(jobs,preferredId,prior,new URLSearchParams(location.search).get('run'));preferredId=null;
  select.value=identity||'';select.disabled=!jobs.length;chooseRun(identity);
 },clear(message='Unlock the Owner office to view saved results.'){
  signature=jobSignature=selectionSignature=navSignature='';jobs=[];job=null;cards=[];selectedId=null;seatMissing=null;preferredId=null;following=false;emit('owner-follow-mode',{enabled:false});nav.replaceChildren();body.replaceChildren();select.replaceChildren();select.disabled=true;state.textContent=message;
  prev.disabled=next.disabled=replay.disabled=true;emit('recorded-evidence',{cards:[],routes:[]});
 }};
}
