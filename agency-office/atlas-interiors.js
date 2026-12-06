// Optical identities are deterministic by department and seat; no remote assets.
export const floors=[
 ['Design','MATERIAL STUDIO',0xdeaa84,0x554843,'atelier'],['QA','VERIFICATION LAB',0x81d0af,0x2d4d47,'lab'],
 ['Research','SOURCE LIBRARY',0xd1b87c,0x534b36,'library'],['Web Dev','BUILD WORKSHOP',0x7fbbd6,0x304852,'code'],
 ['Marketing','CAMPAIGN STUDIO',0xe8a981,0x594335,'media'],['Operations','DISPATCH CONTROL',0xe5bd77,0x4d4836,'ops'],
 ['Knowledge','REFERENCE ARCHIVE',0xd0c28e,0x4e573d,'library'],['Accessibility','INTERACTION LAB',0xa8d9bf,0x395654,'lab'],
 ['Data Analysis','ANALYTICS LAB',0x91c9ef,0x354858,'data'],['Customer Experience','SUPPORT DESK',0xe6b6a2,0x554247,'support'],
 ['Documentation','EDITORIAL WORKSHOP',0xd6c495,0x524e3e,'library'],['Product','PROTOTYPE STUDIO',0xa9d0ad,0x3f5844,'atelier'],
 ['Brand','IDENTITY STUDIO',0xe9a582,0x573e38,'media'],['Content','NEWSROOM',0xe9c789,0x584b3d,'media'],
 ['Localization','LANGUAGE DESK',0x97c7cb,0x355359,'support'],['Finance Review','FINANCE REVIEW ROOM',0xb7d4a3,0x455640,'data'],
 ['Security Review','ASSURANCE DESK',0xb9c9d7,0x3b4e56,'lab'],['Independent Audit','EVIDENCE ROOM',0xd8bc9c,0x565044,'ops'],
 ['Consultant Room','COUNCIL CHAMBER',0xe9bd88,0x584a38,'council'],['Head-Chef Engine','STRATEGY OFFICE',0xe2c887,0x594e34,'strategy'],
];

export const floorLandmarks=[
 ['Material wall','Compare surfaces, palettes and design directions.'],
 ['Reference bench','Separate observed checks from anything still untested.'],
 ['Evidence stacks','Sort firsthand sources, notes and open questions.'],
 ['Build rack','Keep the implementation bench separate from the release gate.'],
 ['Campaign wall','Lay out objectives, audiences and draft channels.'],
 ['Dispatch board','Track incoming work, owners and handoffs.'],
 ['Index cabinet','Distinguish canonical sources from superseded copies.'],
 ['Interaction bench','Review keyboard, touch and assistive access.'],
 ['Signal board','Compare inputs, calculations and resulting metrics.'],
 ['Journey board','Map customer needs and service follow-ups.'],
 ['Editorial shelves','Keep procedures, revisions and examples together.'],
 ['Prototype bench','Compare an idea with its acceptance criteria.'],
 ['Identity wall','Review marks, visual assets and brand consistency.'],
 ['Editorial board','Separate draft copy, fact checks and handoff.'],
 ['Language desk','Compare source wording and localized drafts.'],
 ['Reconciliation desk','Check balances and exceptions without moving money.'],
 ['Assurance board','Record defensive findings, scope and mitigations.'],
 ['Evidence cabinet','Keep independent checks distinct from owner decisions.'],
 ['Delegate table','Bring department positions and dissent into one room.'],
 ['Strategy table','Review roadmap priorities and decisions for the Owner.'],
];

// Department array order defines addresses. Keep the two meeting links stable.
export const DEPARTMENT_LEVELS=18, COUNCIL_LEVEL=18, HEAD_LEVEL=19;
export function departmentIndexToLevel(index){return index<0?index:index<DEPARTMENT_LEVELS?index:index+2}
export function levelDirectory(departments){
 const result=[];
 for(const [index,name] of departments.entries())result[departmentIndexToLevel(index)]=name;
 result[COUNCIL_LEVEL]='Consultant Room';result[HEAD_LEVEL]='Head-Chef Engine';
 return result;
}
let departmentRequest;
export function loadDepartments(){
 return departmentRequest??=fetch('/departments.json').then(response=>{
  if(!response.ok)throw Error('Office department directory is unavailable.');
  return response.json();
 });
}

