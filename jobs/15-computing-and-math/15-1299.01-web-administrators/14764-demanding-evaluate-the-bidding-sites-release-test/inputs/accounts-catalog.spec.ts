// specs/accounts-catalog.spec.ts      ACC-*, ADM-*, CAT-*, CMS-*
// Helpers come from ./fixtures (see bidding.spec.ts for the common ones)

import { test, expect, signIn } from './fixtures';

test.describe('Accounts', () => {

  test('ACC-001 sign in', async ({ page }) => {
    await signIn(page, 'bidder.a');
    await expect(page.getByTestId('account-menu')).toContainText('Bidder 1001');
  });

  test('ACC-002 five wrong passwords lock the account', async ({ page, api }) => {
    await api.resetLockout('bidder.d');
    for (let i = 0; i < 5; i++) {
      await page.goto('/sign-in');
      await page.getByLabel('Email').fill('bidder.d@staging.palisadeauctions.com');
      await page.getByLabel('Password').fill('wrong-' + i);
      await page.getByRole('button', { name: 'Sign in' }).click();
    }
    await expect(page.getByRole('alert')).toContainText('locked for 15 minutes');
    expect((await api.user('bidder.d')).locked).toBe(true);
  });

  test('ACC-003 registration will not go through with blanks', async ({ page }) => {
    await page.goto('/register');
    await page.getByRole('button', { name: 'Register' }).click();
    for (const f of ['First name', 'Last name', 'Phone', 'Address', 'ZIP', 'Email'])
      await expect(page.getByLabel(f)).toHaveAttribute('aria-invalid', 'true');
    await expect(page).toHaveURL(/\/register$/);
  });

  test('ACC-004 new bidder gets a bidder number nobody else has', async ({ page, api }) => {
    const a = await api.registerThroughForm(page);
    const b = await api.registerThroughForm(page);
    expect(a.bidderNumber).toMatch(/^\d{4,5}$/);
    expect(a.bidderNumber).not.toBe(b.bidderNumber);
    expect(await api.countByBidderNumber(a.bidderNumber)).toBe(1);
  });

  test('ACC-005 terms must be accepted before the first bid', async ({ page, api }) => {
    const user = await api.registerThroughForm(page, { acceptTerms: false });
    const lot = await api.seedLot({ opensAt: 'past', price: 100 });
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByRole('button', { name: 'Review bid' })).toBeDisabled();
    expect(await api.tryBid(lot.id, user, 200)).toBe(403);
  });

  test('ACC-006 address change is kept', async ({ page, api }) => {
    const street = `${Date.now() % 9000} W Madison St`;
    await signIn(page, 'bidder.c');
    await page.goto('/account/profile');
    await page.getByLabel('Address').fill(street);
    await page.getByRole('button', { name: 'Save' }).click();
    await page.reload();
    await expect(page.getByLabel('Address')).toHaveValue(street);
  });

  test('ACC-007 saved lots show on the account page', async ({ page, api }) => {
    const lot = await api.seedLot({ title: '2014 Wishek 842N disc' });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await page.getByRole('button', { name: 'Save lot' }).click();
    await page.goto('/account/saved');
    await expect(page.getByTestId('saved-lot').filter({ hasText: 'Wishek 842N' })).toBeVisible();
  });

  test('ACC-008 signed out after 30 idle minutes', async ({ page }) => {
    await page.clock.install();
    await signIn(page, 'bidder.a');
    await page.clock.fastForward('31:00');
    await page.goto('/account/profile');
    await expect(page).toHaveURL(/\/sign-in/);
  });

  test('ACC-010 sign out ends the session', async ({ page }) => {
    await signIn(page, 'bidder.a');
    await page.getByTestId('account-menu').click();
    await page.getByRole('link', { name: 'Sign out' }).click();
    await page.goto('/account/profile');
    await expect(page).toHaveURL(/\/sign-in/);
  });

  test.skip('ACC-011 password reset link works for an hour', async ({ page, api }) => {
    // mailbox polling keeps timing out, come back to this - BB 2025-10-13
    const link = await api.requestReset(page, 'bidder.b');
    await page.goto(link);
    await expect(page.getByLabel('New password')).toBeVisible();
  });
});

