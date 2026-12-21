// apps/web/src/lib/portalClient.ts
// What the browser does. React pages call these, nothing else in apps/web talks to the API
// or to Stripe for uploads, quotes and payments.
import type { Stripe, StripeElements } from '@stripe/stripe-js';
import { api, ApiError } from './api';

const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));

export type Show = (screen: string, data?: unknown) => void;

// ---------- Upload and quote ----------

export async function uploadDesign(file: File, alloy: string, qty: number, show: Show) {
  const { fileId, uploadUrl } = await api.post('/api/files', {
    name: file.name,
    bytes: file.size,
    alloy,
    qty,
  }); // a 422 is shown next to the form by the page

  const put = await fetch(uploadUrl, { method: 'PUT', body: file });
  if (!put.ok) return show('upload-failed'); // "Try again" starts over from the top

  const { quoteId } = await api.post(`/api/files/${fileId}/complete`);
  return waitForQuote(quoteId, show);
}

export async function waitForQuote(quoteId: string, show: Show) {
  show('checking');
  for (let i = 0; i < 40; i++) { // every 3 s for 2 minutes
    const quote = await api.get(`/api/quotes/${quoteId}`);
    if (quote.status === 'ready') return show('quote', quote);
    if (quote.status === 'needs_review') return show('desk-will-call');
    await sleep(3000);
  }
  show('we-will-email-you');
}

// ---------- Approve and deposit ----------

export async function approveQuote(quoteId: string, show: Show) {
  try {
    const { orderId, depositCents, clientSecret } =
      await api.post(`/api/quotes/${quoteId}/approve`);
    show('card-form', { orderId, depositCents, clientSecret });
  } catch (err) {
    if (err instanceof ApiError && err.status === 410) return show('quote-expired', { quoteId });
    throw err;
  }
}

// "Get a new price" button on the quote-expired screen
export async function repriceQuote(oldQuoteId: string, show: Show) {
  const { quoteId } = await api.post(`/api/quotes/${oldQuoteId}/reprice`);
  return waitForQuote(quoteId, show);
}

// Pay button. Used for the deposit and for a balance paid from the email link.
export async function pay(
  stripe: Stripe,
  elements: StripeElements,
  orderId: number,
  waitingStatus: 'awaiting_deposit' | 'balance_due',
  show: Show,
) {
  // Card details go straight to Stripe. Stripe.js puts up the bank's 3-D Secure
  // window itself if the bank wants one, and this resolves once that's done.
  const { error } = await stripe.confirmPayment({
    elements,
    redirect: 'if_required',
    confirmParams: { return_url: `${location.origin}/orders/${orderId}` },
  });
  if (error) return show('card-error', error.message); // form stays up, they can try another card

  show('confirming');
  for (let i = 0; i < 30; i++) { // every 2 s for 1 minute
    const order = await api.get(`/api/orders/${orderId}`);
    if (order.status !== waitingStatus) return show('order', order);
    await sleep(2000);
  }
  show('order-pending'); // payment went through, webhook is slow. Page says we'll email.
}

// ---------- Balance, from the link in the "card declined" email ----------

export async function openBalancePage(orderId: number, show: Show) {
  const { balanceCents, clientSecret } = await api.get(`/api/orders/${orderId}/balance`);
  show('card-form', { orderId, balanceCents, clientSecret });
}
