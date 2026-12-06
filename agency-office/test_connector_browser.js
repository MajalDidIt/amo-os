// Playwright. Requires a disposable localhost:8767 server and Amo's existing Graphify snapshot.
async page=>{
 const origin='http://127.0.0.1:8767', errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto(origin+'/office.html');
 await page.locator('#directory').getByRole('button',{name:/^03.*Research/}).click();
 await page.locator('#seats').getByRole('button',{name:'Worker 1',exact:true}).click();
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.getByRole('button',{name:'Open office',exact:true}).click();
 await page.getByRole('button',{name:'Configure seat',exact:true}).click();
 const modal=page.getByRole('dialog',{name:/research\/worker-1/});
 await modal.getByText('Seat setup revision 0.',{exact:true}).waitFor();
 const connector=modal.getByRole('region',{name:'Graphify relationships'});
 const grant=connector.getByRole('button',{name:'Grant Graphify for this seat',exact:true});
 if(!(await grant.isDisabled()))throw Error('Unverified snapshot should not be grantable');
 await connector.getByRole('button',{name:'Verify graph snapshot'}).click();
 await connector.getByText(/Snapshot verified · No seat grant/).waitFor();
 await grant.click();
 await connector.getByText(/Seat grant active/).waitFor();
 const post=(path,body,headers)=>page.evaluate(async ({path,body,headers})=>{
  const res=await fetch(path,{method:'POST',headers:{...headers,'Content-Type':'application/json'},body:JSON.stringify(body)});
  return {status:res.status,result:await res.json()};
 },{path,body,headers});
 const owner={'X-Office-Owner':'disposable-browser-owner'};
 const issue=await post('/api/office',{action:'agent-issue',seat_id:'research/worker-1'},owner);
 const order=await post('/api/office',{action:'work-start',template:'research-source',worker_seat:1,qa_seat:3,
  brief:'Read a project-snapshot relationship.',source:{subject:'Graph audit',source_title:'Sample brief',
   source_date:'2026-03-01',source_text:'Only approved graph metadata is allowed.'}},owner);
 if(issue.status!==200||order.status!==200)throw Error('Could not create disposable worker and work');
 const auth={Authorization:'Bearer '+issue.result.token};
 const claim=await post('/api/agents/v1/execution',{operation:'claim',id:order.result.id,revision:0},auth);
 if(claim.status!==200)throw Error('Could not claim the graph review');
 const tool={tool:'graphify.relationships',topic:'task-lifecycle',id:order.result.id,revision:claim.result.revision,claim:claim.result.claim};
 const result=await post('/api/agents/v1/tool',tool,auth);
 if(result.status!==200||!result.result.links.length)throw Error('Approved worker did not receive any graph relationships');
 await connector.getByRole('button',{name:'Revoke seat grant'}).click();
 await connector.getByText(/Snapshot verified · No seat grant/).waitFor();
 if((await post('/api/agents/v1/tool',tool,auth)).status!==403)throw Error('Revoked worker could still read the snapshot');
 if(errors.length)throw Error(errors.join('; '));
 return 'Owner verified, scoped and revoked; worker called the real adapter with its own API key and claim';
}
