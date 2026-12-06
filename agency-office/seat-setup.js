import {node} from './profile-view.js';
import {seatRoute} from './seat-route.js';

const template=document.createElement('template');
template.innerHTML=`
<dialog id="worker-setup" aria-labelledby="setup-title">
 <header class="setup-heading"><div><small>OWNER / SEAT STUDIO</small><h2 id="setup-title">Configure seat</h2></div><button type="button" id="setup-close">Close</button></header>
 <section class="setup-route" aria-labelledby="seat-route-title"><h3 id="seat-route-title">Model route and access boundaries</h3><div id="seat-route-evidence"></div></section>
 <form>
  <div class="setup-top"><label>Worker display name <input name="display_name" maxlength="60"></label>
  <label>Worker instructions <textarea name="instructions" rows="5" maxlength="2200" placeholder="How should this worker approach assigned jobs?"></textarea></label></div>
  <div class="setup-pickers">
   <fieldset><legend>Skills</legend><p>Search skills installed here. Descriptions are references, not executable tools.</p><label>Search skills <input type="search" data-search="skills"></label><output data-count="skills"></output><div class="setup-results" data-picker="skills"></div></fieldset>
   <fieldset><legend>Plugins</legend><p>Catalog references only. Saving does not install, connect or give the worker access to a service.</p><label>Search plugins <input type="search" data-search="plugins"></label><output data-count="plugins"></output><div class="setup-results" data-picker="plugins"></div></fieldset>
  </div>
  <section class="setup-playbooks" aria-labelledby="seat-playbooks-title">
   <h3 id="seat-playbooks-title">Skill playbooks</h3>
   <p>Write or paste only the steps you want this seat to follow. These guide local drafts but do not run scripts, load files or grant access. Do not paste credentials.</p>
   <div id="seat-playbooks"></div>
  </section>
  <section class="setup-adapter" aria-labelledby="graph-adapter-title">
   <div><small>RUNNABLE LOCAL ADAPTER</small><h3 id="graph-adapter-title">Graphify relationships</h3>
   <p>One verified project snapshot. Approved module relationships only; no file bodies or network access.</p>
   <p id="graph-adapter-status" role="status">Not checked.</p></div>
   <div class="setup-adapter-actions"><button type="button" id="graph-adapter-probe">Verify graph snapshot</button>
   <button type="button" id="graph-adapter-grant" disabled>Grant Graphify for this seat</button>
   <button type="button" id="graph-adapter-revoke" hidden>Revoke seat grant</button></div>
  </section>
  <footer class="setup-footer"><p role="status"></p><button type="submit">Save seat setup</button></footer>
 </form>
</dialog>`;
const dialog=template.content.firstElementChild, key=document.querySelector('#office-key,#owner-key');
document.body.append(dialog);
const route=seatRoute(dialog.querySelector('#seat-route-evidence'),()=>key.value);
const stylesheet=document.createElement('link');
stylesheet.rel='stylesheet';stylesheet.href='/seat-setup.css';
document.head.append(stylesheet);
const form=dialog.querySelector('form'), feedback=dialog.querySelector('.setup-footer [role=status]'), submit=form.querySelector('button[type=submit]');
let epoch=0, profile, catalog, picked, playbooks;
const playbookFields=dialog.querySelector('#seat-playbooks');
const graphStatus=dialog.querySelector('#graph-adapter-status'), verifyGraph=dialog.querySelector('#graph-adapter-probe'),
      grantGraph=dialog.querySelector('#graph-adapter-grant'), revokeGraph=dialog.querySelector('#graph-adapter-revoke');
