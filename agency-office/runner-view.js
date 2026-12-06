import {officeRequest} from './office-request.js';
import {loadDepartments} from './atlas-interiors.js';
import {mountRecordedResults,profileCard,receiptCard,textDraftCard} from './recorded-results-view.js';
import {mountOwnerTask} from './owner-task-view.js';
import {resultCards,createReadGate,taskQuality} from './recorded-results-data.js';
const departments=await loadDepartments(),visualResults=mountRecordedResults(departments);
const ownerControls=mountOwnerTask(departments);
const key=document.getElementById('office-key');
const make=(tag,text='')=>Object.assign(document.createElement(tag),{textContent:text});
const root=make('section');root.id='runner-studio';root.className='work-dossier';
const status=make('p','Unlock Owner controls to inspect the isolated text rehearsal.');status.setAttribute('role','status');
root.append(make('h2','Real text handoffs · isolated rehearsal'),make('p','Subscription quota only, with a fresh operator check before every dispatch. No paid calls, extra credits or media. Model reviews are advisory, not formal human QA.'),status);
const actions=make('div'),jobs=make('div');root.append(actions,jobs);
for(const [title,action] of [['Run Design → QA → managers → Head Chef','start-demo'],['Start one-call Stop rehearsal','start-stop-test'],['Refresh evidence',null]]){
 const b=make('button',title);b.type='button';b.onclick=()=>action?request('/api/office/runner',{action}).then(load).catch(e=>status.textContent=e.message):load();actions.append(b);
}
const creator=make('section');creator.id='creator-studio';creator.className='work-dossier';
creator.append(make('h2','Creator Studio · media OFF'),make('p','Draft rules only. No credentials, execution, publishing, spending or tools are granted. Image-route identity and billing are not independently verified. Video is not ready.'));
const models=make('div'),rules=make('div'),form=make('form'),fields={};creator.append(models,rules,form);
const field=(name,title,options)=>{
 const label=make('label',title+' '),input=make(options?'select':name==='instructions'?'textarea':'input');
 if(options)for(const value of options){const o=make('option',value||'Unassigned');o.value=value;input.append(o);}
 input.name=name;fields[name]=input;label.append(input);form.append(label);return input;
};
field('name','Rule name');field('seat','Creator seat',['',...['design','content'].flatMap(s=>Array.from({length:10},(_,i)=>s+'/worker-'+(i+1)))]);
field('capability','Capability',['image_generation','image_editing','image_qa','storyboarding','video_editing']);
field('instructions','Instructions — never enter secrets');field('model','Model reference',['']);
field('inputs','Allowed inputs');field('output','Expected output');field('reviewer','Independent reviewer',['',...Array.from({length:10},(_,i)=>'qa/worker-'+(i+1))]);
const limit=field('limit','Draft output limit');limit.type='number';limit.min=1;limit.max=5;limit.defaultValue='1';limit.value=1;
const save=make('button','Save inactive draft rule'),fresh=make('button','New rule');fresh.type='button';save.type='submit';form.append(save,fresh);
let editing=null,epoch=0,renderedRuns='';const readGate=createReadGate();
fresh.onclick=()=>{editing=null;form.reset();limit.value=1;};
async function request(path,body){
 const credential=key.value,age=epoch;
 const r=await officeRequest(path,{method:body?'POST':'GET',headers:{'X-Office-Owner':credential,...(body?{'Content-Type':'application/json'}:{})},...(body?{body:JSON.stringify(body)}:{})});
 if(age!==epoch||credential!==key.value)throw Error('Owner session changed');
 if(!r.ok)throw Error(r.data?.error||'Owner request unavailable');return r.data;
}
form.onsubmit=async e=>{e.preventDefault();try{
 const rule=Object.fromEntries(Object.entries(fields).map(([k,v])=>[k,v.value]));rule.limit=Number(rule.limit);rule.tools=[];
 if(editing)Object.assign(rule,{id:editing.id,revision:editing.revision});
 editing=await request('/api/office/creators',{action:'save',rule});await load();status.textContent='Inactive creator rule saved. Media remains OFF.';
 }catch(e){status.textContent=e.message;}};
async function load(){if(!key.value)return;const ticket=readGate.begin();if(!ticket)return;try{
 const data=await request('/api/office/runner');if(!readGate.current(ticket))return;visualResults.update(data.runs);ownerControls.update(data.runs);
 const fingerprint=JSON.stringify(data.runs);if(renderedRuns!==fingerprint){renderedRuns=fingerprint;jobs.replaceChildren();
 for(const job of data.runs){const article=make('article');article.setAttribute('aria-label',job.stop_test?'Stop rehearsal':'Design handoff');
  article.append(make('h3',(job.stop_test?'Stop rehearsal':'Design → QA handoff')+' · '+job.status),make('p',job.id+' · '+(job.stage||'Queued')+' · '+job.calls+'/'+job.max_calls+' calls · '+job.formal_qa));
  if(!['Stopped','Failed','Hold','Owner review'].includes(job.status)){const stop=make('button','Stop run now');stop.onclick=()=>request('/api/office/runner',{action:'stop',id:job.id}).then(load).catch(e=>status.textContent=e.message);article.append(stop);}
  if(job.error)article.append(make('p','HOLD: '+job.error));
  if(job.artifact)article.append(job.task?textDraftCard(job.artifact):profileCard(job.artifact));
  article.append(make('p',taskQuality(job).text));
  if(job.status==='Stopped')article.append(make('p','Stopped. No further requests will run; local cancellation does not guarantee upstream quota refunds.'));
  for(const card of resultCards(job,departments))article.append(receiptCard(card));
  jobs.append(article);
 }
 }
 let creatorNotice='';try{
 const c=await request('/api/office/creators');if(!readGate.current(ticket))return;models.replaceChildren(...c.models.map(m=>make('p',m.id+' · '+m.state+' · billing '+m.billing)));rules.replaceChildren();
 for(const rule of c.rules){const b=make('button','Edit inactive rule: '+rule.name);b.type='button';b.onclick=()=>{editing=rule;for(const [k,v]of Object.entries(fields))v.value=rule[k];};rules.append(b);}
 if(fields.model.options.length===1)for(const m of c.models){const o=make('option',m.id);o.value=m.id;fields.model.append(o);}
 }catch(error){if(!readGate.current(ticket))return;creatorNotice=' · Creator Studio unavailable; task controls remain available.';}
 status.textContent='Isolated preview · '+data.runs.length+' recorded runs · media OFF · paid calls prohibited'+creatorNotice;
 }catch(e){if(readGate.current(ticket)){renderedRuns='';visualResults.clear('Saved results unavailable. Refresh after unlocking the Owner office.');ownerControls.clear();jobs.replaceChildren();rules.replaceChildren();status.textContent=e.message;}}
 finally{readGate.end(ticket);}}
key.addEventListener('input',()=>{epoch++;readGate.invalidate();renderedRuns='';visualResults.clear();ownerControls.clear();jobs.replaceChildren();rules.replaceChildren();editing=null;form.reset();status.textContent='Owner session changed; unlock to inspect.';});
document.addEventListener('office-unlocked',load);
document.addEventListener('owner-task-created',load);document.addEventListener('owner-task-refresh',load);
document.getElementById('model-probe-status').after(root,creator);
setInterval(()=>{if(key.value)load();},1500);
