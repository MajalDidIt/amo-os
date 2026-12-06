(()=>{
const floors={1:'Design',2:'QA',19:'Consultant Room',20:'Head-Chef Engine'};
const tower=document.querySelector('#building'),room=document.querySelector('#room'),label=document.querySelector('#floor-name'),seat=document.querySelector('#seat-name');
function select(i){
 const name=floors[i], section=i<3, people=section?[...Array.from({length:10},(_,k)=>'Worker '+(k+1)),'Observer','Manager','Section CEO']:i===19?['Design CEO','QA CEO']:i===20?['Head-Chef Engine']:[];
 label.textContent='Floor '+String(i).padStart(2,'0')+' / '+(name||'Reserved');seat.textContent=name?'Select a seat to inspect its role.':'Unassigned floor · no agents or integrations.';room.replaceChildren();
 for(const b of tower.children)b.setAttribute('aria-pressed',String(+b.dataset.floor===i));
 for(const [k,p] of people.entries()){const b=document.createElement('button');b.className='avatar';b.style.setProperty('--coat',['#a8b990','#cb916e','#829cb1','#c4b183'][k%4]);b.innerHTML='<i aria-hidden="true"><em></em><b></b><u></u></i><span></span>';b.lastChild.textContent=p;b.onclick=()=>{seat.textContent=name+' / '+p+' · roster seat, not a running model';if(section&&k<10){document.querySelector('#tower-section').value=name;document.querySelector('#tower-seat').value=k+1}};room.append(b)}
}
for(let i=20;i>=1;i--){const b=document.createElement('button');b.dataset.floor=i;b.textContent=String(i).padStart(2,'0')+'　'+(floors[i]||'—');b.onclick=()=>select(i);tower.append(b)}select(1);
})();
