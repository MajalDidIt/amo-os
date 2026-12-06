// Playwright. Keyboard users can bypass the 20-floor directory to reach Owner work.
async page=>{
 await page.goto('http://127.0.0.1:8767/office.html');
 await page.keyboard.press('Tab');
 const first=await page.evaluate(()=>({text:document.activeElement?.textContent?.trim(),href:document.activeElement?.getAttribute('href')}));
 if(first.href!=='#office-station'||!first.text?.includes('Skip to Owner work console'))throw Error('Office has no first-tab skip route to Owner work');
 const top=await page.locator('.office-skip').evaluate(element=>element.getBoundingClientRect().top);
 if(top<0)throw Error('Focused skip route is not visible');
 await page.keyboard.press('Enter');
 if(!(await page.locator('#office-station').evaluate(element=>element===document.activeElement)))throw Error('Skip route did not focus the Owner work console');
 return 'First Tab offers a visible route past the floor directory into Owner work.';
}
