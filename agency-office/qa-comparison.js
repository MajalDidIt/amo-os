import {officeRequest} from './office-request.js';
import {calibrateCase,calibrationSummary} from './qa-calibration.js';
const node=(tag,text='',cls='')=>Object.assign(document.createElement(tag),{textContent:text,className:cls});
const root=document.querySelector('#qa-results');
async function load(){
 try{
  const response=await officeRequest('/qa-comparison.json',{cache:'no-store'},5000);
  if(!response.ok||!Array.isArray(response.data.rows))throw Error('Unavailable');
  const {model,rows}=response.data,score=calibrationSummary(rows,'qwen');root.replaceChildren();
  const overview=node('section','','qa-calibration-summary');
  overview.append(node('h3','Recorded verdict calibration'),node('p',score.agreement+' verdict agreements · '+score.missed+' missed defect'+(score.missed===1?'':'s')+' · '+score.falseAlarms+' false alarms · '+score.invalid+' invalid responses.'),
   node('p',score.recognized+' recognized synthetic cases; '+score.recorded+' recorded Qwen responses; '+score.unknown+' unknown fingerprints. This is not a general accuracy score, creativity ranking or evidence of audience engagement.'),
   node('p','Recorded model: '+model+'. Test date and token usage were not recorded. No model is run from this page.'));
  root.append(overview);
  for(const row of rows){
   const card=node('article','','health-card qa-calibration-case'),c=calibrateCase(row,'qwen');card.dataset.calibration=c.state;
   card.append(node('h3',row.label));
   card.append(node('p',({'agreement':'Verdict agrees with the content expectation','missed':'Missed defect — recorded PASS is not a correct result','false-alarm':'False alarm — recorded FAIL disagrees with the content expectation','invalid':'Recorded response has no valid verdict','not-recorded':'No recorded Qwen result','unknown-case':'Unscored — case expectation is not verified'})[c.state],'qa-calibration-result'),node('p',(c.expected?'Expected '+c.expected+': ':'')+c.reason),node('p','Recorded verdict: '+(row.qwen?.verdict||'Not recorded')));
   const explanation=node('details');explanation.append(node('summary','Original model explanation'),node('p',row.qwen?.finding||'Not recorded'));card.append(explanation);
   const other=calibrateCase(row,'gpt');card.append(node('p',!row.gpt?'GPT comparison: no recorded result. This panel does not authorize or run provider calls.':'Recorded GPT verdict: '+(row.gpt?.verdict||'Unknown')+' · '+other.state));
   root.append(card);
  }
 }catch(error){root.textContent='Saved calibration unavailable. No benchmark or worker ranking can be inferred.';}
}
load();
