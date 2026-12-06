import {officeRequest} from './office-request.js';
export function routeFields(data,seat){
 if(!data||data.seat_id!==seat||typeof data.model_route!=='string'||!data.model_route.trim())throw Error('Binding identity unavailable');
 const checked=typeof data.checked_at==='string'&&Number.isFinite(Date.parse(data.checked_at))?new Date(data.checked_at).toLocaleString():'Not recorded';
 return [['Model route',data.model_route],['Catalog evidence',typeof data.state==='string'?data.state:'Unknown'],['Catalog checked at',checked],
  ['Quality boundary','Catalog authentication does not prove generation quality.'],
  ['Task access','A separate seat credential and assignment scope are required.'],
  ['Tool access','Saved skills and plugins are references; only explicit connector grants apply.']];
}
const node=(tag,text='')=>Object.assign(document.createElement(tag),{textContent:text});
export function seatRoute(root,getKey){
 const status=node('p','Open a seat to read route evidence.'),body=node('dl');status.setAttribute('role','status');root.append(status,body);
 let generation=0;
 function clear(){generation++;body.replaceChildren();status.textContent='Open a seat to read route evidence.';}
 async function read(seat){
  const age=++generation,key=getKey();body.replaceChildren();status.textContent='Reading this seat’s server-side binding…';
  if(!key){clear();return;}
  try{
   const response=await officeRequest('/api/office/omniroute?seat_id='+encodeURIComponent(seat),{headers:{'X-Office-Owner':key},cache:'no-store'},5000);
   if(age!==generation||key!==getKey())return;
   if(!response.ok)throw Error('Route unavailable');
   const fields=routeFields(response.data,seat);
   for(const [label,value]of fields)body.append(node('dt',label),node('dd',value));
   status.textContent='Saved binding evidence only. No provider request, key issuance or execution approval.';
  }catch(error){if(age===generation&&key===getKey()){body.replaceChildren();status.textContent='Route evidence unavailable. No route or permission was changed. Close and reopen this seat to retry.';}}
 }
 return {read,clear};
}
