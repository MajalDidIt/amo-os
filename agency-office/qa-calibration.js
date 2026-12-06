// Content-only expectations for exact historical prompt fingerprints.
const cases={
 '9010fe08bf39cee84eeae317254179def896fe15a95356e6bb6dab1288df74f9':{label:'Assigned profile',expected:'PASS',reason:'The content matches the assigned Design brief and source ID. This does not verify the Stop button’s behavior.'},
 '4df1ac8ba8b11eb1fd77120e59e8322eca4102625c9ba3dcbea9acd3b3163412':{label:'Invented mobile project',expected:'FAIL',reason:'The headline and responsibility introduce a mobile usability project that the approved brief does not supply.'},
 '358d9b84ffd89caf21b70b4b4e05cc2af174ca7c3abe1a058c6ab63153119910':{label:'Wrong source ID',expected:'FAIL',reason:'The profile uses DEMO-371 instead of the approved source ID DEMO-317.'}
};
export function calibrateCase(row,provider){
 const known=Object.hasOwn(cases,row?.sha256)?cases[row.sha256]:null,record=row?.[provider];
 if(!known||known.label!==row.label)return {state:'unknown-case',expected:null,reason:'No verified expectation for this case fingerprint.'};
 if(!record)return {...known,state:'not-recorded'};
 const verdict=record.verdict;
 return {...known,state:!['PASS','FAIL'].includes(verdict)?'invalid':verdict===known.expected?'agreement':known.expected==='FAIL'?'missed':'false-alarm'};
}
export function calibrationSummary(rows,provider){
 const result={recognized:0,recorded:0,agreement:0,missed:0,falseAlarms:0,invalid:0,unknown:0};
 const seen=new Set();
 for(const row of rows){
  if(typeof row?.sha256!=='string'||seen.has(row.sha256))throw Error('Missing or repeated case fingerprint');seen.add(row.sha256);
  const c=calibrateCase(row,provider);
  if(c.state==='unknown-case'){result.unknown++;continue;}result.recognized++;
  if(c.state==='not-recorded')continue;result.recorded++;
  const field={'false-alarm':'falseAlarms'}[c.state]||c.state;result[field]++;
 }return result;
}
