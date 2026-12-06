import {floors,departmentIndexToLevel} from './atlas-interiors.js';
const normalize=s=>String(s??'').normalize('NFKC').toLocaleLowerCase().replace(/\s+/gu,' ').trim();
const textValues=value=>{
 if(typeof value==='string'||typeof value==='number')return String(value);
 if(Array.isArray(value))return value.map(textValues).join(' ');
 return value&&typeof value==='object'?Object.values(value).map(textValues).join(' '):'';
};
export function searchDesk({seats=[],names={},runs=[],departments=floors.slice(0,18).map(([name])=>name)},query,{floor=0,kind='',offset=0}={}){
 if(typeof query!=='string'||query.length>160)throw Error('Use up to 160 characters.');
 const q=normalize(query);if(!q)return {items:[],total:0};
 const tokens=q.split(' '),rows=[];
 const addresses=new Map(departments.map((name,index)=>[name,departmentIndexToLevel(index)+1]));
 const floorOf=section=>addresses.get(section)||0;
 for(const seat of seats){
  const f=seat.section?floorOf(seat.section):20;
  const station=seat.role==='Worker'?seat.number:seat.role==='Observer'?11:seat.role==='Section CEO'?12:1;
  const label=names[seat.id]||seat.id;
  rows.push({id:seat.id,kind:'seat',floor:f,station,label,
   detail:(seat.section||'Office')+' · '+seat.role,
   searchable:[seat.id,label,seat.section,seat.role].join(' ')});
 }
 for(const run of runs){
  const artifact=(run.profile_versions||run.artifact_versions||[]).at(-1);
  const label=run.roadmap_link?.title||run.profile_facts?.name||run.source?.subject||run.job;
  rows.push({id:run.id,kind:'work',floor:floorOf(run.section),station:run.seat,label,
   section:run.section,detail:[run.section,run.job,run.status].filter(Boolean).join(' · '),
   version:artifact?.version,number:artifact?.number,
   searchable:[run.id,label,run.job,run.brief,run.status,artifact?.version,textValues(artifact?.content)].join(' ')});
 }
 const matches=rows.filter(r=>(!floor||r.floor===Number(floor))&&(!kind||r.kind===kind)&&tokens.every(t=>normalize(r.searchable).includes(t)));
 matches.sort((a,b)=>{
  const score=r=>normalize(r.id)===q?0:normalize(r.label)===q?1:normalize(r.label).startsWith(q)?2:3;
  return score(a)-score(b)||a.id.localeCompare(b.id);
 });
 return {total:matches.length,items:matches.slice(offset,offset+12).map(({searchable,...r})=>r)};
}
