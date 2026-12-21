// apps/api/src/routes/orders.ts
// Approve a quote, take the deposit, and everything Stripe tells us afterwards.
import express, { Router } from 'express';
import Stripe from 'stripe';
import { db } from '../lib/db';
import { queue } from '../lib/queue';
import { requireCustomer } from '../middleware/session';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

// For push-job and release-job, the two that write to BenchTrack. Waits are 30s, 1m, 2m, 4m, 8m.
const BENCH_RETRY = { attempts: 6, backoff: { type: 'exponential', delay: 30_000 } };

export const ordersRouter = Router();

// POST /api/quotes/:id/approve
ordersRouter.post('/quotes/:id/approve', requireCustomer, async (req, res) => {
  const quote = await db.oneOrNone(
    `select * from quotes where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!quote) return res.sendStatus(404);
  if (!['ready', 'approved'].includes(quote.status)) {
    return res.status(409).json({ error: 'not_ready' });
  }
  if (quote.expires_at < new Date()) {
    return res.status(410).json({ error: 'quote_expired' });
  }

  // Double-click, or back to a half-finished checkout: same order comes back, not a second one.
  // order_no (CC-nnnnn) fills itself in from a sequence.
  const order = await db.tx(async (t) => {
    const o = await t.one(
      `insert into orders (quote_id, customer_id, total_cents, deposit_cents, status)
       values ($1, $2, $3, $4, 'awaiting_deposit')
       on conflict (quote_id) do update set updated_at = now()
       returning *`,
      [quote.id, req.customer.id, quote.total_cents, Math.round(quote.total_cents / 2)],
    );
    await t.query(`update quotes set status = 'approved' where id = $1`, [quote.id]);
    return o;
  });
  if (order.status !== 'awaiting_deposit') {
    return res.status(409).json({ error: 'already_paid' });
  }

  let stripeCustomerId = req.customer.stripeCustomerId;
  if (!stripeCustomerId) {
    const c = await stripe.customers.create({
      email: req.customer.email,
      name: req.customer.company,
    });
    stripeCustomerId = c.id;
    await db.query(`update customers set stripe_customer_id = $1 where id = $2`, [
      c.id,
      req.customer.id,
    ]);
  }

  // setup_future_usage keeps the card so we can take the balance after weigh-up.
  const intent = await stripe.paymentIntents.create(
    {
      amount: order.deposit_cents,
      currency: 'usd',
      customer: stripeCustomerId,
      payment_method_types: ['card'],
      setup_future_usage: 'off_session',
      metadata: { orderId: String(order.id), kind: 'deposit' },
    },
    { idempotencyKey: `deposit-${order.id}` },
  );

  res.status(201).json({
    orderId: order.id,
    depositCents: order.deposit_cents,
    clientSecret: intent.client_secret,
  });
});

// GET /api/orders/:id   (polled after a payment)
ordersRouter.get('/orders/:id', requireCustomer, async (req, res) => {
  const o = await db.oneOrNone(
    `select id, order_no, status, bench_job_no, shop_stage, tracking_no, balance_cents
       from orders where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!o) return res.sendStatus(404);
  res.json(o);
});

// GET /api/orders/:id/balance   (the pay page linked from the "card declined" email)
ordersRouter.get('/orders/:id/balance', requireCustomer, async (req, res) => {
  const o = await db.oneOrNone(
    `select * from orders where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!o) return res.sendStatus(404);
  if (o.status !== 'balance_due') return res.status(409).json({ error: 'nothing_due' });

  const intent = await stripe.paymentIntents.retrieve(o.balance_intent_id);
  res.json({ balanceCents: o.balance_cents, clientSecret: intent.client_secret });
});

// POST /api/webhooks/stripe
// The only place an order is ever marked paid. The browser saying "it worked" doesn't count.
export const stripeWebhook = Router();

stripeWebhook.post(
  '/webhooks/stripe',
  express.raw({ type: 'application/json' }),
  async (req, res) => {
    let event: Stripe.Event;
    try {
      event = stripe.webhooks.constructEvent(
        req.body,
        req.header('stripe-signature')!,
        process.env.STRIPE_WEBHOOK_SECRET!,
      );
    } catch {
      return res.sendStatus(400);
    }

    if (event.type !== 'payment_intent.succeeded') return res.sendStatus(200);

    const intent = event.data.object as Stripe.PaymentIntent;
    const { orderId, kind } = intent.metadata;

    // Stripe can send the same event twice. The status test in the update and the fixed
    // jobId (BullMQ drops a second add with the same id) make the repeat harmless.
    if (kind === 'deposit') {
      await db.query(
        `update orders set status = 'deposit_paid', payment_method_id = $2
          where id = $1 and status = 'awaiting_deposit'`,
        [orderId, intent.payment_method],
      );
      await queue.add('push-job', { orderId }, { jobId: `push-${orderId}`, ...BENCH_RETRY });
    }

    if (kind === 'balance') {
      await db.query(
        `update orders set status = 'balance_paid', balance_intent_id = $2
          where id = $1 and status in ('charging_balance', 'balance_due')`,
        [orderId, intent.id],
      );
      await queue.add('release-job', { orderId }, { jobId: `release-${orderId}`, ...BENCH_RETRY });
    }

    res.sendStatus(200);
  },
);
