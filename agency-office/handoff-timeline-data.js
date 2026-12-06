const timestamp=value=>typeof value==='string'&&/T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$/.test(value)&&Number.isFinite(Date.parse(value))?value:null;

export function relativeAge(at,now=Date.now()){
 if(!timestamp(at))return 'Time not recorded';
 const seconds=Math.floor((now-Date.parse(at))/1000);
 if(seconds<0)return 'Ahead of this device clock';
 if(seconds<60)return 'Less than a minute ago';
 const [size,unit]=seconds<3600?[60,'minute']:seconds<86400?[3600,'hour']:[86400,'day'];
 const n=Math.floor(seconds/size);return n+' '+unit+(n===1?'':'s')+' ago';
}

export function timelineRows(run){
 const metadata=new Map((run.timeline||[]).map(e=>[e.trail_index,e]));
 return (run.trail||[]).map((note,index)=>{
  const entry=metadata.get(index)||{};
  return {...entry,index,note,at:timestamp(entry.at),actor:entry.actor||'Actor not recorded'};
 });
}

// Replays use indexed ledger events, not a guessed progression from status text.
function towerEndpoint(stage,section,departments){
 let floor,x;
 if(stage==='Consultant Room'){floor=19;x=0}
 else if(stage==='Head-Chef Engine'){floor=20;x=0}
 else if(stage==='Independent QA'){floor=departments.indexOf('QA')+1;x=-2.6}
 else{
  floor=departments.indexOf(section)+1;
  x={'Worker':-3.4,'Observer':-1.2,'Manager':1.1,'Section CEO':3.4}[stage];
 }
 // Annex departments have a register but no physical position in this model.
 if(!floor||x===undefined||(floor>18&&stage!=='Consultant Room'&&stage!=='Head-Chef Engine'))return null;
 return {floor,x,y:(floor-1)*1.25+.64,z:3.25};
}

export function recordedHandoffs(runs,departments,limit=20){
 if(!Array.isArray(runs)||!Array.isArray(departments))return [];
 const events=[];
 for(const run of runs){
  if(!Array.isArray(run?.trail)||!Array.isArray(run?.timeline))continue;
  for(const event of run.timeline){
   if(!Number.isInteger(event?.trail_index)||event.trail_index<0||
      event.trail_index>=run.trail.length||typeof run.trail[event.trail_index]!=='string'||
      !timestamp(event.at))continue;
   const from=towerEndpoint(event.from_stage,run.section,departments);
   const to=towerEndpoint(event.to_stage,run.section,departments);
   if(!from||!to||(from.x===to.x&&from.floor===to.floor))continue;
   events.push({run_id:run.id,section:run.section,brief:run.brief||'',
    at:event.at,actor:event.actor||'Actor not recorded',
    from_stage:event.from_stage,to_stage:event.to_stage,from,to});
  }
 }
 return events.sort((a,b)=>Date.parse(b.at)-Date.parse(a.at)).slice(0,limit);
}
