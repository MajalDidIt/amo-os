import {officeRequest} from './office-request.js';

const key=document.getElementById('office-key');
const box=document.createElement('section');
box.id='omniroute-routing';box.className='work-dossier';box.setAttribute('aria-label','OmniRoute seat routing');
const make=(tag,text)=>Object.assign(document.createElement(tag),{textContent:text});
const heading=make('h3','OmniRoute · isolated seat connections');
const state=make('p','Unlock the Owner console to inspect server-side bindings.');state.setAttribute('role','status');
const gate=make('p','This panel verifies catalogs only. The separate bounded text rehearsal below records actual model calls. No paid calls, extra credits, or automatic worker launches.');
const controls=make('div',''),refresh=make('button','Read last connection checks'),probe=make('button','Verify all seat connections');
refresh.type=probe.type='button';
const label=make('label','Find a seat '),filter=make('input','');filter.type='search';filter.placeholder='e.g. design/worker-9 or portfolio';label.append(filter);
const table=make('table','');table.setAttribute('aria-label','Per-seat model routes');
const head=make('thead',''),tr=make('tr','');for(const text of ['Seat','Model route','Connection status'])tr.append(make('th',text));head.append(tr);
const body=make('tbody','');table.append(head,body);
const scroll=make('div','');scroll.style.overflowX='auto';scroll.style.maxHeight='420px';scroll.append(table);
const selected=make('p','');selected.setAttribute('aria-live','polite');
const foot=make('p','Keys remain server-side. Manager concurrency is one active sticky session per key; this is not a measured traffic limit. Stop remains on each work order. No upstream cancellation or model quality is claimed.');
const billing=make('p','Shared subscription quota; extra credits were Off when inspected. Dollar counters are estimates, not verified charges.');
controls.append(refresh,probe,label);box.append(heading,state,gate,billing,controls,selected,scroll,foot);
document.getElementById('model-probe-status').after(box);
let rows=[],epoch=0,busy=false;
function render(){
 body.replaceChildren();const q=filter.value.trim().toLowerCase();
 for(const seat of rows.filter(s=>(s.seat_id+' '+s.model_route).toLowerCase().includes(q))){
  const row=make('tr','');row.append(make('td',seat.seat_id),make('td',seat.model_route),make('td',seat.state+(seat.checked_at?' · checked '+new Date(seat.checked_at).toLocaleString():'')));body.append(row);
 }
}
function clear(){epoch++;rows=[];render();selected.textContent='';state.textContent='Unlock the Owner console to inspect server-side bindings.';}
async function load(check=false){
 if(!key.value||busy)return;
 const began=key.value,age=epoch;busy=true;probe.disabled=refresh.disabled=true;
 state.textContent=check?'Verifying catalogs only — up to 220 authenticated GETs; no model calls…':'Reading seat bindings…';
 try{
  const response=await officeRequest('/api/office/omniroute',{
   method:check?'POST':'GET',headers:{'X-Office-Owner':began,...(check?{'Content-Type':'application/json'}:{})},
   ...(check?{body:JSON.stringify({action:'probe'})}:{}),
  },check?180000:15000);
  const data=response.data;if(!response.ok)throw Error(data.error||'Gateway connection unavailable.');
  if(age!==epoch||key.value!==began)return;
  rows=data.seats;render();
  billing.textContent=data.billing+' '+data.limitation;
  state.textContent=`${data.bound_seats} seats bound · ${data.catalog_authenticated} catalogs last verified. Catalog-only service; actual runner calls are recorded separately below. `+
   (data.last_checked_at?'Oldest displayed check: '+new Date(data.last_checked_at).toLocaleString()+'. ':'No catalog checks yet. ')+(data.notice||'');
 }catch(error){if(age===epoch&&key.value===began){rows=[];render();state.textContent='Gateway status unavailable. '+error.message;}}
 finally{busy=false;probe.disabled=refresh.disabled=false;}
}
refresh.onclick=()=>load(false);probe.onclick=()=>load(true);filter.oninput=render;
key.addEventListener('input',clear);document.addEventListener('office-unlocked',()=>load(false));
document.addEventListener('atlas-seat',event=>{
 const id=event.detail?.id,seat=rows.find(s=>s.seat_id===id);
 selected.textContent=seat?`Selected ${seat.seat_id}: ${seat.model_route} · ${seat.state}`:'';
});