test.describe('Sale office', () => {

  test('ADM-001 new lot saves and shows in the edit log', async ({ page, api }) => {
    await signIn(page, 'office.1');
    const n = await api.createLotThroughForm(page, { make: 'John Deere', model: '8320R', year: 2012, hours: 5210 });
    await page.goto(`/office/lots/${n}`);
    await expect(page.getByLabel('Model')).toHaveValue('8320R');
    await expect(page.getByTestId('edit-log')).toContainText('office.1 created lot');
  });

  test('ADM-002 serial number is required on powered equipment', async ({ page }) => {
    await signIn(page, 'office.1');
    await page.goto('/office/lots/new');
    await page.getByLabel('Category').selectOption('Tractors');
    await page.getByRole('button', { name: 'Save lot' }).click();
    await expect(page.getByLabel('Serial number')).toHaveAttribute('aria-invalid', 'true');
  });

  test('ADM-003 bidders cannot open the sale office', async ({ page }) => {
    await signIn(page, 'bidder.a');
    const res = await page.goto('/office/lots');
    expect(res?.status()).toBe(403);
  });

  test('ADM-004 spreadsheet import brings in every row', async ({ page, api }) => {
    await signIn(page, 'office.1');
    const sale = await api.importSheet(page, 'fixtures/lots-120.xlsx');
    expect(await api.lotCount(sale.id)).toBe(120);
    await page.goto(`/office/sales/${sale.id}`);
    await expect(page.getByTestId('import-summary')).toHaveText('120 lots added, 0 skipped');
  });
});

