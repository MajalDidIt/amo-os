import {node} from './profile-view.js';

async function readFile(file,limit){
 if(!file || !/\.md$/i.test(file.name)||file.size>limit)throw Error('Choose a small UTF-8 .md file.');
 return new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer()).replace(/\r\n/g,'\n');
}
export async function attachment(form){
 const file=form.querySelector('input[type=file]')?.files?.[0];
 if(!file)return {};
 const note=await readFile(file,6400);
 if(!note.trim()||[...note.trim()].length>1600)throw Error('The approved note must have 1–1,600 characters.');
 return {markdown_note:note};
}
export function reportHistory(run){
 const box=node('details','','tester-panel'),reports=run.markdown_reports||[];
 box.append(node('summary','Assignment notebook · '+reports.length+' report'+(reports.length===1?'':'s')));
 if(run.markdown_note)box.append(node('small','Owner-selected Markdown note'),node('pre',run.markdown_note));
 for(const r of reports)box.append(node('small',r.seat+' · '+r.stage+' · '+r.at),node('pre',r.text));
 return box;
}
export function notebook(task,request,{readOnly=false}={}){
 const box=node('details','','tester-panel'),download=node('button','Download .md'),commit=node('button','Append my report'),
  file=node('input'),label=node('label','Edited notebook file'),status=node('p','');
 Object.assign(file,{type:'file',accept:'.md,text/markdown'});label.append(file);
 download.type=commit.type='button';status.setAttribute('role','status');
 box.append(node('summary','Assignment notebook'),node('p',readOnly?
   'Download the approved Markdown for reference. Reports can be submitted after this order is released.':
   'Download the Markdown file. Append your findings under “My new report”, choose the edited file, then submit. This does not advance the job. Keep downloaded copies private.'),download);
 if(!readOnly)box.append(label,commit);
 box.append(status);
 const call=(operation,extra={})=>request('notebook',{id:task.id,revision:task.revision,operation,...extra});
 async function run(fn){
  download.disabled=commit.disabled=true;status.textContent='';
  try{await fn()}catch(e){if(box.isConnected)status.textContent=e.message}
  finally{download.disabled=commit.disabled=false}
 }
 download.onclick=()=>run(async()=>{
  const sheet=await call('read');if(!box.isConnected)return;
  const url=URL.createObjectURL(new Blob([sheet.markdown],{type:'text/markdown;charset=utf-8'})),a=node('a');
  a.href=url;a.download=sheet.filename;a.click();setTimeout(()=>URL.revokeObjectURL(url),2000);
  status.textContent='Current notebook downloaded.';
 });
 commit.onclick=()=>run(async()=>{
  const edited=await readFile(file.files[0],320000);if(!box.isConnected)return;
  const sheet=await call('read');if(!box.isConnected)return;
  if(!edited.startsWith(sheet.markdown))throw Error('The original notebook must be unchanged. Download the latest copy and append your report.');
  const result=await call('report',{base:sheet.base,report:edited.slice(sheet.markdown.length)});
  if(box.isConnected){file.value='';status.textContent='Report '+result.number+' filed · still at '+result.status+'.'}
 });
 return box;
}