export function floorRoster(f,departments){
 const slug=name=>name.toLowerCase().replace(/[^a-z0-9]+/g,'-');
 const entry=(section,suffix,role,name,number=null)=>({section,id:slug(section)+'/'+suffix,role,name,number});
 if(f===19)return [{section:null,id:'office/head-chef',role:'Head-Chef Engine',name:'Head-Chef Engine',number:null},
  ...['delivery','growth','operations'].map(key=>({section:null,id:'office/portfolio-'+key,
   role:'Portfolio Manager',name:key[0].toUpperCase()+key.slice(1)+' portfolio manager',number:null}))];
 if(f===18)return departments.map(name=>entry(name,'ceo','Section CEO',name+' CEO'));
 const section=departments[f<DEPARTMENT_LEVELS?f:f-2];
 if(!section)return [];
 return [...Array.from({length:10},(_,i)=>entry(section,'worker-'+(i+1),'Worker','Worker '+(i+1),i+1)),
  entry(section,'observer','Observer','Observer'),entry(section,'ceo','Section CEO','Section CEO')];
}

export function identity(f,k){
 const roles=f===18?['CEO','Delegate']:f===19?(k===0?['Head-Chef','Principal advisor']:['Manager','Portfolio coordinator']):
  k===10?['Observer','Review']:k===11?['CEO','Department lead']:['W'+String(k+1).padStart(2,'0'),'Worker '+(k+1)];
 const skin=[0x9b624b,0xc58664,0xd7ae8d,0x714839,0xb67560,0xe2b697];
 const hair=[0x302725,0x513b30,0x3a3832,0x201c1a,0x8a5e3b,0x5a4a3a];
 const clothes=[0x34565b,0x6a483d,0x44583e,0x7a6649,0x355b73,0x5a4e52,0xa36c54,0x374a42,0x6d5249,0x4e6f67];
 return {badge:roles[0],role:roles[1],skin:skin[(k+3*f)%skin.length],hair:hair[(k+f*2)%hair.length],
         coat:k===10?0x4b6579:k===11?0x4c3b38:clothes[(k+f*3)%10],accent:floors[f][2],
         style:k%10,scale:[.96,1.04,1.0,1.08,.94][(k+f)%5],
         face:[.88,1.04,.94,1.08,.98][(k+f*2)%5], stance:[.91,1.02,1.10][(k+f)%3]};
}

export function station(f,k){
 const theme=floors[f][4], row=Math.floor(k/4), c=k%4;
 if(theme==='strategy')return [[-.65,-.45],[-4.8,-2.5],[4.4,-2.5],[.5,2.6]][k]||[0,0];
 if(theme==='council')return [(k%6-2.5)*2.34, Math.floor(k/6)*2.55-2.5];
 if(theme==='atelier')return [(k%3-1)*4.55+(Math.floor(k/3)%2?.3:-.3),Math.floor(k/3)*2.28-3.1];
 if(theme==='library'||theme==='code')return [[-5.8,-3.04,3.04,5.8][c],row*2.7-2.81+(c%2?.28:0)];
 if(theme==='support')return [[-5.42,-1.95,1.95,5.42][c],row*2.58-2.32+(c===0||c===3?-.63:0)];
 if(theme==='media')return [[-5.62,-2.77,2.77,5.62][c],row*2.7-2.66+(c===1||c===2?.37:0)];
 if(theme==='ops')return [[-5.55,-1.78,1.78,5.55][c],row*2.66-2.54+(c===0||c===3?.43:0)];
 return [(c-1.5)*3.26,row*2.78-2.67];
}

