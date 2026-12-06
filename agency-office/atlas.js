import * as T from './vendor/three/three.module.min.js';
import {floorWorkload} from './floor-workload.js';
import {recordedHandoffs} from './handoff-timeline-data.js';
import {floors as floorDesigns,floorLandmarks,floorRoster,identity,interior,station,walkthroughFitout,towerShellPlan,createTowerShell,recolorTowerShell,loadDepartments,levelDirectory} from './atlas-interiors.js';
const $=id=>document.getElementById(id), departments=await loadDepartments(),floors=levelDirectory(departments);
$('scene').parentElement.append($('handoff-replay'));
const palette=[0xe9aa78,0x84b9b0,0x91aacc,0xc0ad80], shell=0x687d80, wood=0xb89977;
let f=0,mode='tower',seat=-1,ledger=null,angle=.48,renderer,focusAvatar=false,positions=[],staffNames={},projectFilter='';
const scene=new T.Scene(),camera=new T.OrthographicCamera(),eye=new T.PerspectiveCamera(54,1,.15,70),root=new T.Group(),ray=new T.Raycaster();
let walking=false,walkStop=0,walkFrame=0,walkPose=null,surfaceWidth=0,surfaceHeight=0;
let replayEvents=[],replayIndex=0,replayState='locked',replayProgress=0,replayFrame=0,replayCurve=null,replayLine=null,replayMarker=null;
let recordedCards=[],modelRoutes=[],recordedSeat=null,modelReplay=false,recordedGeometry=[];
let liveTaskState=null,liveFollow=false,liveSignature='';
const liveBanner=document.createElement('p');liveBanner.className='live-stage-banner';liveBanner.hidden=true;$('scene').parentElement.append(liveBanner);
function focusLiveSeat(){
 if(!liveFollow||!liveTaskState?.active||!liveTaskState.location)return;
 const target=liveTaskState.location;
 if(floorRoster(target.floor-1,departments)[target.index]?.id!==liveTaskState.seat)return;
 cancelAnimationFrame(replayFrame);replayState='paused';f=target.floor-1;seat=target.index;mode='room';walking=false;walkPose=null;focusAvatar=false;recordedSeat=liveTaskState.seat;ui();replayUI(false);
}
document.addEventListener('owner-follow-mode',e=>{liveFollow=Boolean(e.detail.enabled);focusLiveSeat();});
document.addEventListener('owner-live-state',e=>{
 const signature=JSON.stringify(e.detail);if(liveSignature===signature)return;liveSignature=signature;liveTaskState=e.detail;
 liveBanner.hidden=!liveTaskState.active;
 liveBanner.textContent=liveTaskState.active?(liveTaskState.location?.name||liveTaskState.stage)+' · '+(liveTaskState.isCalling?'Dispatched request in progress':liveTaskState.status==='Running'?'Dispatch authorized; connecting':liveTaskState.status)+' — other markers are saved evidence.':'';
 focusLiveSeat();build();
});
const recordLine=new T.LineBasicMaterial({color:0x86b9ae});
const routeButtons=[...document.querySelectorAll('[data-tour]')];
const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)');
const annex=()=>f>=floorDesigns.length;
const portraitAvailable=()=>Boolean(renderer)&&!annex()&&!(f===18&&seat>=18);
const inTour=()=>walking&&mode==='room'&&!focusAvatar&&!annex();
scene.background=new T.Color(0x213633);scene.add(root,new T.HemisphereLight(0xffefd6,0x8caaa0,2.1));
const sun=new T.DirectionalLight(0xffe6c6,2.7);sun.position.set(-12,23,14);scene.add(sun);
const bounce=new T.DirectionalLight(0x9ed6cd,1.1);bounce.position.set(13,10,-10);scene.add(bounce);
try{renderer=new T.WebGLRenderer({canvas:$('scene'),antialias:true});renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.28}catch{
 renderer=null;
 const viewport=$('scene').parentElement, fallback=document.createElement('p');
 fallback.className='atlas-fallback';fallback.textContent='3D is unavailable. Use the floor directory and staff register.';
 viewport.classList.add('atlas-text-only');viewport.append(fallback);
 $('scene').hidden=true;$('turn').disabled=true;
}
const geos={box:new T.BoxGeometry(),ball:new T.SphereGeometry(.5,16,12),tube:new T.CylinderGeometry(.5,.5,1,16)},mats=new Map(),plates=new Map(),plane=new T.PlaneGeometry(1,1);
let towerShell=null;
function shape(parent,type,x,y,z,w,h,d,color,tag){if(!mats.has(color))mats.set(color,new T.MeshStandardMaterial({color,roughness:.72}));const o=new T.Mesh(geos[type],mats.get(color));o.position.set(x,y,z);o.scale.set(w,h,d);o.userData=tag||{};parent.add(o);return o}
const box=(...a)=>shape(a[0],'box',...a.slice(1));
function label(title,note,accent,width,height){
 const key=title+':'+note+':'+accent;
 if(!plates.has(key)){
  const c=document.createElement('canvas');c.width=512;c.height=128;
  const t=c.getContext('2d');t.fillStyle='#182a26';t.fillRect(0,0,512,128);
  t.fillStyle='#'+accent.toString(16).padStart(6,'0');t.fillRect(0,0,9,128);
  t.fillStyle='#f3eee1';t.font='700 36px system-ui';t.fillText(title,30,53,460);
  t.fillStyle='#acc9bd';t.font='22px monospace';t.fillText(note,31,96,460);
  const texture=new T.CanvasTexture(c);texture.colorSpace=T.SRGBColorSpace;
  plates.set(key,new T.MeshBasicMaterial({map:texture,toneMapped:false}));
 }
 const mesh=new T.Mesh(plane,plates.get(key));mesh.scale.set(width,height,1);return mesh;
}
const roster=()=>floorRoster(f,departments);
const plainNames=()=>roster().map(item=>item.name);
const names=()=>roster().map(item=>staffNames[item.id]?staffNames[item.id]+' · '+item.name:item.name);
const visibleRuns=()=>ledger?.filter(run=>!projectFilter||run.project===projectFilter)??null;
function work(k){const id=roster()[k]?.id;return (visibleRuns()||[]).filter(r=>r.assigned_seats?.includes(id)&&(f!==18||r.status==='Consultant Room'))}
function deskSignal(k){const queue=work(k);return queue.some(r=>r.execution?.state==='Claimed')?'claim':queue.length?'queued':'idle'}
function avatar(x,z,k){
 const g=new T.Group(), person=new T.Group(), p=f===18?identity(k,11):identity(f,k);
 g.position.set(x,0,z);g.userData={seat:k};g.add(person);root.add(g);positions[k]=[x,z];
 person.scale.set(p.scale*p.stance,p.scale,p.scale);
 const make=(type,x0,y,z0,w,h,d,color)=>shape(person,type,x0,y,z0,w,h,d,color);
 const trousers=[0x304649,0x463e37,0x434c3b,0x6a6851][k%4],shirt=[0xdfcdbc,0xb6c4a0,0xd0d8c6][k%3];
 for(const a of [-1,1]){
  make('tube',a*.127,.49,0,.207,.72,.205,trousers);make('box',a*.127,.115,.074,.23,.17,.36,0x263a37);
  const arm=make('tube',a*.326,1.06,.02,.17,.55,.16,p.coat);arm.rotation.z=a*(p.style%2?.13:.24);
  make('ball',a*(p.style%2?.306:.366),.764,.04,.148,.165,.14,p.skin);
 }
 const tailored=[0,3,5,8,9].includes(p.style)||k>9||f>=18;
 make('ball',0,1.10,0,p.style===1?.71:.63,.735,.37,p.coat);
 if(tailored){
  make('box',0,1.24,.167,.178,.31,.043,shirt);
  for(const a of [-1,1]){
   const lapel=make('box',a*.113,1.27,.181,.074,.27,.046,p.coat);lapel.rotation.z=a*.28;
  }
 }else if(p.style===1||p.style===7){
  // Soft hood and drawstrings; silhouette is deliberately not another lapel jacket.
  make('ball',0,1.426,-.082,.46,.24,.34,p.coat);
  for(const a of [-1,1]){
   make('box',a*.07,1.28,.185,.021,.255,.022,shirt);
   make('ball',a*.07,1.16,.192,.032,.039,.028,shirt);
  }
  make('box',0,1.01,.176,.26,.092,.032,p.coat);
 }else if(p.style===2||p.style===6){
  make('box',0,1.245,.185,.27,.17,.029,p.accent);
  make('box',0,.995,.176,.245,.13,.036,shirt);
 }else{
  make('tube',0,1.43,0,.22,.11,.21,p.accent);
  make('box',.055,1.29,.19,.061,.233,.025,p.accent);
 }
 if(k===11||f>=18)make('box',0,1.19,.196,.064,.30,.027,p.accent);
 if(tailored)for(const dy of [1.035,1.14])make('ball',.095,dy,.199,.027,.027,.020,0xceb398);
 if(k===10)make('box',-.17,1.23,.207,.14,.08,.04,p.accent);
 make('tube',0,1.49,0,.154,.16,.14,p.skin);
 make('ball',0,1.728,.026,.39*p.face,.455,.356,p.skin);
 make('ball',0,1.635,.075,.296*p.face,.224,.28,p.skin);
 make('ball',0,1.718,.198,.062,.08,.06,p.skin);
 for(const a of [-1,1]){
  make('ball',a*.193,1.71,.016,.077,.113,.082,p.skin);
  make('ball',a*.086,1.768,.182,.062,.027,.024,0xf1edda);
  make('ball',a*.086,1.769,.194,.024,.025,.02,0x332c28);
  make('box',a*.086,1.807,.18,.067,.013,.028,p.hair);
 }
 make('box',0,1.656,.205,.083,.012,.014,0x815042);
 make('ball',0,1.872,-.023,.419,p.style===7?.13:.224,.394,p.hair);
 if([1,4,8].includes(p.style)){
  make('ball',-.155,1.765,-.064,.185,.315,.27,p.hair);
  if(p.style!==1)make('ball',.153,1.743,-.05,.17,.32,.23,p.hair);
 }
 if([2,5,9].includes(p.style))make('ball',p.style===5?.13:-.09,1.934,.05,.22,.11,.32,p.hair);
 if(p.style===6)make('ball',0,1.984,-.14,.18,.16,.19,p.hair);
 if([2,6,9].includes(p.style)||k===10){for(const a of [-1,1]){
  make('box',a*.081,1.78,.208,.10,.018,.025,0x354b46);
  make('box',a*.081,1.738,.208,.10,.014,.025,0x354b46);
  make('box',a*.13,1.759,.208,.013,.045,.025,0x354b46);
 }make('box',0,1.772,.21,.069,.015,.025,0x354b46)}
 if([3,5].includes(p.style))make('ball',0,1.604,.104,.22,.14,.21,p.hair);
 if(p.style===7){
  make('tube',0,1.905,0,.449,.076,.422,p.accent);
  make('box',0,1.89,.164,.338,.036,.242,p.accent);
 }
 const signal=deskSignal(k);
 shape(g,'tube',0,.025,0,.87,.045,.87,signal==='claim'?0xffbe71:signal==='queued'?0x75edaf:k===seat?0xa9d2e8:0x60796d);
 const placard=label(f===18?departments[k].toUpperCase():p.badge.toUpperCase(),p.role.toUpperCase(),p.accent,.74,.19);
 placard.position.set(0,.18,.54);g.add(placard);
}
function desk(x,z,k){
 const accent=floorDesigns[f][2], top=f===18?0x9e886e:wood;
 box(root,x,.81,z,1.53,.09,.88,top);
 for(const a of [-.63,.63])box(root,x+a,.41,z,.075,.8,.56,0x405e56);
 box(root,x,.5,z-.30,1.26,.43,.075,0x526d61);
 box(root,x,.94,z-.23,.068,.23,.068,shell);
 box(root,x,1.14,z-.23,.76,.43,.06,0x243b42);
 box(root,x,1.15,z-.191,.69,.34,.02,0x86a9a1);
 for(let row=0;row<3;row++)box(root,x-.10*(row%2),1.25-row*.082,z-.176,.49-row*.042,.018,.022,row===0?accent:0x3f635b);
 box(root,x,.87,z+.105,.53,.026,.22,0x2d4643);
 box(root,x+.55,.87,z-.08,.12,.028,.22,accent);
 if(k<10&&k%3===0)box(root,x-.54,.88,z+.12,.20,.05,.27,0xd9c899);
}
function currentReplay(){return replayEvents[replayIndex]||null}
function replayUI(syncCard=true){
 const event=currentReplay(),panel=$('handoff-replay');
 panel.dataset.state=!ledger?'locked':!event?'empty':replayState;
 panel.dataset.progress=String(Number(replayProgress.toFixed(3)));
 $('handoff-play').disabled=!event;
 $('handoff-next').disabled=replayEvents.length<2;
 $('handoff-play').textContent=replayState==='playing'?'Pause recorded handoff':'Play recorded handoff';
 $('handoff-replay-title').textContent=!ledger?'Unlock to replay recorded handoffs':!event?
  'No recorded tower handoffs yet':event.from_stage+' → '+event.to_stage;
 $('handoff-replay-detail').textContent=!ledger?'Unlock the Owner station to load recorded routes.':!event?
  'Only ledger-linked transitions between known tower desks appear here.':
  event.section+' · '+event.run_id+' · '+new Date(event.at).toISOString().replace('T',' ').replace('Z',' UTC')+
  ' · '+({playing:'Playing',paused:'Paused',finished:'Replay complete',reduced:'Reduced motion: route shown without animation'}[replayState]||'Ready to replay');
 if(syncCard&&modelReplay&&event?.cardId)document.dispatchEvent(new CustomEvent('recorded-replay-card',{detail:{cardId:event.cardId}}));
}
function setReplayProgress(progress){
 replayProgress=Math.max(0,Math.min(1,progress));
 $('handoff-replay').dataset.progress=String(Number(replayProgress.toFixed(3)));
 if(replayMarker&&replayCurve&&mode==='tower'){replayMarker.position.copy(replayCurve.getPoint(replayProgress));draw()}
}
function mountReplayGeometry(){
 const event=currentReplay();
 if(!event||!renderer)return;
 const start=new T.Vector3(event.from.x,event.from.y,event.from.z),end=new T.Vector3(event.to.x,event.to.y,event.to.z);
 const middle=new T.Vector3((start.x+end.x)/2,Math.max(start.y,end.y)+.9,4.35);
 replayCurve=new T.QuadraticBezierCurve3(start,middle,end);
 if(!replayLine)replayLine=new T.Line(new T.BufferGeometry(),new T.LineBasicMaterial({color:0xffd18c,linewidth:2}));
 replayLine.geometry.dispose();replayLine.geometry=new T.BufferGeometry().setFromPoints(replayCurve.getPoints(48));
 if(!replayMarker){replayMarker=new T.Mesh(geos.ball,new T.MeshStandardMaterial({color:0xffdfac,emissive:0xd98b30,emissiveIntensity:1.6}));replayMarker.scale.set(.36,.36,.36)}
 replayMarker.position.copy(replayCurve.getPoint(replayProgress));root.add(replayLine,replayMarker);
}
function build(){
 if(!renderer||annex()&&mode==='room')return;
 root.clear();positions=[];
 if(mode==='tower'){
  box(root,0,-.39,0,13,.75,8.4,0x546b62);
  box(root,0,-.08,0,11.3,.16,7.15,0xb5c0ad);
  const loads=new Map(floorWorkload(visibleRuns(),departments).map(row=>[row.section,row]));
  const plan=towerShellPlan(floorDesigns,floors.slice(0,floorDesigns.length).map(name=>loads.get(name)),f);
  if(!towerShell)towerShell=createTowerShell(T,geos.box,plan);
  else recolorTowerShell(T,towerShell,plan);
  root.add(towerShell);
  box(root,0,24.3,0,10.32,.42,6.27,0x9db09d);
  box(root,1.4,24.83,-.65,4.8,.75,2.5,0x4e6760);
  for(let i=0;i<4;i++)box(root,-3.66+i*.67,24.84,-1.6,.23,.75,1.85,0xc3b093);
  mountReplayGeometry();
 }else if(focusAvatar&&seat>=0){
  const accent=floorDesigns[f][2], base=floorDesigns[f][3];
  box(root,0,-.17,0,9,.33,6,base);
  box(root,0,1.13,-2.05,9,2.4,.18,0x405e56);
  for(let i=0;i<13;i++)box(root,-4.2+i*.68,1.12,-1.944,.038,2.16,.05,0x627d73);
  box(root,0,.44,-1.93,8.8,.038,.06,accent);
  box(root,0,1.88,-1.93,8.8,.038,.06,accent);
  const halo=shape(root,'tube',0,.015,0,1.9,.03,1.9,accent);halo.scale.set(1.9,.032,1.9);
  avatar(0,0,seat);
 }else{
  interior(f,root,{box,shape,label});
  const roster=names();
  (f===18?roster.slice(0,18):roster).forEach((_,k)=>{
   const [x,z]=station(f,k);
   desk(x,z,k);avatar(x+.2,z+.96,k);
  });
  if(inTour())walkthroughFitout(f,root,{box,label});
 }mountRecordedEvidence();draw()
}
function mountRecordedEvidence(){
 for(const geometry of recordedGeometry)geometry.dispose();recordedGeometry=[];
 if(!recordedCards.length&&!liveTaskState?.active)return;
 if(mode==='tower'){
  for(const route of modelRoutes){
   const a=new T.Vector3(route.from.x,route.from.y,route.from.z),b=new T.Vector3(route.to.x,route.to.y,route.to.z);
   const mid=new T.Vector3((a.x+b.x)/2,Math.max(a.y,b.y)+.65,4.35);
   const geometry=new T.BufferGeometry().setFromPoints(new T.QuadraticBezierCurve3(a,mid,b).getPoints(32));recordedGeometry.push(geometry);
   root.add(new T.Line(geometry,recordLine));
  }
  for(const card of recordedCards){if(!card.location)continue;
   const location=card.location,active=card.seat===recordedSeat;
   shape(root,'ball',(location.index-5.5)*.57,(location.floor-1)*1.25+.64,3.25,active?.38:.23,active?.38:.23,active?.38:.23,active?0xffd18c:0xa8d9bf,{recordedSeat:card.seat});
  }
 }else if(!focusAvatar){
  for(const card of recordedCards){if(card.location?.floor!==f+1)continue;
   const k=card.location.index,[x,z]=station(f,k),active=card.seat===recordedSeat;
   shape(root,'tube',x+.2,.075,z+.96,active?1.45:1.16,.055,active?1.45:1.16,active?0xffd18c:0xa8d9bf,{seat:k});
  }
  if(liveTaskState?.active&&liveTaskState.location?.floor===f+1){const [x,z]=station(f,liveTaskState.location.index);shape(root,'tube',x+.2,.12,z+.96,1.52,.07,1.52,liveTaskState.isCalling?0xffbe71:0xbba880,{seat:liveTaskState.location.index});}
 }
}
function selectRecordedSeat(id,cardId=null){
 const card=recordedCards.find(c=>c.id===cardId&&c.seat===id)||recordedCards.findLast(c=>c.seat===id);if(!card?.location)return;
 const target=card.location;
 if(floorRoster(target.floor-1,departments)[target.index]?.id!==id)return;
 cancelAnimationFrame(replayFrame);replayState='paused';recordedSeat=id;f=target.floor-1;seat=target.index;mode='room';walking=false;walkPose=null;focusAvatar=false;
 selectWorker(seat);ui();broadcastSeat(card.id);replayUI(false);
}
document.addEventListener('recorded-seat-focus',e=>selectRecordedSeat(e.detail.seat,e.detail.cardId));
document.addEventListener('recorded-evidence',e=>{
 recordedCards=e.detail.cards;modelRoutes=e.detail.routes;
 if(modelReplay&&recordedCards.length){cancelAnimationFrame(replayFrame);replayEvents=modelRoutes;replayIndex=0;replayProgress=0;replayState=modelRoutes.length?'ready':'empty';replayUI();}
 if(!recordedCards.length){recordedSeat=null;if(modelReplay){cancelAnimationFrame(replayFrame);modelReplay=false;replayEvents=recordedHandoffs(visibleRuns(),departments);replayIndex=0;replayState=replayEvents.length?'ready':'empty';replayUI();}}
 ui();
});
document.addEventListener('recorded-route-focus',e=>{
 if(!modelRoutes.length)return;
 cancelAnimationFrame(replayFrame);modelReplay=true;replayEvents=modelRoutes;replayIndex=Math.max(0,modelRoutes.findIndex(r=>r.cardId===e.detail.cardId));replayProgress=0;replayState='ready';
 mode='tower';walking=false;walkPose=null;focusAvatar=false;ui();replayUI();
});
function draw(){
 if(!renderer)return;
 const c=$('scene'),w=c.clientWidth,h=c.clientHeight;if(!w||!h)return;
 if(w!==surfaceWidth||h!==surfaceHeight){
  renderer.setSize(w,h,false);surfaceWidth=w;surfaceHeight=h;
 }
 if(inTour()&&walkPose){
  eye.aspect=w/h;
  eye.fov=Math.max(54,Math.min(76,38/eye.aspect));
  eye.position.copy(walkPose.position);eye.lookAt(walkPose.target);
  eye.updateProjectionMatrix();renderer.render(scene,eye);return;
 }
 const aspect=w/h, point=focusAvatar&&mode==='room'&&positions[seat], tower=mode==='tower';
 const span=tower?Math.max(31,16/aspect):point?Math.max(3.0,2.2/aspect):Math.max(14.4,21.5/aspect);
 const x=point?point[0]:0,z=point?point[1]:0,y=tower?12:point?1.12:.9;
 const d=point?14:45;
 Object.assign(camera,{left:-span*aspect/2,right:span*aspect/2,top:span/2,bottom:-span/2,near:.1,far:160});
 camera.position.set(x+d*Math.sin(angle),y+(tower?12:point?1.45:25),z+d*Math.cos(angle));
 camera.lookAt(x,y,z);camera.updateProjectionMatrix();renderer.render(scene,camera)
}
function stopPose(index){
 const farDesk=station(f,Math.min(4,roster().length-1));
 const views=[
  [[1.45,2.18,6.17],[.15,1.02,-2.8]],
  [[6.5,1.93,6.48],[5.4,.82,4.52]],
  [[farDesk[0]*.47,2.18,Math.min(4.35,farDesk[1]+2.65)],
   [farDesk[0]+.1,.95,farDesk[1]-.65]],
 ];
 const [position,target]=views[index].map(coord=>new T.Vector3(...coord));
 return {position,target};
}
function walkTo(index,animate=true){
 cancelAnimationFrame(walkFrame);
 walkStop=index;
 const next=stopPose(index), start=walkPose, began=performance.now();
 if(!start||!animate||reducedMotion.matches){walkPose=next;draw();return}
 function frame(now){
  if(!inTour())return;
  const fraction=Math.min(1,(now-began)/600);
  const ease=fraction*fraction*(3-2*fraction);
  walkPose={
   position:new T.Vector3().lerpVectors(start.position,next.position,ease),
   target:new T.Vector3().lerpVectors(start.target,next.target,ease),
  };
  draw();
  if(fraction<1)walkFrame=requestAnimationFrame(frame);
 }
 walkFrame=requestAnimationFrame(frame);
}
function showTour(){
 $('scene').hidden=!renderer||annex()&&mode==='room';
 $('tour-toggle').disabled=!renderer||annex();
 $('tour-toggle').setAttribute('aria-pressed',String(inTour()));
 $('tour-toggle').textContent=inTour()?'Back to floor map':'Walkthrough';
 $('tour-route').hidden=!inTour();
 $('turn').disabled=!renderer||inTour()||annex()&&mode==='room';
 $('scene').parentElement.classList.toggle('viewport-tour',inTour());
 for(const [index,b] of routeButtons.entries())b.setAttribute('aria-pressed',String(index===walkStop));
 if(inTour()){
  const captions=[
   'Arrive on '+floors[f]+'. Choose a stop, or click a worker to inspect that desk.',
   floorLandmarks[f][0]+' · '+floorLandmarks[f][1],
   'Workstations · Select a coworker to inspect their seat without changing their work.'
  ];
  if($('tour-caption').textContent!==captions[walkStop])$('tour-caption').textContent=captions[walkStop];
 }
}
function updateWayfinding(){
 let links=$('avatar-work');
 if(!links){links=document.createElement('nav');links.id='avatar-work';links.setAttribute('aria-label','Assigned work dossiers');$('details').after(links)}
 links.replaceChildren();
 if(ledger&&seat>=0)for(const run of work(seat)){
  const a=document.createElement('a');a.textContent='Open dossier · '+run.brief;a.href='#run-'+run.id;
  a.onclick=()=>document.getElementById('run-'+run.id)?.focus({preventScroll:true});links.append(a);
 }
 const [landmark,purpose]=floorLandmarks[f]||['Annex directory','Review seats and work here. This department has no modeled 3D interior.'];
 $('floor-landmark').textContent=landmark;$('floor-purpose').textContent=purpose;
 const register=$('portrait-register'), selected=roster()[seat];
 register.hidden=!focusAvatar||!selected;
 if(!register.hidden){
  const identityCode=f===18?'CEO':identity(f,seat).badge;
  register.textContent=(selected.section||floors[f]).toUpperCase()+' / '+identityCode.toUpperCase();
 }
}
function ui(){
 if(!portraitAvailable())focusAvatar=false;
 updateWayfinding();showTour();
 const n=names(), active=document.activeElement, focus=[...$('seats').children].indexOf(active);
 $('dept').textContent=floors[f];$('floor-specialty').textContent=floorDesigns[f]?.[1]||'ANNEX DIRECTORY';
 $('level').textContent=(renderer&&!(annex()&&mode==='room')?'':'Directory only · ')+(mode==='tower'?'Building section':focusAvatar?n[seat]:'Level '+String(f+1).padStart(2,'0'));
 $('portrait').disabled=seat<0||!portraitAvailable();$('portrait').textContent=focusAvatar?'Back to floor':'Focus avatar';
 $('seats').replaceChildren(...n.map((s,k)=>{
  const signal=deskSignal(k),b=button(s+(signal==='claim'?' · Claim held':signal==='queued'?' · Queued':''),()=>{
   seat=k;mode='room';selectWorker(k);ui();$('seats').children[k].focus({preventScroll:true});broadcastSeat();
  },seat===k);b.dataset.signal=signal;return b;
 }));
 if(focus>=0)$('seats').children[focus]?.focus({preventScroll:true});
 $('details').textContent=(n[seat]||'Floor register')+'\n'+(!ledger?'Unlock the console to view assignments.':seat<0?'Select a seat to inspect its assignments.':work(seat).map(r=>r.brief+' · '+r.status+(r.execution?.state==='Claimed'?' · Claim held':'')).join('\n')||'No open assignment.');
 [...$('directory').children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.floor===f));build();
}
function selectWorker(k){if(f!==18&&f!==19&&k<10){$('tower-section').value=floors[f];$('tower-seat').value=k+1}}
function button(name,fn,selected=false){const b=document.createElement('button');b.textContent=name;b.onclick=fn;b.setAttribute('aria-pressed',selected);return b}
function broadcastSeat(recordedCardId=null){
 const selected=roster()[seat]||null;
 recordedSeat=selected?.id||null;build();
 $('staff').dataset.selection=JSON.stringify(selected);
 document.dispatchEvent(new CustomEvent('atlas-seat',{detail:selected?{...selected,recordedCardId}:null}));
}
function floor(i){f=i;seat=-1;mode='room';walking=false;walkPose=null;focusAvatar=false;ui();broadcastSeat()}
for(let i=floors.length-1;i>=0;i--){if(!floors[i])continue;const b=button(String(i+1).padStart(2,'0')+'　'+floors[i],()=>floor(i));b.dataset.floor=i;$('directory').append(b)}
const projectLabel=document.createElement('label'),projectSelect=document.createElement('select'),projectNote=document.createElement('p');
projectLabel.className='floor-project-filter';projectLabel.textContent='PROJECT VIEW';
projectSelect.id='project-filter';projectSelect.setAttribute('aria-label','Filter tower by project');
projectLabel.append(projectSelect);projectNote.className='floor-project-note';
projectNote.textContent='Filters tower work only. Owner decisions remain global.';
$('directory').before(projectLabel,projectNote);
function projectChoices(){
 const projects=[...new Set((ledger||[]).map(run=>run.project).filter(value=>typeof value==='string'&&value))].sort((a,b)=>a.localeCompare(b));
 if(!projects.includes(projectFilter))projectFilter='';
 projectSelect.replaceChildren(new Option('All work',''),...projects.map(name=>new Option(name,name)));
 projectSelect.value=projectFilter;projectSelect.disabled=!ledger||!projects.length;
}
projectSelect.onchange=()=>{
 projectFilter=projectSelect.value;cancelAnimationFrame(replayFrame);
 replayEvents=recordedHandoffs(visibleRuns(),departments);replayIndex=0;replayProgress=0;
 replayState=replayEvents.length?'ready':'empty';ui();showFloorWorkload();replayUI();
};
function showFloorWorkload(){
 const rows=new Map(floorWorkload(visibleRuns(),departments).map(row=>[row.section,row]));
 for(const b of $('directory').children){
  let badge=b.querySelector('.floor-workload');
  if(!badge){badge=document.createElement('span');badge.className='floor-workload';b.append(badge)}
  const row=rows.get(floors[Number(b.dataset.floor)]);badge.textContent=row.label;
  b.dataset.load=row.claims?'claim':row.queued?'assigned':row.waiting?'waiting':'idle';
 }
}
const loadLegend=document.createElement('p');loadLegend.className='floor-load-legend';
loadLegend.textContent='Floor workload · assigned cases, not people online. Amber: claim held; green: assigned. Refresh for new ledger work.';
$('directory').before(loadLegend);showFloorWorkload();
document.addEventListener('ledger-update',()=>queueMicrotask(showFloorWorkload));
document.addEventListener('execution-update',()=>queueMicrotask(showFloorWorkload));
$('tower-section').replaceChildren(...departments.map(s=>new Option(s,s)));
$('whole').onclick=()=>{mode='tower';walking=false;walkPose=null;focusAvatar=false;ui()};$('inside').onclick=()=>floor(f);
$('handoff-play').onclick=()=>{
 const event=currentReplay();if(!event)return;
 if(replayState==='playing'){cancelAnimationFrame(replayFrame);replayState='paused';replayUI();return}
 mode='tower';walking=false;walkPose=null;focusAvatar=false;
 if(replayProgress>=1)setReplayProgress(0);
 if(reducedMotion.matches){replayState='reduced';ui();setReplayProgress(1);replayUI();return}
 replayState='playing';ui();replayUI();
 const began=performance.now()-replayProgress*2600;
 function frame(now){
  if(replayState!=='playing')return;
  setReplayProgress((now-began)/2600);
  if(replayProgress<1)replayFrame=requestAnimationFrame(frame);
  else{replayState='finished';replayUI()}
 }
 replayFrame=requestAnimationFrame(frame);
};
$('handoff-next').onclick=()=>{
 if(replayEvents.length<2)return;
 cancelAnimationFrame(replayFrame);replayIndex=(replayIndex+1)%replayEvents.length;
 replayState='ready';replayProgress=0;ui();replayUI();
};
$('portrait').onclick=()=>{if(seat<0||!portraitAvailable())return;mode='room';focusAvatar=!focusAvatar;ui()};
$('tour-toggle').onclick=()=>{
 if(!renderer||annex())return;
 if(inTour()){walking=false;walkPose=null}
 else{mode='room';walking=true;focusAvatar=false;walkTo(0,false)}
 ui();
};
for(const [index,control] of routeButtons.entries())control.onclick=()=>{if(inTour()){walkTo(index);showTour()}};
let anim=0;$('turn').onclick=()=>{cancelAnimationFrame(anim);const start=angle,t=performance.now();function step(now){const p=matchMedia('(prefers-reduced-motion: reduce)').matches?1:Math.min(1,(now-t)/450);angle=start+p*Math.PI/6;draw();if(p<1)anim=requestAnimationFrame(step)}anim=requestAnimationFrame(step)};
$('scene').onclick=e=>{if(!renderer)return;const r=e.target.getBoundingClientRect();ray.setFromCamera({x:(e.clientX-r.left)/r.width*2-1,y:1-(e.clientY-r.top)/r.height*2},inTour()?eye:camera);for(const hit of ray.intersectObjects(root.children,true)){let o=hit.object;const instanceFloor=o.userData.floorByInstance?.[hit.instanceId];if(Number.isInteger(instanceFloor))return floor(instanceFloor);while(o&&o!==root){if(o.userData.recordedSeat)return selectRecordedSeat(o.userData.recordedSeat);if(o.userData.floor!==undefined)return floor(o.userData.floor);if(o.userData.seat!==undefined)return $('seats').children[o.userData.seat].click();o=o.parent}}};
document.addEventListener('ledger-update',e=>{
 cancelAnimationFrame(replayFrame);ledger=e.detail;projectChoices();replayEvents=modelReplay?modelRoutes:recordedHandoffs(visibleRuns(),departments);
 replayIndex=0;replayProgress=0;replayState=!ledger?'locked':replayEvents.length?'ready':'empty';
 ui();replayUI();
});
document.addEventListener('seat-display-names',e=>{staffNames=e.detail;ui()});
document.addEventListener('seat-profile-saved',e=>{staffNames={...staffNames,[e.detail.seat_id]:e.detail.name};ui()});
document.addEventListener('execution-update',e=>{
 if(!ledger)return;
 let changed=false;
 for(const x of e.detail){
  const r=ledger.find(run=>run.id===x.id);
  if(r&&(r.execution?.state!==x.execution?.state||r.status!==x.status||String(r.assigned_seats)!==String(x.assigned_seats))){
   Object.assign(r,{execution:x.execution,status:x.status,assigned_seats:x.assigned_seats});changed=true;
  }
 }
 if(changed)ui();
});
const params=new URLSearchParams(location.search);
const startingFloor=Number(params.get('floor')), startingSeat=Number(params.get('seat'));
if(Number.isInteger(startingFloor)&&startingFloor>=1&&floors[startingFloor-1]){
 f=startingFloor-1;mode='room';
 if(Number.isInteger(startingSeat)&&startingSeat>=1&&startingSeat<=roster().length){
  seat=startingSeat-1;
  selectWorker(seat);
 }
}
new ResizeObserver(draw).observe($('scene'));projectChoices();ui();replayUI();broadcastSeat();
