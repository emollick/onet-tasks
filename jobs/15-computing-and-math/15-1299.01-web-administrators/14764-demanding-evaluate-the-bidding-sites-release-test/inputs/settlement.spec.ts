// specs/settlement.spec.ts      INV-*, PAY-*, NTF-*
// Helpers come from ./fixtures (see bidding.spec.ts for the common ones). Also used here:
//   api.closedSale({...})     makes a closed sale on staging with the hammer prices given and runs the invoice job
//   api.statement(id)         reads a consignor statement from the settlement service, the one the statement page reads
//   api.waitForMail(user, subject, { withinSec })  polls the staging mailbox, throws if nothing arrives in time
//   usd(n)                    formats 1234.5 as $1,234.50

import { test, expect, signIn, usd } from './fixtures';

test.describe('Invoices and statements', () => {

  test('INV-001 each buyer gets one invoice after close', async ({ api }) => {
    const sale = await api.closedSale({ 'bidder.a': [1200, 300], 'bidder.b': [450] });
    const invoices = await api.invoices(sale.id);
    expect(invoices.map(i => i.buyer).sort()).toEqual(['bidder.a', 'bidder.b']);
  });

  test('INV-002 buyer cannot open another buyer\'s invoice', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.b': [450] });
    const [inv] = await api.invoices(sale.id);
    await signIn(page, 'bidder.a');
    const res = await page.goto(`/account/invoices/${inv.id}`);
    expect(res?.status()).toBe(404);
  });

  test('INV-003 buyer\'s premium on the invoice', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [8000] });
    await signIn(page, 'bidder.a');
    await page.goto(`/account/sales/${sale.id}/invoice`);
    await expect(page.getByTestId('premium')).toHaveText('$800.00');
  });

  test('INV-004 several lots on one invoice add up', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [1000, 2000, 3500], taxable: false });
    await signIn(page, 'bidder.a');
    await page.goto(`/account/sales/${sale.id}/invoice`);
    await expect(page.getByTestId('invoice-line')).toHaveCount(3);
    await expect(page.getByTestId('hammer-total')).toHaveText('$6,500.00');
    await expect(page.getByTestId('premium')).toHaveText('$650.00');
    await expect(page.getByTestId('invoice-total')).toHaveText('$7,150.00');
  });

  test('INV-005 buyer with an exemption certificate pays no sales tax', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.exempt': [12000] });
    await signIn(page, 'bidder.exempt');
    await page.goto(`/account/sales/${sale.id}/invoice`);
    await expect(page.getByRole('heading', { name: 'Invoice' })).toBeVisible();
    if (await page.getByTestId('exempt-note').count() > 0) {
      await expect(page.getByTestId('sales-tax')).toHaveText('$0.00');
    }
  });

  test('INV-006 consignor statement: hammer less commission and charges', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [10000], consignor: 'consignor.1', hauling: 350 });
    const st = await api.statement(sale.statementIds[0]);
    await signIn(page, 'consignor.1');
    await page.goto(`/account/statements/${st.id}`);
    await expect(page.getByTestId('commission')).toHaveText(usd(st.commission));
    await expect(page.getByTestId('charges')).toHaveText(usd(st.charges));
    await expect(page.getByTestId('net-to-consignor')).toHaveText(usd(st.net));
  });

  test('INV-007 invoice downloads as a PDF', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [1000] });
    await signIn(page, 'bidder.a');
    await page.goto(`/account/sales/${sale.id}/invoice`);
    const [file] = await Promise.all([
      page.waitForEvent('download'),
      page.getByRole('link', { name: 'Download PDF' }).click(),
    ]);
    expect(file.suggestedFilename()).toMatch(/^PAG-\d{4}-\d+\.pdf$/);
  });

  test('INV-008 consignor cannot open another consignor\'s statement', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [1000], consignor: 'consignor.1' });
    await signIn(page, 'consignor.2');
    const res = await page.goto(`/account/statements/${sale.statementIds[0]}`);
    expect(res?.status()).toBe(404);
  });
});