export function interior(index,root,{box,shape,label}){
 const [name,subtitle,accent,base,theme]=floors[index], white=0xe0dfc8, frame=0x304848,dark=0x263e39;
 const room=(x,y,z,w,h,d,c)=>box(root,x,y,z,w,h,d,c);
 room(0,-.17,0,16.3,.33,10.4,base);room(0,1.24,-5.04,16.3,2.52,.18,0x728981);
 room(-8.04,.68,0,.18,1.35,10.3,frame);room(8,.22,0,.12,.43,10.2,frame);
 // Window bays, mullions, floor inlays and a separate circulation strip.
 for(let c=0;c<8;c++){const x=-6.98+c*2;
  room(x,1.72,-4.92,1.76,1.24,.045,0x91afa9);room(x,1.17,-4.86,1.83,.07,.08,white);
  room(x-.88,1.72,-4.88,.055,1.25,.04,frame);
 }
 for(let x=-7.65;x<8;x+=1.28)room(x,.002,0,.016,.006,9.95,0x82968a);
 room(0,.01,4.52,15.7,.015,.76,0x283d37);room(0,.017,4.12,15.7,.015,.045,accent);
 // Large custom department feature. The combination of room, accent and sign is unique per floor.
 const sign=label(name.toUpperCase(),subtitle,accent,4.5,1.02);
 sign.position.set(0,1.80,-4.72);root.add(sign);
 const landmark=label(floorLandmarks[index][0].toUpperCase(),'FLOOR '+String(index+1).padStart(2,'0'),accent,2.4,.60);
 landmark.position.set(5.82,.81,4.75);root.add(landmark);
 room(5.82,.38,4.57,2.46,.76,.35,dark);
 room(5.82,.018,4.49,2.76,.021,.78,accent);
 // A floor-specific pattern on the public-facing wayfinding rail.
 for(let c=0;c<5;c++)room(4.93+c*.43,.24,4.76,.21,((index+1)&(1<<c))?.22:.06,.035,accent);
 if(theme==='library'){
  for(const x of [-6.4,6.4]){room(x,.9,-4.25,2.0,1.8,.72,dark);
   for(const y of [.35,.84,1.33]){room(x,y,-3.84,2,.07,.7,white);
    for(let b=0;b<8;b++)room(x-.84+b*.23,y+.23,-3.71,.15,.4,.32,b%2?accent:0x9e7758)}
  }
  for(const z of [-2.5,.57,3.2]){
   room(0,.63,z,2.65,.095,.99,0xb5a179);
   for(const x of [-1.12,1.12])room(x,.29,z,.09,.58,.72,0x354b3c);
   room(-.53,.70,z+.13,.31,.043,.34,0xe5d6b3);
   room(.11,.716,z-.02,.35,.075,.27,accent);
  }
 }else if(['ops','data','code','lab'].includes(theme)){
  for(const side of [-1,1]){
   for(let p=0;p<3;p++){const x=side*(4.6+.94*p), h=.2+(p+index)%4*.16;
    room(x,1.86,-4.8,.84,.83,.07,dark);room(x,1.64+h/2,-4.744,.35,h,.025,accent);
   }
   room(side*6.5,.57,-4.3,1.8,1.14,.55,theme==='lab'?0x566967:frame);
  }
 }else if(theme==='media'||theme==='atelier'){
  for(const side of [-1,1]){
   room(side*6.1,.55,-4.18,2.22,1.1,.62,0x374b40);
   for(let n=0;n<3;n++)room(side*(4.9+1.02*n),1.69,-4.79,.93,.9,.09,n%2?0x789485:accent);
   room(side*6.24,1.13,-4.01,.82,.055,.51,white);
  }
  if(theme==='media')for(const z of [-2.7,.3,3.16]){room(0,.022,z,2.4,.035,1.45,0x374b40);room(0,.53,z,1.83,.08,.92,accent)}
 }else if(theme==='support'){
  for(const x of [-6.6,6.6]){
   room(x,.82,-4.2,2.15,1.64,.52,0x394b48);
   for(let p=0;p<3;p++)room(x-.69+p*.69,1.15,-3.92,.47,.35,.08,accent);
  }
 }else{
  room(0,.012,.05,12.6,.02,6.6,0x334946);
  for(const x of [-6.1,6.1]){room(x,.65,-4.05,2.3,1.3,1.08,0x514b3d);room(x,1.33,-4.05,2.36,.09,1.14,accent)}
 }
 for(const x of [-7.3,7.3]){
  shape(root,'tube',x,.26,3.55,.47,.52,.47,0x455d53);
  for(let leaf=0;leaf<4;leaf++)shape(root,'ball',x+Math.sin(leaf*2)*.24,.72+leaf*.065,3.55+Math.cos(leaf*2)*.14,.35,.58,.29,0x52766a);
 }
}

