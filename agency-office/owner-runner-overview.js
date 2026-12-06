import {officeRequest} from './office-request.js';
import {taskQuality} from './recorded-results-data.js';

export function overviewRuns(runs){
 if(!Array.isArray(runs)||runs.some(j=>!j||typeof j.id!=='string'||typeof j.status!=='string'))throw Error('Invalid model handoff records');
 const describe=job=>{
  const receipt=typeof job.artifact_version==='string'&&job.artifact_version.trim()?(job.receipts||[]).findLast(r=>r.artifact_version===job.artifact_version&&typeof r.content?.note==='string'):null;
  return {id:job.id,title:job.task?.title||'Design → QA → leadership',status:job.status,stage:job.stage||'Not started',
   calls:Number.isInteger(job.calls)?job.calls:'Unknown',quality:taskQuality(job).text,
   position:receipt?.content.position||null,recommendation:receipt?.content.note||'No current-version recommendation recorded.',
   href:'/office.html?run='+encodeURIComponent(job.id)+'#recorded-office'};
 };
 return {work:runs.filter(j=>!j.stop_test).map(describe),stops:runs.filter(j=>j.stop_test).map(describe)};
}
const node=(tag,text='',cls='')=>Object.assign(document.createElement(tag),{textContent:text,className:cls});
export function ownerRunnerOverview(root,getKey){
 if(!root)return {load(){},clear(){}};
 const title=node('h3','Model handoffs'),intro=node('p','Read-only model evidence. Recommendations do not approve work or authorize actions.'),
  status=node('p','Unlock the Owner desk to read saved model handoffs.'),refresh=node('button','Refresh model handoffs'),body=node('div');
 status.setAttribute('role','status');refresh.type='button';refresh.disabled=true;root.append(title,intro,status,refresh,body);
 let epoch=0;
 function clear(){epoch++;body.replaceChildren();refresh.disabled=true;status.textContent='Unlock the Owner desk to read saved model handoffs.';}
 function row(run){
  const article=node('article','','owner-model-handoff');article.setAttribute('aria-label',run.title+' · '+run.status);
  const heading=node('h4'),link=node('a',run.title);link.href=run.href;link.target='amoRobotOffice';heading.append(link);
  article.append(heading,node('p',run.status+' · '+run.stage+' · '+run.calls+' recorded requests','owner-model-state'));
  if(run.position){const label=node('p',run.position==='hold'?'Recommends a hold':'Recommends further review','owner-model-position');label.dataset.position=run.position;article.append(label);}
  const evidence=node('details');evidence.append(node('summary','Recommendation and QA evidence'),node('p',run.recommendation),node('p',run.quality,'owner-model-quality'));article.append(evidence);
  return article;
 }
 async function load(key=getKey()){
  if(!key){clear();return;}
  const age=++epoch;body.replaceChildren();refresh.disabled=true;status.textContent='Reading saved model handoffs…';
  try{
   const response=await officeRequest('/api/office/runner',{headers:{'X-Office-Owner':key},cache:'no-store'},5000);
   if(age!==epoch||key!==getKey())return;
   if(!response.ok)throw Error(response.status===404?'This app does not expose the model handoff service.':'Model handoffs are unavailable. Refresh to retry; no work has been started.');
   const view=overviewRuns(response.data.runs);
   status.textContent=view.work.length+' saved work runs · '+view.stops.length+' Stop checks. No request is started from this view.';
   for(const run of view.work.slice(0,3))body.append(row(run));
   if(!view.work.length)body.append(node('p','No model work is recorded. Open the office to inspect available task controls.'));
   if(view.work.length>3){const link=node('a','Inspect all saved work in the office');link.href='/office.html#recorded-office';body.append(link);}
   if(view.stops.length){const details=node('details'),summary=node('summary','Stop checks — '+view.stops.length+' saved');details.append(summary,...view.stops.slice(0,3).map(row));if(view.stops.length>3){const link=node('a','Inspect all Stop checks in the office');link.href='/office.html#recorded-office';link.target='amoRobotOffice';details.append(link);}body.append(details);}
  }catch(error){if(age===epoch&&key===getKey()){body.replaceChildren();status.textContent=error.message.startsWith('This app')?error.message:'Model handoffs are unavailable. Refresh to retry; no work has been started.';}}
  finally{if(age===epoch&&key===getKey())refresh.disabled=false;}
 }
 refresh.onclick=()=>load();return {load,clear};
}
