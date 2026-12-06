import {node} from './profile-view.js';

const localTime=seconds=>new Date(seconds*1000).toLocaleTimeString([], {hour:'2-digit',minute:'2-digit',second:'2-digit'});
export const stateLabel=execution=>execution?.state==='Claimed'?'Claim held':
  execution?.failure?`${execution.state} · ${execution.failure}`:execution?.state||'Queued';

export function executionStrip(){
  const strip=node('div','','execution-strip');
  const meta=node('small','LOCAL EXECUTION');
  const state=node('strong'), detail=node('p'), receipt=node('code');
  strip.append(meta,state,detail,receipt);
  let last='';
  function update(run){
    const execution=run.execution, policy=run.execution_policy;
    const stateName=!execution&&run.status!=='Worker'?'No model claim':stateLabel(execution);
    const extra=execution?.state==='Claimed'?'Claim expires at '+localTime(execution.deadline):
      execution?.elapsed_seconds!=null?`${execution.elapsed_seconds}s on lease`:'No model request reported';
    const route=policy?.route;
    const routing=route?(route.decision==='manual_only'?'Manual only':'Local draft')+' · '+
      (route.classification==='unknown'?'difficulty and privacy unknown':route.required_reasoning+' · '+route.sensitivity)+
      (route.unsupported_capabilities?.length?' · unsupported: '+route.unsupported_capabilities.join(', '):''):'unclassified';
    const details=policy?`${routing} · ${policy.model} · ${policy.limits.seconds}s · ${policy.limits.output_tokens} output tokens${policy.context_tokens?' · '+policy.context_tokens+' context budget':''} · no cloud fallback`:'Local route';
    const graph=execution?.tool_receipts?.at(-1);
    const choice=execution?.context_choice;
    const selection=choice?({
      'not-available':'No eligible tool',
      'budget-limited':'Budget too small for a choice',
      none:'Model declined a read',
    })[choice.selection]||'Graphify · '+choice.selection:'';
    const context=choice?' · Context: '+selection+
      (choice.output_tokens!=null?' · '+choice.output_tokens+' selector output tokens':''):'';
    const usage=execution?.state==='Completed'?' · Reported tokens: '+
      (execution.reported_input_tokens??'unknown')+' input / '+(execution.reported_output_tokens??'unknown')+' output':'';
    const evidence=execution?.source_digest?'Input '+execution.source_digest.slice(0,12)+
      (execution.output_version?' / output '+execution.output_version.slice(0,12):'')+
      (graph?' / Graphify '+graph.topic+' · '+graph.count+' links · '+graph.snapshot.slice(0,10):''):'';
    const key=JSON.stringify([stateName,extra,details,evidence,context,usage]);
    if(key===last)return;
    last=key;
    strip.dataset.state=execution?.state||'Queued';
    state.textContent=stateName;
    detail.textContent=details+' · '+extra+context+usage;
    receipt.textContent=evidence;
    receipt.hidden=!evidence;
  }
  return {strip,update};
}

export function ownerControls(run, act, read){
  const controls=node('div','','run-controls'), reason=node('input');
  const editable=['Worker','Independent QA'].includes(run.status);
  reason.setAttribute('aria-label','Run control reason');
  reason.maxLength=400;reason.placeholder='Run control reason';
  controls.append(reason);
  const stop=node('button','Stop run');stop.dataset.stop='';
  stop.onclick=()=>act('stop',{id:run.id,note:reason.value});
  const cancel=node('button','Cancel execution claim');
  let reassign, seat;
  function update(current){
    const sameStage=current.status===run.status;
    cancel.hidden=!editable||!sameStage||!['Claimed','Expired'].includes(current.execution?.state);
    if(reassign){reassign.hidden=!sameStage;seat.hidden=!sameStage}
    stop.disabled=['Closed','Stopped'].includes(current.status);
  }
  if(editable){
    seat=node('input');Object.assign(seat,{type:'number',min:1,max:10});
    seat.setAttribute('aria-label','Replacement worker seat');seat.placeholder='Seat 1–10';
    reassign=node('button',run.status==='Worker'?'Reassign worker':'Reassign QA');
    const control=(action,fields)=>act(action,{id:run.id,revision:read().revision,note:reason.value,...fields});
    reassign.onclick=()=>control('reassign-work',{seat_number:Number(seat.value)});
    cancel.onclick=()=>control('cancel-execution');
    controls.append(seat,reassign,cancel);
  }
  controls.append(stop);
  update(run);
  return {controls,update};
}