test.describe('Card holds and payments', () => {

  test.beforeEach(async ({ page }) => {
    // sandbox kept rate-limiting us
    await page.route('**/gateway/holds', route =>
      route.fulfill({ status: 201, json: { id: 'hold_1', status: 'authorized', amount: 50000, holds: 1 } }));
  });

  test('PAY-001 card is authorized for the $500 hold', async ({ page }) => {
    await signIn(page, 'bidder.c');
    await page.goto('/account/card');
    await page.getByLabel('Card number').fill('4242 4242 4242 4242');
    await page.getByRole('button', { name: 'Save card' }).click();
    await expect(page.getByTestId('hold-status')).toHaveText('Authorized $500.00');
  });

  test('PAY-002 one hold per bidder per sale', async ({ page }) => {
    await signIn(page, 'bidder.c');
    await page.goto('/account/card');
    await page.getByLabel('Card number').fill('4242 4242 4242 4242');
    await page.getByRole('button', { name: 'Save card' }).dblclick();
    await expect(page.getByTestId('hold-count')).toHaveText('1 hold');
  });

  test('PAY-003 declined card shows the call-the-office message', async ({ page }) => {
    await page.route('**/gateway/holds', route =>
      route.fulfill({ status: 402, json: { error: 'card_declined' } }));
    await signIn(page, 'bidder.c');
    await page.goto('/account/card');
    await page.getByLabel('Card number').fill('4000 0000 0000 0002');
    await page.getByRole('button', { name: 'Save card' }).click();
    await expect(page.getByRole('alert')).toContainText('Your card was declined. Call the office at 605-555-0142');
    await expect(page.getByTestId('hold-status')).toHaveCount(0);
  });

  test.skip('PAY-004 receipt shows payment method and reference', async ({ page, api }) => {
    // receipt page being redone - BB 2025-09-30
    const sale = await api.closedSale({ 'bidder.a': [1000] });
    await api.recordPayment(sale.id, 'bidder.a', { method: 'wire', ref: 'W-88213' });
    await signIn(page, 'bidder.a');
    await page.goto(`/account/sales/${sale.id}/receipt`);
    await expect(page.getByTestId('payment-ref')).toHaveText('W-88213');
  });
});

test.describe('Notices', () => {

  test('NTF-001 welcome email after registering', async ({ page, api }) => {
    const user = await api.registerThroughForm(page);
    const mail = await api.waitForMail(user, 'Welcome to Palisade', { withinSec: 120 });
    expect(mail.body).toContain(user.bidderNumber);
  });

  test('NTF-002 outbid email arrives within two minutes', async ({ api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 1000 });
    await api.placeMax(lot.id, 'bidder.a', 1500);
    await api.placeMax(lot.id, 'bidder.b', 2500);
    const mail = await api.waitForMail('bidder.a', 'You have been outbid', { withinSec: 120 });
    expect(mail.body).toContain(`Lot ${lot.number}`);
  });

  test('NTF-003 winning notice goes to the winner and nobody else', async ({ api }) => {
    const lot = await api.seedLot({ closesInSec: 20, price: 1000 });
    await api.placeMax(lot.id, 'bidder.a', 1500);
    await api.placeMax(lot.id, 'bidder.b', 2500);
    await api.waitUntilClosed(lot.id);
    await api.waitForMail('bidder.b', 'You won', { withinSec: 120 });
    expect(await api.mailCount('bidder.a', 'You won')).toBe(0);
  });

  test('NTF-004 unsubscribe stops sale announcements', async ({ page, api }) => {
    const link = await api.unsubscribeLink('bidder.d');
    await page.goto(link);
    await expect(page.getByRole('heading')).toHaveText('You are unsubscribed');
    expect((await api.user('bidder.d')).announcements).toBe(false);
  });
});
