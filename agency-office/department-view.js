import {node} from './profile-view.js';

export function editor(spec, initial={}) {
  const section=node('div','','contract-fields');
  for(const [key,[title,type,limit]] of Object.entries(spec)){
    const field=node(['block','lines','numbers'].includes(type)?'textarea':'input');
    const value=initial[key];
    Object.assign(field,{name:key,required:type!=='optional_line',value:Array.isArray(value)?value.join('\n'):value??''});
    if(field.tagName==='TEXTAREA'){
      field.rows=type==='block'?3:4;
      if(type==='block')field.maxLength=limit;
    }else if(type==='integer'){
      Object.assign(field,{type:'number',step:'1',min:-20000000,max:20000000});
    }else if(type==='date'){field.type='date'}
    else field.maxLength=limit;
    const label=node('label',title);
    if(field.tagName==='TEXTAREA')label.className='wide';
    label.append(field);section.append(label);
  }
  return section;
}

function integer(text) {
  if(!/^-?\d+$/.test(text))throw Error('Use whole numbers only.');
  const value=Number(text);
  if(!Number.isSafeInteger(value))throw Error('One of the numbers is too large.');
  return value;
}

export function readFields(spec, formData){
  return Object.fromEntries(Object.entries(spec).flatMap(([key,[,type]])=>{
    const raw=String(formData.get(key)??'').trim();
    if(type==='optional_line'&&!raw)return [];
    if(type==='integer')return [[key,integer(raw)]];
    if(type==='lines'||type==='numbers'){
      const entries=raw.split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
      return [[key,type==='numbers'?entries.map(integer):entries]];
    }
    return [[key,raw.replace(/\r\n/g,'\n')]];
  }));
}

function fieldValue(key,value){
  if(Array.isArray(value)){
    const list=node('ol');
    for(const entry of value)list.append(node('li',String(entry)));
    list.dataset.artifactField=key;
    return list;
  }
  const content=node('p',String(value),'artifact-text');content.dataset.artifactField=key;return content;
}

function sourceView(contract, source) {
  const box=node('details','','artifact-sources');
  box.append(node('summary','Approved source packet'));
  const grid=node('dl');
  for(const [key,[label,type]] of Object.entries(contract.source)){
    if(type==='optional_line'&&!Object.hasOwn(source,key))continue;
    const value=node('dd');
    value.append(fieldValue(key,source[key]));
    grid.append(node('dt',label),value);
  }
  box.append(grid);return box;
}

function localPage(content) {
  const page=node('div','','artifact-local-page');
  page.append(node('small','INTERACTIVE PREVIEW / LOCAL ONLY'),node('h3',content.headline),node('p',content.intro));
  const action=node('button',content.action_label), detail=fieldValue('sections',content.sections);
  action.type='button';detail.hidden=true;action.setAttribute('aria-expanded','false');
  action.onclick=()=>{detail.hidden=!detail.hidden;action.setAttribute('aria-expanded',String(!detail.hidden))};
  page.append(action,detail);return page;
}

function evidenceTable(contract,content) {
  // A single supplied source in the initial contract; table scrolls within the card.
  const wrap=node('div','','artifact-table-wrap'), table=node('table','','artifact-table');
  const keys=['source_title',...('source_date' in content?['source_date']:[]),'excerpt'];
  const head=node('thead'), labels=node('tr'), body=node('tbody'), row=node('tr');
  for(const key of keys){
    const th=node('th',contract.fields[key][0]);th.scope='col';
    const data=node('td');data.append(fieldValue(key,content[key]));
    labels.append(th);row.append(data);
  }
  head.append(labels);body.append(row);table.append(head,body);wrap.append(table);
  return {element:wrap,keys};
}

export function artifactPreview(artifact,contract,source){
  const view=node('section','','department-artifact');
  view.setAttribute('aria-label',contract.label);
  view.classList.add('artifact-'+contract.layout);
  const header=node('div','','artifact-heading');
  header.append(node('small',contract.section+' / VERSION '+artifact.number),
                node('strong',source.subject),node('code',artifact.version.slice(0,12)));
  view.append(header);
  if(contract.layout==='page'){
    view.append(localPage(artifact.content));
  }else{
    const data=node('dl','','artifact-content');
    let special=[];
    if(contract.layout==='evidence'){
      const table=evidenceTable(contract,artifact.content);
      special=table.keys;view.append(table.element);
    }
    for(const [key,[label]] of Object.entries(contract.fields)){
      if(special.includes(key))continue;
      const dd=node('dd');dd.append(fieldValue(key,artifact.content[key]));
      data.append(node('dt',label),dd);
    }
    view.append(data);
  }
  view.append(sourceView(contract,source));
  return view;
}
