// Playwright. Read-only visual-performance check on the local Office.
async page => {
 const errors=[];page.on('pageerror',error=>errors.push(error.message));
 await page.addInitScript(()=>{
  window.__towerDraw={instanced:0,plain:0};
  const wrap=(prototype,name,bucket)=>{
   if(!prototype?.[name])return;
   const original=prototype[name];
   prototype[name]=function(...args){window.__towerDraw[bucket]++;return original.apply(this,args)};
  };
  for(const prototype of [window.WebGL2RenderingContext?.prototype,window.WebGLRenderingContext?.prototype]){
   wrap(prototype,'drawElementsInstanced','instanced');
   wrap(prototype,'drawArraysInstanced','instanced');
   wrap(prototype,'drawElements','plain');
   wrap(prototype,'drawArrays','plain');
  }
 });
 await page.setViewportSize({width:1440,height:900});
 await page.goto('http://127.0.0.1:8766/office.html');
 if(await page.locator('#scene').isHidden())throw Error('WebGL is unavailable for this performance check');
 await page.evaluate(()=>{window.__towerDraw={instanced:0,plain:0}});
 await page.locator('#whole').click();
 const draws=await page.evaluate(()=>window.__towerDraw);
 if(draws.instanced<1)throw Error('Tower did not use an instanced draw: '+JSON.stringify(draws));
 if(draws.plain>160)throw Error('Tower still sends too many individual draws: '+JSON.stringify(draws));
 await page.locator('#scene').click({position:{x:440,y:390}});
 const selected=await page.locator('#level').innerText();
 if(!/^Level \d{2}$/.test(selected)||selected==='Level 01')
  throw Error('Picking an instanced floor did not enter its room: '+selected);
 const expansion=await page.evaluate(async()=>{
  const T=await import('/vendor/three/three.module.min.js');
  const {towerShellPlan,createTowerShell}=await import('/atlas-interiors.js');
  const designs=Array.from({length:100},(_,index)=>['Department '+index,'',0x81d0af]);
  const geometry=new T.BoxGeometry(),mesh=createTowerShell(T,geometry,towerShellPlan(designs,[],0));
  const scene=new T.Scene();scene.add(mesh,new T.HemisphereLight(0xffffff,0x444444,2));
  const camera=new T.OrthographicCamera(-50,50,80,-80,.1,500);
  camera.position.set(45,70,100);camera.lookAt(0,62,0);
  const renderer=new T.WebGLRenderer({canvas:document.createElement('canvas'),antialias:false});
  renderer.setSize(300,600);
  const began=performance.now();renderer.render(scene,camera);
  const result={instances:mesh.count,lastFloor:mesh.userData.floorByInstance.at(-1),
   calls:renderer.info.render.calls,ms:performance.now()-began};
  renderer.dispose();mesh.material.dispose();geometry.dispose();return result;
 });
 if(expansion.instances!==2200||expansion.lastFloor!==99||expansion.calls>2||expansion.ms>1500)
  throw Error('Hundred-floor shell failed the bounded render check: '+JSON.stringify(expansion));
 if(errors.length)throw Error('Tower page error: '+errors.join('; '));
 return {draws,selected,expansion};
}
