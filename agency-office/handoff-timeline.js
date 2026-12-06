import {node} from './profile-view.js';
import {timelineRows,relativeAge} from './handoff-timeline-data.js';

export function handoffTimeline(run){
 const rows=timelineRows(run),snapshot=Date.now(),root=node('details','','handoff-timeline');
 root.append(node('summary','Handoff timeline · '+rows.length+' records'));
 const body=node('div','','handoff-timeline-body'),list=node('ol'),count=node('p'),more=node('button','Show earlier records');
 count.setAttribute('role','status');more.type='button';
 body.append(node('p','Recorded order. Times below are relative to this view’s load time. Refresh the Office for newer work. Missing historical dates are not reconstructed.'),count,list,more);
 let visible=8;
 function draw(){
  const start=Math.max(0,rows.length-visible);list.start=start+1;
  list.replaceChildren(...rows.slice(start).map(row=>{
   const li=node('li'),heading=node('div','','handoff-event-head'),clock=node('div','','handoff-event-time');li.tabIndex=-1;
   heading.append(node('strong',row.from_stage?row.from_stage+' → '+row.to_stage:row.to_stage?'Commissioned → '+row.to_stage:'Historical record'),node('code',row.actor));
   clock.append(node('span',relativeAge(row.at,snapshot)));
   if(row.at){const time=node('time',new Date(row.at).toISOString().replace('T',' ').replace('Z',' UTC'));time.dateTime=row.at;clock.append(time)}
   const note=node('p',row.note);note.dir='auto';li.append(heading,clock,note);
   if(row.artifact_version)li.append(node('small','Artifact v'+row.artifact_number+' · '+row.artifact_version.slice(0,12)));
   return li;
  }));
  more.hidden=start===0;
  count.textContent=rows.length?'Showing '+(start+1)+'–'+rows.length+' of '+rows.length+' records.':'No history recorded.';
 }
 more.onclick=()=>{visible+=8;draw();list.firstElementChild?.focus()};draw();root.append(body);return root;
}
