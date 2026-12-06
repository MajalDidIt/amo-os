const panel = document.querySelector('#seat-access');
const ownerKey = document.querySelector('#office-key');
const el = (tag, text) => Object.assign(document.createElement(tag), {textContent:text});
let seats, selected=JSON.parse(document.querySelector('#staff').dataset.selection||'null'), confirmation, busy = false, fault = '', generation = 0, secretTimer;

const request = async action => {
  const res = await fetch('/api/office', {
    method:'POST', cache:'no-store',
    headers:{'X-Office-Owner':ownerKey.value,'Content-Type':'application/json'},
    body:JSON.stringify(action),
  });
  const data = await res.json();
  if (!res.ok) throw Error(data.error || 'Owner console unavailable.');
  return data;
};
const button = (text, fn) => {
  const b = el('button', text);
  b.type = 'button';
  b.onclick = fn;
  return b;
};
const selection = () => selected && seats?.find(s => s.id === selected.id);

function historyControl(s){
  const box=el('div',''),view=el('section',''),list=el('ol',''),notice=el('p','');
  view.setAttribute('aria-label','Seat access history');notice.setAttribute('role','status');
  let cursor=null;
  const load=async()=>{
    const age=generation; more.disabled=true;notice.textContent='Reading access events…';
    try{
      const log=await request({action:'agent-history',seat_id:s.id,before:cursor});
      if(age!==generation||!box.isConnected||log.seat_id!==s.id)return;
      for(const row of log.events){
        const li=el('li',''),date=new Date(row.timestamp),when=el('time',date.toLocaleString());
        when.dateTime=row.timestamp;li.append(el('strong',row.event),' · ',when);list.append(li);
      }
      cursor=log.next_before;more.hidden=!cursor;
      notice.textContent=list.children.length?'Newest first · '+list.children.length+' recorded.':'No access events recorded for this seat.';
    }catch(error){if(box.isConnected&&age===generation){notice.textContent=error.message;more.hidden=false}}
    finally{more.disabled=false}
  };
  const more=button('Load access events',load), show=button('View access history',()=>{
    show.remove();view.append(el('h4','Seat access history'),list,notice,more);box.append(view);load();
  });
  box.append(show);return box;
}

function render() {
  clearTimeout(secretTimer);
  panel.replaceChildren(el('small', 'SEAT ACCESS'));
  if (!selected) {
    panel.append(el('p', 'Select a department seat, portfolio manager, or Head-Chef.'));
    return;
  }
  const s = selection();
  if (!s) {
    panel.append(el('p', fault || 'Unlock the owner console to manage this seat.'));
    return;
  }
  const state = el('span', {'issued':'Issued','expired':'Expired','revoked':'Revoked','retired':'Retired','not issued':'Not issued'}[s.credential]);
  state.className = 'seat-state';
  state.dataset.state = s.credential;
  panel.append(el('code', s.id), state,
    el('p', 'Read assigned work and submit a review decision. No provider or owner access.'));
  if (s.credential==='retired') {
    panel.append(el('p','Historical seat only. Keys cannot be issued again.'),historyControl(s));
    return;
  }
  if (s.expires_at) panel.append(el('p', 'Key expires '+new Date(s.expires_at).toLocaleString()+'.'));
  panel.append(button('Configure seat',()=>document.dispatchEvent(new CustomEvent('seat-setup-open',{detail:s}))));
  panel.append(historyControl(s));
  if (fault) panel.append(el('p', fault));
  if (busy) {
    panel.append(el('p', 'Updating access…'));
    return;
  }
  const confirm = (kind, title) => button(title, () => {confirmation=kind; fault=''; render()});
  if (confirmation) {
    const verb = confirmation;
    panel.append(el('p', verb === 'issue' ? 'The key is shown once.' : 'The existing key will stop working immediately.'),
      button('Confirm '+verb, () => change(s,verb)),
      button('Cancel', () => {confirmation=null; render()}));
  } else {
    panel.append(confirm(s.credential==='issued'?'rotate':'issue',s.credential==='issued'?'Rotate seat key':'Issue seat key'));
    if (s.credential==='issued' || s.credential==='expired') panel.append(confirm('revoke','Revoke seat key'));
  }
}

async function change(s, verb) {
  const id = s.id, began = generation;
  confirmation = null;
  busy = true;
  render();
  let token;
  try {
    const result = await request({action:verb==='revoke'?'agent-revoke':'agent-issue',seat_id:id});
    s.credential = result.credential;
    s.expires_at = result.expires_at || null;
    if (began === generation) token = result.token;
  } catch (e) {
    if (began === generation) fault=e.message;
  } finally {
    busy=false;
    render();
  }
  if (!token) return;
  const field = document.createElement('input');
  field.id='seat-key-once';
  field.type='password';
  field.readOnly=true;
  field.autocomplete='off';
  field.setAttribute('aria-label','One-time seat key');
  field.value=token;
  const note = el('p','Save this key in your local secret store. It disappears when you leave this seat or after 90 seconds.');
  panel.append(note, field,
    button('Reveal key', () => {field.type=field.type==='password'?'text':'password'}),
    button('Copy key', async () => {
      try {await navigator.clipboard.writeText(field.value); note.textContent='Copied. Clear your clipboard after saving.'}
      catch {field.type='text'; field.select(); note.textContent='Clipboard unavailable. Select and copy the key manually.'}
    }),
    button('Hide key', render));
  token=undefined;
  secretTimer=setTimeout(render, 90000);
}

document.addEventListener('atlas-seat', e => {
  const unchanged = JSON.stringify(selected) === JSON.stringify(e.detail);
  if (unchanged) return;
  selected=e.detail; ++generation; confirmation=null; fault=''; render();
});
document.addEventListener('office-unlocked', async () => {
  const key = ownerKey.value;
  try {
    const result = await request({action:'agent-directory'});
    if (ownerKey.value === key) {seats=result.seats; render();document.dispatchEvent(new CustomEvent('seat-display-names',{detail:result.names||{}}))}
  } catch (e) {
    if (ownerKey.value === key) {fault=e.message; seats=null; render()}
  }
});
ownerKey.addEventListener('input', () => {
  ++generation; seats=null; confirmation=null; fault=''; render();
  document.dispatchEvent(new CustomEvent('seat-display-names',{detail:{}}));
});
render();