let connector;
function loading(disabled){
 for(const field of form.querySelectorAll('input,textarea,button'))field.disabled=disabled;
}
function showConnector(snapshot){
 connector=snapshot;
 const state=snapshot.status==='verified'?'Snapshot verified':snapshot.status==='snapshot changed'?'Snapshot changed · verify again':
  snapshot.status==='unavailable'?'Graph not available':'Snapshot not verified';
 const access=snapshot.active?'Seat grant active':snapshot.granted?'Grant stale · reauthorize':'No seat grant';
 graphStatus.textContent=state+' · '+access+(snapshot.relationships!=null?' · '+snapshot.relationships+' approved relationships':'');
 verifyGraph.disabled=false;
 grantGraph.disabled=!snapshot.eligible||snapshot.status!=='verified';
 grantGraph.hidden=snapshot.active;
 grantGraph.textContent=snapshot.granted?'Authorize verified snapshot':'Grant Graphify for this seat';
 revokeGraph.disabled=false;revokeGraph.hidden=!snapshot.granted;
}
async function changeConnector(action,changes={}){
 if(!profile)return;
 const age=epoch;verifyGraph.disabled=true;grantGraph.disabled=true;revokeGraph.disabled=true;
 try{
  const result=await request({action,tool:'graphify.relationships',seat_id:profile.seat_id,...changes});
  if(age===epoch)showConnector(result);
 }catch(error){if(age===epoch){if(connector)showConnector(connector);graphStatus.textContent=error.message}}
}
verifyGraph.onclick=()=>changeConnector('connector-probe');
grantGraph.onclick=()=>connector&&changeConnector('connector-grant',{enabled:true});
revokeGraph.onclick=()=>connector&&changeConnector('connector-grant',{enabled:false});
async function request(action){
 const r=await fetch('/api/office',{method:'POST',
  headers:{'X-Office-Owner':key.value,'Content-Type':'application/json'},body:JSON.stringify(action)});
 const d=await r.json();if(!r.ok)throw Error(d.error);return d;
}
function picker(group){
 const box=dialog.querySelector('[data-picker='+group+']'), search=dialog.querySelector('[data-search='+group+']');
 const entries=catalog[group], query=search.value.toLowerCase(), selected=picked[group];
 const relevant=entries.filter(item=>selected.has(item.id)||!query||(item.label+' '+item.id+' '+item.summary).toLowerCase().includes(query));
 const ordered=[...relevant.filter(i=>selected.has(i.id)),...relevant.filter(i=>!selected.has(i.id))];
 const limit=group==='skills'?5:12;
 box.replaceChildren(...ordered.slice(0,32).map(item=>{
  const label=node('label','','setup-choice');
  const check=node('input');check.type='checkbox';check.checked=selected.has(item.id);
  check.onchange=()=>{
   if(check.checked&&selected.size>=limit){
    check.checked=false;feedback.textContent='Select up to '+limit+' '+group+'.';return;
   }
   if(check.checked)selected.add(item.id);else selected.delete(item.id);
   dialog.querySelector('[data-count='+group+']').textContent=selected.size+' / '+limit+' selected';
   if(group==='skills')renderPlaybooks();
  };
  const text=node('span');text.append(node('strong',item.label),node('small',item.summary||item.id));
  label.append(check,text);return label;
 }));
 dialog.querySelector('[data-count='+group+']').textContent=selected.size+' / '+limit+' selected';
 if(!ordered.length)box.append(node('p','No matches in the local catalog.'));
 if(ordered.length>32)box.append(node('p','Showing the first 32 matches. Search for more.'));
}
function renderPlaybooks(){
 const selected=catalog.skills.filter(item=>picked.skills.has(item.id));
 playbookFields.replaceChildren(...selected.map(item=>{
  const label=node('label','Playbook for '+item.label), field=node('textarea');
  field.rows=3;field.maxLength=1500;field.value=playbooks.get(item.id)||'';
  field.placeholder='Optional: reviewed steps for this seat';
  field.oninput=()=>playbooks.set(item.id,field.value);
  label.append(field);return label;
 }));
 if(!selected.length)playbookFields.append(node('p','Select a skill above to add instructions for this seat.'));
}
async function open(seat){
 const age=++epoch;
 route.read(seat);
 profile=null;catalog=null;connector=null;loading(true);grantGraph.hidden=false;revokeGraph.hidden=true;
 graphStatus.textContent='Checking the local adapter…';
 feedback.textContent='Loading seat and catalog…';
 dialog.querySelector('#setup-title').textContent='Configure '+seat;
 form.reset();playbookFields.replaceChildren();for(const box of dialog.querySelectorAll('[data-picker]'))box.replaceChildren();
 dialog.showModal();
 try{
  const [saved,installed,graph]=await Promise.all([
   request({action:'seat-profile-get',seat_id:seat}),request({action:'seat-catalog'}),
   request({action:'connector-status',tool:'graphify.relationships',seat_id:seat})]);
  if(age!==epoch)return;
  profile=saved;catalog=installed;
  playbooks=new Map(Object.entries(saved.playbooks||{}));
  picked=Object.fromEntries(['skills','plugins'].map(group=>[group,new Set(saved[group].map(i=>i.id))]));
  for(const group of ['skills','plugins']){
   const ids=new Set(catalog[group].map(i=>i.id));
   catalog[group]=[...catalog[group],...saved[group].filter(i=>!ids.has(i.id)).map(i=>({...i,summary:'No longer shown in the local catalog; unselect to save.'}))];
   picker(group);
  }
  renderPlaybooks();
  form.elements.display_name.value=saved.name;
  form.elements.instructions.value=saved.instructions;
  feedback.textContent='Seat setup revision '+saved.revision+'.';loading(false);showConnector(graph);
 }catch(error){if(age===epoch)feedback.textContent=error.message}
}
form.onsubmit=async e=>{
 e.preventDefault();if(!profile||submit.disabled)return;
 const age=epoch;submit.disabled=true;
 try{
  const saved=await request({action:'seat-profile-save',seat_id:profile.seat_id,revision:profile.revision,
   name:form.elements.display_name.value,instructions:form.elements.instructions.value,
   skills:[...picked.skills],plugins:[...picked.plugins],
   playbooks:Object.fromEntries([...picked.skills].filter(id=>playbooks.has(id)).map(id=>[id,playbooks.get(id)]))});
  if(age!==epoch)return;
  profile=saved;feedback.textContent='Saved · revision '+saved.revision+'.';
  document.dispatchEvent(new CustomEvent('seat-profile-saved',{detail:{seat_id:saved.seat_id,name:saved.name}}));
 }catch(error){if(age===epoch)feedback.textContent=error.message}
 finally{if(age===epoch)submit.disabled=false}
};
for(const search of dialog.querySelectorAll('[data-search]'))search.addEventListener('input',()=>{if(catalog)picker(search.dataset.search)});
dialog.querySelector('#setup-close').onclick=()=>dialog.close();
dialog.addEventListener('close',()=>{++epoch;route.clear();profile=null;catalog=null;picked=null;playbooks=null;form.reset();playbookFields.replaceChildren();for(const box of dialog.querySelectorAll('[data-picker]'))box.replaceChildren()});
document.addEventListener('seat-setup-open',event=>{if(!dialog.open)open(event.detail.id)});
key.addEventListener('input',()=>{if(dialog.open)dialog.close()});
document.addEventListener('lobby-locked',()=>{++epoch;if(dialog.open)dialog.close()});
