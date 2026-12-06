// Playwright. Run only on a disposable v27+ source copy with the 100-department rehearsal configuration.
async page=>{
 const p=await page.context().newPage();
 const base='http://127.0.0.1:8767', errors=[];
 p.on('pageerror',error=>errors.push(error.message));
 const check=(condition,message)=>{if(!condition)throw Error(message)};
 try{
  const configured=await (await p.request.get(base+'/departments.json')).json();
  check(configured.length===100&&configured[99]==='Scale Test 100','Use the dedicated scale fixture');
  const owner=async(action,fields={})=>{
   const r=await p.request.post(base+'/api/office',{
    headers:{'X-Office-Owner':'disposable-browser-owner',Origin:base},data:{action,...fields}
   });
   check(r.ok(),action+' failed: '+r.status());return r.json();
  };
  const {seats}=await owner('agent-directory');
  check(seats.length===1201&&new Set(seats.map(s=>s.id)).size===1201,'Roster count or identity mismatch');
  check(seats.every(s=>s.credential==='not issued'),'Scale fixture must not issue seat keys');
  const a=await owner('tower-start',{section:'Scale Test 100',seat:10,brief:'Synthetic scope check'});
  const b=await owner('tower-start',{section:'Scale Test 099',seat:10,brief:'Synthetic neighbor scope check'});
  const {runs}=await owner('list');
  const scope=id=>runs.find(r=>r.id===id).assigned_seats.join();
  check(scope(a.id)==='scale-test-100/worker-10'&&scope(b.id)==='scale-test-099/worker-10','Incorrect assignment scope');
  await p.goto(base);
  const elevator=p.locator('#elevator-floor');
  await elevator.locator('option[value="101"]').waitFor({state:'attached'});
  check(await elevator.locator('option').count()===102,'Missing elevator addresses');
  await elevator.selectOption('101');
  await p.locator('[data-inventory-seat="scale-test-100/worker-10"]').waitFor();
  await p.locator('#owner-key').fill('disposable-browser-owner');
  await p.locator('#owner-key').press('Enter');
  const floor=p.locator('#desk-search select').first();
  await floor.locator('option[value="102"]').waitFor({state:'attached'});
  await floor.selectOption('102');
  await p.getByLabel('Search workers and work',{exact:true}).fill('scale test');
  await p.locator('.desk-search-result').first().waitFor();
  check(await p.locator('.desk-search-result').count()===12,'Floor 102 should return just its 12 seats');
  const result=p.getByRole('link',{name:'scale-test-100/worker-10',exact:true});
  check(await result.getAttribute('href')==='/office.html?floor=102&seat=10','Search worker deep link mismatch');
  await p.goto(base+'/office.html?floor=102&seat=10');
  await p.locator('#directory button[data-floor="101"]').waitFor();
  check(await p.locator('#directory button').count()===102,'Incomplete Robot Office directory');
  check(await p.locator('#dept').textContent()==='Scale Test 100','Deep link opened the wrong department');
  check(await p.locator('#seats button[aria-pressed=true]').textContent()==='Worker 10','Deep link opened the wrong seat');
  check(await p.locator('#directory [data-floor="18"]').textContent().then(s=>s.includes('Consultant Room')),'Floor 19 moved');
  check(await p.locator('#directory [data-floor="19"]').textContent().then(s=>s.includes('Head-Chef Engine')),'Floor 20 moved');
  await p.locator('#directory [data-floor="18"]').click();
  check(await p.locator('#seats button').count()===100,'Council register must reuse all 100 CEO identities');
  check(!errors.length,errors.join('; '));
  return '100 departments, 1,201 seats, 102 addresses, original meetings, scoped search and deep link passed';
 }finally{await p.close()}
}