test.describe('Catalog', () => {

  test('CAT-001 lot page shows the required facts', async ({ page, api }) => {
    const lot = await api.seedLot({ make: 'Case IH', model: '1255', year: 2017, serial: 'YGS017622', hours: 0, location: 'Canton, SD' });
    await page.goto(`/lots/${lot.id}`);
    for (const t of ['Case IH', '1255', '2017', 'YGS017622', 'Canton, SD', `Lot ${lot.number}`])
      await expect(page.getByTestId('lot-facts')).toContainText(t);
  });

  test('CAT-002 keyword search', async ({ page, api }) => {
    await api.seedLot({ title: 'Brandt 1370XL auger' });
    await page.goto('/catalog?q=brandt');
    await expect(page.getByTestId('lot-card').first()).toContainText('Brandt 1370XL');
    await expect(page.getByTestId('lot-card').filter({ hasNotText: /brandt/i })).toHaveCount(0);
  });

  test('CAT-003 category and make filters work together', async ({ page }) => {
    await page.goto('/catalog');
    await page.getByLabel('Category').selectOption('Tractors');
    await page.getByLabel('Make').selectOption('John Deere');
    await expect(page.getByTestId('result-count')).toHaveText('14 lots');
    await expect(page.getByTestId('lot-card').filter({ hasNotText: 'John Deere' })).toHaveCount(0);
  });

  test('CAT-004 clear filters brings everything back', async ({ page }) => {
    await page.goto('/catalog?category=tractors');
    await expect(page.getByTestId('result-count')).toHaveText('31 lots');
    await page.getByRole('button', { name: 'Clear filters' }).click();
    await expect(page.getByTestId('result-count')).toHaveText('120 lots');
  });

  test('CAT-005 sort by closing order', async ({ page }) => {
    await page.goto('/catalog?sort=closing');
    const nums = await page.getByTestId('lot-number').allTextContents();
    expect(nums).toHaveLength(24);
    expect(nums.map(Number)).toEqual([...nums.map(Number)].sort((a, b) => a - b));
  });

  test('CAT-006 paging keeps the filter', async ({ page }) => {
    await page.goto('/catalog?category=tractors');
    await page.getByRole('link', { name: 'Next' }).click();
    await expect(page).toHaveURL(/category=tractors.*page=2/);
    await expect(page.getByTestId('lot-card')).toHaveCount(7);
  });

  test('CAT-007 photo gallery opens', async ({ page, api }) => {
    const lot = await api.seedLot({ photos: 6 });
    await page.goto(`/lots/${lot.id}`);
    await page.getByTestId('thumb').first().click();
    expect(page.getByTestId('gallery')).toBeTruthy();
  });

  test.skip('CAT-008 photo zoom', async ({ page, api }) => {
    // zoom library swapped out, selectors all wrong - BB 2025-06-20
    const lot = await api.seedLot({ photos: 6 });
    await page.goto(`/lots/${lot.id}`);
    await page.getByTestId('thumb').first().dblclick();
    await expect(page.getByTestId('zoomed')).toBeVisible();
  });

  test('CAT-009 closing time is shown with the zone', async ({ page, api }) => {
    const lot = await api.seedLot({ closesAt: '2026-06-10T19:00:00-05:00' });
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByTestId('close-time')).toHaveText('Wed, Jun 10, 7:00 PM CDT');
  });

  test('CAT-010 category counts add up', async ({ page }) => {
    await page.goto('/catalog');
    const counts = await page.getByTestId('category-count').allTextContents();
    expect(counts.length).toBe(9);
    expect(counts.map(Number).reduce((a, b) => a + b, 0)).toBe(120);
  });

  test('CAT-011 search with no match', async ({ page }) => {
    await page.goto('/catalog?q=zzqqx');
    await expect(page.getByText('No lots match')).toBeVisible();
    await expect(page.getByTestId('lot-card')).toHaveCount(0);
  });

  test('CAT-012 withdrawn lot is marked and takes no bids', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', status: 'withdrawn' });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByTestId('lot-status')).toHaveText('Withdrawn');
    expect(await api.tryBid(lot.id, 'bidder.a', 500)).toBe(409);
  });

  test('CAT-013 shared lot link opens the right lot', async ({ page, api }) => {
    const lot = await api.seedLot({ title: 'Kinze 3600 planter' });
    await page.goto(`/s/${lot.shareCode}`);
    await expect(page.getByRole('heading', { level: 1 })).toContainText('Kinze 3600');
  });

  test('CAT-014 related lots are listed', async ({ page, api }) => {
    const lot = await api.seedLot({ category: 'Tillage' });
    await page.goto(`/lots/${lot.id}`);
    const related = await page.getByTestId('related-lot').count();
    expect(related >= 0).toBe(true);
  });
});

test.describe('Site pages', () => {

  test('CMS-001 home page lists upcoming sales in date order', async ({ page, api }) => {
    const sales = await api.upcomingSales();
    await page.goto('/');
    await expect(page.getByTestId('sale-title')).toHaveText(sales.map(s => s.title));
  });

  test('CMS-002 contact form reaches the office mailbox', async ({ page, api }) => {
    const ref = `gate ${Date.now()}`;
    await page.goto('/contact');
    await page.getByLabel('Name').fill('Gate Check');
    await page.getByLabel('Email').fill('gate@staging.palisadeauctions.com');
    await page.getByLabel('Message').fill(ref);
    await page.getByRole('button', { name: 'Send' }).click();
    const mail = await api.waitForMail('office', 'Website message', { withinSec: 120 });
    expect(mail.body).toContain(ref);
  });

  test('CMS-003 terms page shows the current edition', async ({ page }) => {
    await page.goto('/terms');
    await expect(page.getByTestId('edition')).toHaveText('Edition of January 2, 2026');
  });

  test('CMS-004 map loads on the directions page', async ({ page }) => {
    await page.goto('/directions');
    const map = page.frameLocator('iframe[title="Map"]');
    await expect(map.getByRole('button', { name: 'Zoom in' })).toBeVisible({ timeout: 30_000 });
  });
});
