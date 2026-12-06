const labels={empty:'Nothing waiting',offline:'Connection unknown',unauthorized:'Access denied',returned:'Returned for work',stopped:'Run stopped',locked:'Locked'};

export function statePanel(kind,title,detail){
 const panel=document.createElement('section');
 panel.className='office-state';panel.dataset.kind=kind;panel.dataset.label=labels[kind]||kind;
 panel.setAttribute('role','status');
 const heading=document.createElement('h3'),body=document.createElement('p');
 heading.textContent=title;body.textContent=detail;panel.append(heading,body);
 return panel;
}

export function markState(element,kind,message){
 element.classList.add('office-state');element.dataset.kind=kind;element.dataset.label=labels[kind]||kind;
 element.textContent=message;
}

export function clearState(element){
 element.classList.remove('office-state');delete element.dataset.kind;delete element.dataset.label;
}
