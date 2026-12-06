import {node} from './profile-view.js';
import {searchDesk} from './desk-search-data.js';
import {dossierLink} from './roadmap-view.js';
import {levelDirectory} from './atlas-interiors.js';

export function deskSearch(root){
 const form=node('form','','desk-search-fields'),query=node('input'),floor=node('select'),kind=node('select'),
  list=node('div','','desk-search-results'),status=node('p','Unlock the Owner desk to search.'),next=node('button','More results');
 const label=(title,control)=>{const l=node('label',title);l.append(control);return l};
 query.type='search';query.maxLength=160;query.autocomplete='off';query.placeholder='Worker ID, name, brief, run ID or current artifact…';
 floor.append(new Option('All floors','0'));
 kind.append(new Option('Workers and work',''),new Option('Workers / seats','seat'),new Option('Assignments / deliverables','work'));
 status.setAttribute('role','status');next.type='button';next.hidden=true;
 form.append(label('Search workers and work',query),label('Search floor',floor),label('Result type',kind));
 root.append(node('small','OWNER DIRECTORY / LOCAL SNAPSHOT'),node('h3','Find office work'),
  node('p','Search the loaded roster, briefs and current deliverables. Your decision queue is never filtered. No folders or external services are searched.'),form,status,list,next);
 let state=null,offset=0;
 function clear(){
  state=null;offset=0;query.value='';floor.value='0';kind.value='';
  query.disabled=floor.disabled=kind.disabled=true;
  list.replaceChildren();next.hidden=true;status.textContent='Unlock the Owner desk to search.';
 }
 function draw(append=false){
  if(!state)return;
  if(!append){offset=0;list.replaceChildren()}
  const result=searchDesk(state,query.value,{floor:Number(floor.value),kind:kind.value,offset});
  for(const r of result.items){
   const card=node('article','','desk-search-result'),link=r.kind==='work'?dossierLink(r.id,r.label,r):node('a',r.label);
   if(r.kind==='seat')link.href='/office.html?'+new URLSearchParams({floor:r.floor,seat:r.station});
   else if(r.floor&&r.station)link.href='/office.html?'+new URLSearchParams({floor:r.floor,seat:r.station})+'#run-'+encodeURIComponent(r.id);
   link.target='_blank';link.rel='noopener';
   card.append(node('small',(r.kind==='seat'?'SEAT':'WORK')+(r.floor?' / F.'+String(r.floor).padStart(2,'0'):'')),link,node('p',r.detail));
   if(r.kind==='work')card.append(node('code',r.id),node('p',r.version?'Current artifact v'+r.number+' · '+r.version.slice(0,12):'No versioned artifact'));
   list.append(card);
  }
  offset+=result.items.length;next.hidden=offset>=result.total;
  status.textContent=!query.value.trim()?'Enter a search term. Data checked '+state.at+'.':
   !result.total?'No matches in this snapshot.':offset+' of '+result.total+' matches · snapshot '+state.at+'.';
 }
 query.oninput=()=>draw();floor.onchange=()=>draw();kind.onchange=()=>draw();
 form.onsubmit=e=>{e.preventDefault();draw()};next.onclick=()=>draw(true);
 clear();
 return {clear,load(data){
  const selected=floor.value;
  floor.replaceChildren(new Option('All floors','0'));
  levelDirectory(data.departments).forEach((name,i)=>floor.add(new Option(String(i+1).padStart(2,'0')+' · '+name,String(i+1))));
  if([...floor.options].some(option=>option.value===selected))floor.value=selected;
  state={...data,at:new Date().toLocaleTimeString()};query.disabled=floor.disabled=kind.disabled=false;draw()
 },
  unavailable(){clear();status.textContent='Search unavailable. Refresh the Owner desk to retry.'}};
}
