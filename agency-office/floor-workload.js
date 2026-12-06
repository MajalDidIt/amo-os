// Assignment load, not staff attendance or verified model activity.
export function floorWorkload(ledger,departments){
 const sections=[...departments,'Consultant Room','Head-Chef Engine'];
 return sections.map((section,index)=>{
  if(!ledger)return {section,queued:null,claims:null,waiting:null,label:'Unlock for workload'};
  const active=ledger.filter(r=>!['Closed','Stopped'].includes(r.status));
  const assigned=active.filter(r=>index===departments.length?r.status==='Consultant Room':
   index===departments.length+1?r.status==='Head-Chef Engine':
   !['Consultant Room','Head-Chef Engine'].includes(r.status)&&(r.assigned_seats||[]).some(id=>id.startsWith(section.toLowerCase().replace(/[^a-z0-9]+/g,'-')+'/')));
  const waiting=active.filter(r=>r.section===section&&r.status==='Waiting for prerequisites').length;
  const queued=new Set(assigned.map(r=>r.id)).size,claims=assigned.filter(r=>r.execution?.state==='Claimed').length;
  return {section,queued,claims,waiting,label:[queued?queued+' assigned':'No assigned work',claims?claims+' claim held':'',waiting?waiting+' waiting':''].filter(Boolean).join(' · ')};
 });
}
