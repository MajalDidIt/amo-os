// Playwright. Fresh disposable fixture on 127.0.0.1:8767 only.
async page => {
 const base='http://127.0.0.1:8767', errors=[];
 page.on('pageerror',error=>errors.push(error.message));
 await page.goto(base+'/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-key').focus();
 await page.keyboard.press('Tab');
 if(await page.evaluate(()=>document.activeElement?.id)!=='office-open')
  throw Error('Tab did not reach Open office');
 const style=await page.locator('#office-open').evaluate(element=>{
  const s=getComputedStyle(element);
  return {color:s.color,background:s.backgroundColor,image:s.backgroundImage,size:parseFloat(s.fontSize)};
 });
 if(style.color!=='rgb(237, 251, 255)'||style.background!=='rgb(8, 61, 87)'||
    style.image!=='none'||style.size>=18.66)
  throw Error('Specified opaque normal-text color pair no longer matches rendered button');
 await page.keyboard.press('Enter');
 await page.locator('#office-panel').waitFor({state:'visible'});
 const ownerHeader={'X-Office-Owner':'disposable-browser-owner'};
 const post=(path,body,headers=ownerHeader)=>page.evaluate(async ({path,body,headers})=>{
  const response=await fetch(path,{method:'POST',headers:{...headers,'Content-Type':'application/json'},
   body:JSON.stringify(body)});
  const data=await response.json();if(!response.ok)throw Error(data.error);return data;
 },{path,body,headers});
 const keys={};
 for(const seat_id of ['accessibility/worker-1','accessibility/observer','qa/worker-3'])
  keys[seat_id]=(await post('/api/office',{action:'agent-issue',seat_id})).token;
 const form=page.locator('#work-commission');
 await form.getByLabel('Work template').selectOption('accessibility-audit');
 for(const [label,value] of Object.entries({
  'Audit title':'Open office button check',
  'Approved screen or control':'Open office button',
  'Approved keyboard action':'Tab from launch key, then Enter to unlock',
  'Specified text color (#RRGGBB)':'#edfbff',
  'Specified background color (#RRGGBB)':'#083d57',
  'Text class: normal or large':'normal'
 }))await form.getByLabel(label).fill(value);
 await form.getByLabel('Department brief').fill('Report the observed keyboard path and measured button contrast in this disposable Office.');
 await form.getByRole('button',{name:'Commission department work'}).click();
 await page.getByRole('heading',{name:'Keyboard and contrast audit · Worker'}).waitFor();
 const desk=await page.context().newPage();
 desk.on('pageerror',error=>errors.push(error.message));
 async function login(seat){
  await desk.goto(base+'/seat-desk.html');
  await desk.getByLabel('Seat key').fill(keys[seat]);
  await desk.getByRole('button',{name:'Open seat'}).click();
  await desk.getByRole('heading',{name:'Keyboard and contrast audit',exact:true}).waitFor();
 }
 await login('accessibility/worker-1');
 for(const [label,value] of Object.entries({
  'Screen or control observed':'Open office button',
  'Keyboard action tested':'Tab from launch key, then Enter to unlock',
  'Actual keystrokes, one per line':'Focus launch key.\nPress Tab to focus Open office.\nPress Enter.',
  'Observed result and evidence':'Tab focused #office-open; Enter revealed #office-panel on disposable port 8767.',
  'Keyboard outcome: pass or fail':'pass',
  'Specified text color (#RRGGBB)':'#edfbff',
  'Specified background color (#RRGGBB)':'#083d57',
  'Text class: normal or large':'normal',
  'Contrast ratio x 1000, truncated':'10930',
  'Contrast outcome: pass or fail':'pass',
  'Finding and impact':'No keyboard or text contrast failure in this sampled state; this is not a full-page audit.',
  'Remedy or independent next check':'Check hover, focus and high-contrast states; test the full journey with VoiceOver.'
 }))await desk.getByLabel(label).fill(value);
 await desk.getByLabel('Decision note').fill('Recorded actual keyboard activation and computed opaque colors in the disposable browser.');
 await desk.getByRole('button',{name:'Send to Observer'}).click();
 await desk.getByText('Sent to Observer.').waitFor();
 await login('accessibility/observer');
 await desk.getByLabel('Decision note').fill('Forward the exact observed report to independent QA.');
 await desk.getByRole('button',{name:'Send to independent QA'}).click();
 await desk.getByText('Sent to Independent QA.').waitFor();
 await login('qa/worker-3');
 await desk.getByText('10', {exact:false}).first().waitFor();
 await desk.getByLabel('Decision note').fill('Keyboard path and rendered colors were independently observed in the disposable browser; ratio agrees with source pair. This is a sampled control only.');
 await desk.getByRole('button',{name:'Pass review'}).click();
 await desk.getByText('Sent to Section CEO.').waitFor();
 await page.getByRole('button',{name:'Refresh work ledger'}).click();
 await page.getByRole('heading',{name:'Keyboard and contrast audit · Section CEO'}).waitFor();
 await desk.close();
 if(errors.length)throw Error(errors.join('; '));
 return 'Real Tab/Enter activation and rendered opaque color pair → Accessibility report → Observer → independent QA → CEO';
}
