import {officeRequest} from './office-request.js';
import {liveState} from './recorded-results-data.js';
const el=(tag,text='')=>Object.assign(document.createElement(tag),{textContent:text});
const key=document.getElementById('office-key');
export function mountOwnerTask(departments){
 const root=el('section');root.className='owner-task';root.setAttribute('aria-label','Owner task controls');
 const heading=el('h2','Assign real work'),status=el('p','Unlock the Owner office to assign a text task.');status.setAttribute('role','status');
 const stop=el('button','Stop active task');stop.type='button';stop.disabled=true;stop.className='owner-stop';
 const resume=el('button','Resume held QA · 2,048-token acceptance');resume.type='button';resume.hidden=true;
 const details=el('details'),summary=el('summary','Create a text task'),form=el('form'),fields={};details.append(summary,form);
 const help=el('p','Text drafts only. No tools, publishing, spending, access changes or media. One active task, up to 10 requests; four supervised tasks per day. Each request waits for a fresh subscription check.');
 const example=el('button','Use first-task guide');example.type='button';form.append(example);
 for(const [name,label,max]of [['title','Task title',100],['brief','Task brief',1500],['facts','Approved facts',2000],['expected_output','Expected output',400],['criteria','Acceptance criteria — one per line',730]]){
  const wrap=el('label',label),input=el(name==='title'?'input':'textarea');input.name=name;input.required=true;input.maxLength=max;input.rows=name==='facts'?5:3;wrap.append(input);form.append(wrap);fields[name]=input;
 }
 const privacy=el('label','Data sensitivity'),sensitivity=el('select');sensitivity.name='sensitivity';sensitivity.append(new Option('Public','public'),new Option('Internal — no confidential information','internal'));privacy.append(sensitivity);form.append(privacy);
 const consentLabel=el('label','I confirm this task contains no credentials, confidential or financial information and may be sent through OmniRoute to the existing Codex subscription.');consentLabel.className='owner-consent';
 const consent=el('input');consent.type='checkbox';consent.required=true;consentLabel.prepend(consent);form.append(consentLabel);
 const submit=el('button','Queue task for subscription checks');submit.type='submit';
 const rehearsal=el('button','Queue armed Stop check — auto-stop after dispatch');rehearsal.type='submit';rehearsal.dataset.stopTest='true';
 const outcome=el('p');outcome.setAttribute('role','status');form.append(submit,rehearsal,outcome);
 root.append(heading,status,stop,resume,details,help);document.getElementById('recorded-office').before(root);
 let active=null,held=null,pending=null,busy=false,epoch=0;
 resume.onclick=async()=>{if(!held||busy)return;const job=held,age=epoch;busy=true;resume.disabled=true;
  try{const result=await post({action:'resume-qa',id:job.id,revision:job.revision});if(age!==epoch)return;
   status.textContent='Resuming at QA. Acceptance is 2,048 tokens, not an upstream generation cap. Other seats stay at 512.';
   document.dispatchEvent(new CustomEvent('owner-task-created',{detail:{id:result.id}}));
  }catch(error){if(age===epoch)status.textContent=error.message;}finally{if(age===epoch){busy=false;resume.disabled=false;}}
 };
 example.onclick=()=>{
  fields.title.value='First task guide for the isolated office';
  fields.brief.value='Write a concise English onboarding guide that helps Amo submit a first text task and understand the review route and Stop control. Use only the approved facts.';
  fields.facts.value='The isolated office accepts English text drafts. The Owner enters a title, brief, approved facts, expected output and one to three acceptance criteria. Design drafts; Observer checks source/format; independent QA checks the actual draft; Design and QA CEOs advise; Delivery and Operations managers reconcile; Head Chef recommends a next decision; the Owner reviews. Stop closes local transport and prevents late commits and later stages; upstream cancellation or quota refunds are not guaranteed. Each model dispatch requires a fresh subscription-only check. Paid calls and media are off. No automatic publishing, spending, permission changes or file execution.';
  fields.expected_output.value='A short readable numbered guide, ready for Owner review, not published.';
  fields.criteria.value='Explain how to submit a brief and acceptance criteria.\nName independent QA, managers, Head Chef and Owner review.\nExplain Stop\'s local effect and no automatic publishing, spending or access changes.';
  sensitivity.value='internal';consent.checked=false;outcome.textContent='Example loaded. Review it and confirm the data boundary before queuing.';
 };
 async function post(body){
  const began=key.value,age=epoch;
  const response=await officeRequest('/api/office/runner',{method:'POST',headers:{'X-Office-Owner':began,'Content-Type':'application/json'},body:JSON.stringify(body)});
  if(age!==epoch||began!==key.value)throw Error('Owner session changed');
  if(!response.ok)throw Error(response.data?.error||'Task request rejected');return response.data;
 }
 form.onsubmit=async event=>{
  event.preventDefault();if(busy)return;if(!key.value){outcome.textContent='Unlock the Owner office first.';return;}
  const task=Object.fromEntries(Object.entries(fields).map(([k,v])=>[k,v.value.trim()]));task.criteria=task.criteria.split('\n').map(s=>s.trim()).filter(Boolean);task.sensitivity=sensitivity.value;task.consent=consent.checked;
  if(task.criteria.length<1||task.criteria.length>3||task.criteria.some(c=>c.length>240)){outcome.textContent='Use one to three criteria, each up to 240 characters.';return;}
  const action=event.submitter?.dataset.stopTest?'start-task-stop-test':'start-task',signature=JSON.stringify({task,action});
  if(!pending||pending.signature!==signature)pending={signature,id:crypto.randomUUID()};
  const age=epoch;busy=true;submit.disabled=rehearsal.disabled=true;outcome.textContent='Queuing a source-bound task. No request runs without subscription verification.';
  try{
   const job=await post({action,task,request_id:pending.id});if(age!==epoch)return;details.open=false;pending=null;
   outcome.textContent='Task registered: '+job.status+'. Media remains OFF; each dispatch needs operator subscription checks.';
   document.dispatchEvent(new CustomEvent('owner-task-created',{detail:{id:job.id}}));
  }catch(error){if(age===epoch)outcome.textContent=error.message+' Check the fields, consent and active task, then retry.';}
  finally{if(age===epoch){busy=false;submit.disabled=rehearsal.disabled=Boolean(active);}}
 };
 stop.onclick=async()=>{if(!active)return;const id=active.id,age=epoch;stop.disabled=true;try{await post({action:'stop',id});if(age!==epoch)return;document.dispatchEvent(new CustomEvent('owner-task-refresh'));status.textContent='Owner stopped the task. Late results cannot commit.';}catch(error){if(age===epoch){status.textContent=error.message;stop.disabled=false;}}};
 return {update(runs){
  active=runs.find(j=>j.task&&!['Stopped','Failed','Hold','Owner review'].includes(j.status))||null;
  held=runs.find(j=>j.task&&!j.stop_test&&j.status==='Hold'&&j.stage==='Independent QA'&&j.error==='reported-output-budget-exceeded'&&!j.qa_acceptance_limit)||null;
  if(held)resume.textContent='Resume QA for “'+held.task.title+'” · '+held.id+' · 2,048-token acceptance';
  resume.hidden=!held;resume.disabled=busy||Boolean(active);
  stop.disabled=!active;submit.disabled=rehearsal.disabled=busy||Boolean(active);
  const state=liveState(active,departments);
  status.textContent=active?state.title+' · '+state.stage+' · '+state.status+(state.isCalling?' — dispatched request in progress.':state.status==='Running'?' — dispatch authorized; awaiting transport confirmation.':' — no new request until checks pass.'):'No active Owner task. Saved results remain available below.';
  root.dataset.active=String(Boolean(active));root.dataset.status=state.status;
  document.dispatchEvent(new CustomEvent('owner-live-state',{detail:state}));
 },clear(){epoch++;active=null;held=null;resume.hidden=true;resume.disabled=true;pending=null;busy=false;form.reset();for(const field of Object.values(fields))field.value='';consent.checked=false;details.open=false;outcome.textContent='';stop.disabled=true;submit.disabled=rehearsal.disabled=true;status.textContent='Unlock the Owner office to assign a text task.';document.dispatchEvent(new CustomEvent('owner-live-state',{detail:liveState(null,departments)}));}};
}