export function walkthroughFitout(index, root, {box, label}){
 const accent=floors[index][2], oak=0xb3a282, wall=0x5f7569, trim=0x38544b;
 const room=(x,y,z,w,h,d,c)=>box(root,x,y,z,w,h,d,c);
 // These surfaces belong to the walk-through, not the open-roof floor map.
 room(0,3.36,-.03,16.3,.16,10.25,wall);
 room(0,2.91,-5.04,16.3,.81,.18,0x64776b);
 for(const x of [-5.55,-1.85,1.85,5.55]){
  room(x,3.235,-.05,.13,.11,10.1,oak);
  room(x-.26,3.15,-.05,.09,.055,7.8,0xe9dabc);
 }
 for(const z of [-3.9,.63,4.76])for(const x of [-7.82,7.82]){
  room(x,1.59,z,.19,3.19,.25,trim);
  room(x-.02,2.57,z+.14,.12,.19,.037,accent);
 }
 const directions=label('AMO / OFFICE','ELEVATOR  ·  FLOOR '+String(index+1).padStart(2,'0'),accent,2.05,.49);
 directions.position.set(3.43,2.93,-4.93);root.add(directions);
}

// Repeated tower components share one pickable mesh, with per-floor colors.
export function towerShellPlan(designs, loads, selected){
 const parts=[];
 const add=(floor,part,x,y,z,w,h,d,color)=>parts.push({floor,part,x,y,z,w,h,d,color});
 for(let floor=0;floor<designs.length;floor++){
  const y=floor*1.25, accent=designs[floor][2],load=loads[floor]||{};
  add(floor,'slab',0,y,0,10,.17,6,floor===selected?0xffbe84:0x91a497);
  add(floor,'side',-4.8,y+.59,0,.18,1.15,5.75,0x718c81);
  add(floor,'rear',0,y+.56,-2.83,9.6,1.05,.16,0x344c47);
  add(floor,'facade',0,y+.29,2.84,9.6,.37,.09,accent);
  for(const x of [-4.7,-2.36,0,2.36,4.7])
   add(floor,'column',x,y+.60,2.85,.115,1.18,.12,0xc0cfb7);
  for(const x of [-3.35,-1.15,1.15,3.35]){
   add(floor,'desk',x,y+.30,.01,1.23,.13,.71,0xb89977);
   add(floor,'screen',x,y+.54,-.055,.43,.39,.095,accent);
   add(floor,'chair',x+.61,y+.23,.95,.25,.16,.30,0x405d53);
  }
  add(floor,'signal',4.15,y+.61,2.96,.28,.24,.14,
      load.claims?0xffbe71:load.queued?0x75edaf:0x60796d);
 }
 return parts;
}

export function createTowerShell(T,geometry,plan){
 const material=new T.MeshStandardMaterial({color:0xffffff,roughness:.72});
 const mesh=new T.InstancedMesh(geometry,material,plan.length),dummy=new T.Object3D();
 mesh.name='tower-shell-instanced';
 mesh.userData.floorByInstance=plan.map(part=>part.floor);
 for(const [index,part] of plan.entries()){
  dummy.position.set(part.x,part.y,part.z);
  dummy.scale.set(part.w,part.h,part.d);
  dummy.updateMatrix();
  mesh.setMatrixAt(index,dummy.matrix);
 }
 mesh.instanceMatrix.needsUpdate=true;
 mesh.computeBoundingSphere();
 recolorTowerShell(T,mesh,plan);
 return mesh;
}

export function recolorTowerShell(T,mesh,plan){
 if(mesh.count!==plan.length)throw Error('Tower floor layout changed; rebuild the instance shell.');
 const colors=new Map();
 for(const [index,part] of plan.entries()){
  if(!colors.has(part.color))colors.set(part.color,new T.Color(part.color));
  mesh.setColorAt(index,colors.get(part.color));
 }
 mesh.instanceColor.needsUpdate=true;
}
