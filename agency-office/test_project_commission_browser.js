// Owner forms must persist optional project context, not merely display a filter for API-only labels.
async page => {
 await page.goto('http://127.0.0.1:8767/office.html');
 await page.locator('#office-key').fill('disposable-browser-owner');
 await page.locator('#office-open').click();
 await page.locator('#tower-project').fill('Agency North');
 await page.locator('#tower-brief').fill('Review the landing screen.');
 await page.locator('#tower-start').click();
 await page.locator('#office-runs').getByText('Project · Agency North').waitFor();
 await page.locator('#profile-commission [name=project]').fill('Agency South');
 await page.locator('#profile-commission [name=name]').fill('Nima');
 await page.locator('#profile-commission [name=profile_role]').fill('Designer');
 await page.locator('#profile-commission [name=brief]').fill('Draft Nima profile.');
 await page.locator('#profile-commission button[type=submit]').click();
 await page.locator('#office-runs').getByText('Project · Agency South').waitFor();
 if(!await page.locator('#project-filter option').getByText('Agency South').count())
  throw Error('New project not offered in tower filter');
 return 'Owner section and profile forms persist project context and update the tower filter.';
}
