import {node} from './profile-view.js';

const labels={endorse:'Endorsed',dissent:'Dissent','needs-evidence':'Needs evidence',comment:'Comment'};
export const councilReady=room=>!!room&&room.departments.every(name=>Object.hasOwn(room.positions,name));
export const councilHasDissent=room=>!!room&&Object.values(room.positions).some(p=>p.stance!=='endorse');

export function councilView(room, accepted=[]) {
  const section=node('section','','council-view');
  const pending=room.departments.filter(name=>!Object.hasOwn(room.positions,name));
  const top=node('div','','council-heading');
  top.append(node('small',`CONSULTANT ROOM / ROUND ${room.round} / ARTIFACT V${room.artifact_number}`),
    node('h3',room.question),node('p',room.proposal));
  const status=node('span', room.returned?'Returned to '+(room.home_section||'Design'):
    room.closed_at?'Minutes recorded':pending.length?`${pending.length} awaiting position`:'Positions recorded','council-status');
  top.append(status);section.append(top);
  const seats=node('div','','council-seats');
  for(const name of room.departments){
    const position=room.positions[name], seat=node('div','','council-seat');
    seat.dataset.stance=position?.stance||'pending';
    seat.append(node('span',name+' CEO'),node('strong',labels[position?.stance]||'Awaiting position'));
    seats.append(seat);
  }
  section.append(seats);
  if(room.contributions.length){
    const discussion=node('ol','','council-discussion');
    for(const entry of room.contributions){
      const item=node('li');
      item.append(node('small',entry.department+' CEO · '+labels[entry.stance]),node('p',entry.note));
      discussion.append(item);
    }
    section.append(discussion);
  }
  if(room.minutes)section.append(node('p','Owner minutes · '+room.minutes,'desk-handoff'));
  if(room.recommendation){
    const proposal=node('div','','council-proposal');
    proposal.append(node('small','HEAD-CHEF RECOMMENDATION'),node('p',room.recommendation.note));
    const list=node('ol','','council-roadmap');
    for(const [index,item] of room.recommendation.roadmap.entries()){
      const row=node('li');row.append(node('small', item.department),
        node('strong',item.title),node('p','Acceptance · '+item.acceptance));
      for(const dependency of item.depends_on||[]){
        const earlier=room.recommendation.roadmap[dependency-1];
        if(earlier)row.append(node('p','Needs Owner acceptance of '+earlier.department+' · '+earlier.title,'council-prerequisite'));
      }
      const planned=accepted[index];
      if(planned)row.append(node('span', planned.status, 'council-status'));
      list.append(row);
    }
    proposal.append(list);section.append(proposal);
  }
  if(room.owner_decision)section.append(node('p','Owner decision · '+room.owner_decision.note,'desk-handoff'));
  if(room.returned)section.append(node('p','Reopened · '+room.returned.note,'desk-handoff'));
  return section;
}

export function roadmapEditor(departments) {
  const editor=node('div','','council-editor'), rows=node('div'), entries=[];
  const add=node('button','Add roadmap item');
  add.type='button';
  function update(){
    add.disabled=rows.children.length>=5;
    for (const [index,entry] of entries.entries()){
      entry.legend.textContent='Roadmap item '+(index+1);
      entry.remove.disabled=entries.length===1;
      entry.prerequisites.hidden=index===0;
      const active=entries.slice(0,index);
      entry.dependencies=new Set([...entry.dependencies].filter(item=>active.includes(item)));
      entry.choices.replaceChildren(...active.map(prior=>{
        const check=node('input');check.type='checkbox';check.checked=entry.dependencies.has(prior);
        const label=node('label',prior.department.value+' · '+(prior.title.value||'Earlier roadmap item'));
        label.prepend(check);
        check.onchange=()=>{if(check.checked)entry.dependencies.add(prior);else entry.dependencies.delete(prior)};
        return label;
      }));
    }
  }
  function append(){
    const group=node('fieldset','','council-editor-row');
    const select=node('select');
    for(const department of departments)select.add(new Option(department,department));
    select.name='roadmap-department';
    const title=node('input');Object.assign(title,{name:'roadmap-title',required:true,maxLength:100});
    const accept=node('input');Object.assign(accept,{name:'roadmap-acceptance',required:true,maxLength:240});
    const label=(title,input)=>{const l=node('label',title);l.append(input);return l};
    const remove=node('button','Remove item'), legend=node('legend');
    const prerequisites=node('div','','council-prerequisites'), choices=node('div');
    prerequisites.append(node('p','Wait for the Owner to accept:'),choices);
    remove.type='button';
    const entry={department:select,title,accept,remove,legend,prerequisites,choices,dependencies:new Set()};
    remove.onclick=()=>{entries.splice(entries.indexOf(entry),1);group.remove();update()};
    select.addEventListener('change',update);title.addEventListener('input',update);
    group.append(legend,label('Department',select),
      label('Roadmap title',title),label('Acceptance check',accept),prerequisites,remove);
    entries.push(entry);
    rows.append(group);update();
  }
  add.onclick=append;editor.append(rows,add);append();
  return {element:editor,read:()=>entries.map(({department,title,accept,dependencies})=>({
    department:department.value,title:title.value,acceptance:accept.value,
    depends_on:entries.flatMap((entry,index)=>dependencies.has(entry)?[index+1]:[])
  }))};
}
