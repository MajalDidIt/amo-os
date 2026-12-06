// Saved inference receipts, never inferred work or agent presence.
export function seatLocation(id,departments){
 const special={'office/head-chef':[0,'Head Chef'],'office/portfolio-delivery':[1,'Delivery manager'],'office/portfolio-growth':[2,'Growth manager'],'office/portfolio-operations':[3,'Operations manager']};
 if(Object.hasOwn(special,id))return {floor:20,index:special[id][0],name:special[id][1]};
 for(const [i,name] of departments.slice(0,18).entries()){
  const slug=name.toLowerCase().replace(/[^a-z0-9]+/g,'-');
  if(typeof id!=='string'||!id.startsWith(slug+'/'))continue;
  const suffix=id.slice(slug.length+1),n=/^worker-([1-9]|10)$/.exec(suffix);
  if(n)return {floor:i+1,index:Number(n[1])-1,name:name+' worker '+n[1]};
  if(suffix==='observer'||suffix==='ceo')return {floor:i+1,index:suffix==='observer'?10:11,name:name+(suffix==='observer'?' Observer':' CEO')};
 }
 return null;
}
export function resultCards(job,departments){
 return (Array.isArray(job?.receipts)?job.receipts:[]).map((r,index)=>{
  const findings=Array.isArray(r.content?.findings)?r.content.findings:[];
  const profile=r.content&&['name','role','summary','next_step'].every(k=>typeof r.content[k]==='string')?r.content:null;
  const draft=r.content&&['title','body','next_step'].every(k=>typeof r.content[k]==='string')?r.content:null;
  const checks=Array.isArray(r.content?.checks)?r.content.checks.map(c=>({...c,criterionText:job.task?.criteria?.[c.criterion-1]||'Criterion not recorded'})):[];
  return {id:job.id+':'+index,runId:job.id,index,seat:r.seat,title:r.stage,location:seatLocation(r.seat,departments),
   profile,draft,checks,findings,position:r.content?.position||null,
   summary:draft?draft.body:profile?profile.summary:typeof r.content?.note==='string'?r.content.note:checks.length?'Criterion-by-criterion model review. Human QA is still required.':findings.length?findings.length+' model finding'+(findings.length===1?'':'s')+' recorded.':'No model findings recorded. Human QA is still required.',
   version:r.artifact_version,stale:r.artifact_version!==job.artifact_version,model:r.model,usage:r.usage,elapsed:r.elapsed,at:r.at,provenance:r.provenance};
 });
}
export function recordedRoutes(job,departments){
 const cards=resultCards(job,departments),routes=[];
 const point=c=>({floor:c.location.floor,x:(c.location.index-5.5)*.57,y:(c.location.floor-1)*1.25+.64,z:3.25});
 for(let i=1;i<cards.length;i++){
  const a=cards[i-1],b=cards[i];
  if(!a.location||!b.location||!Number.isFinite(Date.parse(b.at)))continue;
  routes.push({run_id:job.id,cardId:b.id,recorded:true,section:'Saved model rehearsal',at:b.at,actor:b.seat,
   from_stage:a.title,to_stage:b.title,from:point(a),to:point(b)});
 }
 return routes;
}
export function cardForSeat(cards,detail){
 return cards.find(c=>c.id===detail.recordedCardId&&c.seat===detail.id)||cards.findLast(c=>c.seat===detail.id)||null;
}
export function createReadGate(){
 let generation=0,pending=null;
 return {begin(){if(pending)return null;return pending={generation};},
  current(token){return Boolean(token&&token===pending&&token.generation===generation);},
  end(token){if(token===pending)pending=null;},invalidate(){generation++;pending=null;}};
}
export function liveState(job,departments){
 const active=Boolean(job&&!['Stopped','Failed','Hold','Owner review'].includes(job.status));
 const events=job?.events||[],authorization=events.findLastIndex(e=>e.event==='Model request authorized');
 const dispatched=authorization>=0&&events.slice(authorization+1).some(e=>e.event==='Request dispatched'&&e.seat===job?.seat);
 return {active,isCalling:active&&job.status==='Running'&&dispatched,status:job?.status||'No active task',seat:job?.seat||null,
  location:seatLocation(job?.seat,departments),id:job?.id||null,stage:job?.stage||'Queued',title:job?.task?.title||'Saved model rehearsal'};
}
export function taskQuality(job){
 if(!job?.task)return {state:'legacy',text:job?.qa_findings?.length?job.qa_findings.length+' model findings recorded.':'No model findings recorded. Human QA remains required.'};
 if(!job.artifact_version||job.qa_version!==job.artifact_version||!job.qa_checks?.length)return {state:'pending',text:'No completed QA check for the current draft version. Human review remains required.'};
 const issues=job.qa_checks.filter(c=>c.outcome!=='pass').length;
 return issues?{state:'hold',text:issues+' unresolved acceptance criteria. Hold for human review.'}:{state:'review',text:'All Owner criteria supported by model QA for this version. Human review and Owner decision are still required.'};
}
export function savedRunId(jobs,preferred,current,requested){
 return [preferred,current,requested].find(id=>id&&jobs.some(j=>j.id===id))||jobs.find(j=>!j.stop_test)?.id||jobs[0]?.id||null;
}
