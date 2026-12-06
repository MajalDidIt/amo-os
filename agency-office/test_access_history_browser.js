// Playwright. A synthetic Design seat in the disposable office only.
async page=>{
 const base='http://127.0.0.1:8767';
 await page.goto(base+'/office.html?floor=1&seat=7');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 const seat=page.locator('#seat-access');
 const click=name=>seat.getByRole('button',{name,exact:true}).click();
 for(const [a,b] of [['Issue seat key','Confirm issue'],['Rotate seat key','Confirm rotate'],['Revoke seat key','Confirm revoke']]){
   await click(a);await click(b);
   if(b!=='Confirm revoke')await click('Hide key');
 }
 await seat.getByRole('button',{name:'View access history'}).click({timeout:2000});
 const log=seat.getByRole('region',{name:'Seat access history'});
 await log.getByText('revoked',{exact:true}).waitFor();
 const events=await log.locator('li strong').allTextContents();
 if(events.join(',')!=='revoked,rotated,issued')throw Error('Incorrect access timeline: '+events);
 if(await log.locator('time[datetime]').count()!==3)throw Error('Event dates missing');
 await page.locator('#office-key').fill('');
 if(await log.count())throw Error('Access history remained visible after lock');
 return 'Owner inspected three ordered access events; locking cleared them.';
}
