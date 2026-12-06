import './seat-setup.js';
import {floors, floorRoster,loadDepartments,levelDirectory,departmentIndexToLevel} from './atlas-interiors.js';

const $=id=>document.getElementById(id);
const floor=$('elevator-floor'), seat=$('elevator-seat'), status=$('elevator-status'), key=$('owner-key');
const configure=$('elevator-configure'), enter=$('elevator-open');
const inventorySeats=$('inventory-seats'), inventorySelection=$('inventory-selection');
const currentFloor=()=>Number(floor.value);
const departments=await loadDepartments(), levels=levelDirectory(departments);
const roster=()=>floorRoster(currentFloor(),departments);
const title=text=>text.toLowerCase().replace(/\b[a-z]/g,c=>c.toUpperCase());
const pad=n=>String(n).padStart(2,'0');
let staff, unlocked=false, epoch=0;

function renderInventory(){
 const i=currentFloor(), items=roster(), isCouncil=i===18, isHead=i===19;
 $('inventory-floor-title').textContent=pad(i+1)+' / '+levels[i];
 $('inventory-context').textContent=isCouncil
  ? `Meeting room: these are the same ${departments.length} floor CEOs. An actual agenda invites only its selected departments; no new specialist identities are created here.`
  : isHead ? 'One Head-Chef and three dedicated portfolio managers. Coordination recommendations do not grant execution, access, or spending. Only Amo accepts planning decisions.'
  : 'Ten worker addresses, one Observer, one floor CEO. Worker specialties and actual traffic are unknown until assigned and measured.';
 inventorySeats.replaceChildren(...items.map((item,k)=>{
  const li=document.createElement('li'), button=document.createElement('button');
  li.dataset.inventorySeat=item.id;
  button.type='button';button.textContent=item.id;
  button.setAttribute('aria-label','Select '+item.id);
  button.setAttribute('aria-pressed',seat.value===String(k)?'true':'false');
  button.addEventListener('click',()=>{seat.value=String(k);selectSeat()});
  li.append(button);
  return li;
 }));
 selectSeat();
}
function selectSeat(){
 configure.disabled=seat.value==='';
 const item=seat.value===''?null:roster()[Number(seat.value)];
 inventorySelection.textContent=item
  ? item.id+' · '+item.role+' · address only; key and model access are separate.'
  : 'No seat selected. Floor overview is available in the separate Tower.';
 for(const li of inventorySeats.children){
  li.firstElementChild.setAttribute('aria-pressed',String(li.dataset.inventorySeat===item?.id));
 }
 showStatus();
}

function downloadInventory(){
 const records=[...departments.flatMap((_,i)=>floorRoster(departmentIndexToLevel(i),departments)),...floorRoster(19,departments)];
 const lines=['# Amo Office seat inventory','',
  'Source: current local department directory. These are addressable Office seats, not active AI agents or model-provider keys.',
  'Traffic, individual instructions, credentials and confidential-data access are unknown in this export.',
  'Floor 19 reuses invited floor CEOs; it adds no identities. Floor 20 has one Head-Chef and three dedicated portfolio managers.','',
  '| Seat ID | Home floor | Role | Meeting |','| --- | --- | --- | --- |'];
 for(const item of records){
  const home=item.section?departmentIndexToLevel(departments.indexOf(item.section))+1:20;
  lines.push('| `'+item.id+'` | '+pad(home)+' · '+(item.section||'Head-Chef Engine')+' | '+item.role+' | '+
   (item.role==='Section CEO'?'Floor 19 if invited':item.id.startsWith('office/')?'Floor 20':'—')+' |');
 }
 lines.push('','Current route: eligible text-only work can receive a bounded local Qwen draft; critical, financial, or unsupported-capability work is manual-only. No cloud fallback.','');
 const url=URL.createObjectURL(new Blob([lines.join('\n')],{type:'text/markdown;charset=utf-8'}));
 const link=document.createElement('a');link.href=url;link.download='amo-office-seat-inventory.md';link.click();
 setTimeout(()=>URL.revokeObjectURL(url),1000);
}
$('inventory-download').addEventListener('click',downloadInventory);

function showStatus(){
 const item=seat.value===''?null:roster()[Number(seat.value)], saved=item&&staff?.seats.get(item.id);
 status.textContent=staff
  ? item ? (staff.names[item.id]||item.name)+' · Seat key '+(saved?.credential||'not issued') : 'Choose a seat to configure it.'
  : unlocked?'Owner desk unlocked.':'Floor visits are open. Seat setup requires the Owner key.';
}
function setFloor(){
 const i=currentFloor();
 $('elevator-specialty').textContent=title(floors[i]?.[1]||'Annex directory');
 $('elevator-indicator').setAttribute('visibility',i<20?'visible':'hidden');
 $('elevator-indicator').setAttribute('transform','translate(0 '+((19-Math.min(i,19))*19.55).toFixed(2)+')');
 $('elevator-level-label').textContent='F.'+pad(i+1);
 $('elevator-floor-readout').textContent=pad(i+1);
 seat.replaceChildren(new Option('Floor overview',''),
  ...roster().map((item,k)=>new Option(item.name,String(k))));
 seat.value=i===18?'':'0';
 renderInventory();
}
floor.addEventListener('change',setFloor);
seat.addEventListener('change',selectSeat);
enter.onclick=()=>{
 const params=new URLSearchParams({floor:String(currentFloor()+1)});
 if(seat.value!=='')params.set('seat',String(Number(seat.value)+1));
 window.open('/office.html?'+params,'amoRobotOffice','popup=yes,width=1140,height=850,resizable=yes,scrollbars=yes');
};
configure.onclick=()=>{
 if(seat.value==='')return;
 if(!unlocked){key.focus();status.textContent='Unlock the Owner desk, then return to this seat.';return}
 const item=roster()[Number(seat.value)];
 if(item)document.dispatchEvent(new CustomEvent('seat-setup-open',{detail:item}));
};
document.addEventListener('lobby-locked',()=>{++epoch;staff=null;unlocked=false;showStatus()});
document.addEventListener('lobby-unlocked',async()=>{
 unlocked=true;showStatus();
 const age=++epoch;
 try{
  const response=await fetch('/api/office',{method:'POST',
   headers:{'X-Office-Owner':key.value,'Content-Type':'application/json'},
   body:JSON.stringify({action:'agent-directory'})});
  if(!response.ok)throw Error('Owner staff directory is unavailable.');
  const data=await response.json();
  if(age!==epoch)return;
  staff={seats:new Map(data.seats.map(s=>[s.id,s])),names:data.names||{}};
  document.dispatchEvent(new CustomEvent('lobby-directory',{detail:{seats:data.seats,names:staff.names,departments}}));
  showStatus();
 }catch(error){if(age===epoch){status.textContent=error.message;document.dispatchEvent(new Event('lobby-directory-failed'))}}
});
document.addEventListener('seat-profile-saved',e=>{
 if(!staff)return;
 staff.names[e.detail.seat_id]=e.detail.name;
 document.dispatchEvent(new CustomEvent('lobby-directory',{detail:{seats:[...staff.seats.values()],names:staff.names,departments}}));
 showStatus();
});
floor.replaceChildren(...levels.flatMap((name,i)=>[new Option(pad(i+1)+' · '+name,String(i))]));
floor.disabled=false;seat.disabled=false;enter.disabled=false;
setFloor();
