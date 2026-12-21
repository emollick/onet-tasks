# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README.md

[Open the file](inputs/README.md) · text, 3 KB

# Trade Portal

trade.claverickcasting.com. Designers and stores upload a model, get a casting price, pay a
deposit and follow the job. Live since March 2025, about 45 orders a week.

Last touched 2026-12-09, DR

## What runs where

| Name on diagrams | What it is | Where |
|---|---|---|
| Browser | React app, `apps/web`. Includes Stripe.js | customer's machine |
| Portal API | Express, `apps/api` | VPS |
| Postgres | portal database | VPS |
| Queue | BullMQ on Redis, one queue called `portal` | VPS |
| Worker | Node process, `apps/worker` | VPS |
| S3 | customers' model files, private bucket | AWS |
| Spot feed | gold and silver price, one GET | outside service |
| Stripe | cards. Deposit at approval, balance after weigh-up | outside service |
| BenchTrack | shop-floor job system, v7, REST | shop server, over the site VPN |
| Email | Postmark, one API call per message | outside service |

The customer and the desk (desk@claverickcasting.com, Vernon and Dakota) are people, not systems.

## Queue jobs

| Job | Put there by | Does | Tries |
|---|---|---|---|
| `send-link` | API, sign-in | emails the sign-in link | 3 |
| `check-file` | API, upload complete or reprice | checks the mesh, prices it | 3, 10 s apart |
| `push-job` | API, Stripe webhook (deposit) | creates the job in BenchTrack | 6, doubling from 30 s |
| `release-job` | API, Stripe webhook (balance) | takes the payment hold off in BenchTrack | 6, doubling from 30 s |
| `sync-jobs` | scheduler | asks BenchTrack what changed | every 10 min, 1 try |

## Quote status

`checking` > `ready` > `approved`, or `checking` > `needs_review`

A `needs_review` quote is priced by hand in the admin screens. A quote holds its metal price for
4 hours from when it was priced.

## Order status

| Status | Means |
|---|---|
| `awaiting_deposit` | approved, card not through yet |
| `deposit_paid` | Stripe confirmed, not in BenchTrack yet |
| `in_production` | has a BenchTrack job number |
| `charging_balance` | weighed, charging the saved card |
| `balance_due` | card declined, customer has a pay link |
| `balance_paid` | Stripe confirmed, job still on hold in BenchTrack |
| `released` | hold off, OK to ship |
| `shipped` | has tracking |
| `needs_attention` | a BenchTrack call gave up, desk finishes it by hand |
| `on_hold` | old, 2025 orders only. Nothing sets it now |

## Small helpers (not much to see)

- `lib/db` Postgres pool. `one`, `oneOrNone`, `query`, `tx`
- `lib/email` `sendEmail(template, to, data)`. Posts to Postmark, logs a failure and carries on, never throws
- `lib/spotFeed` `getSpot()`. One GET, 4 s timeout, throws if it doesn't get a price
- `lib/mesh` measures volume, walls, holes. Runs in the worker, no outside calls
- `lib/pricing` arithmetic only

## Diagrams

| No. | Title | |
|---|---|---|
| SEQ-01 | Sign-in | v1.1, 2026-03-18 |
| SEQ-02 | Upload and quote | to do |
| SEQ-03 | Approve and deposit | to do |
| SEQ-04 | Weigh-up, balance and ship | to do |

## SEQ-01-sign-in.pdf

[Open the file](inputs/SEQ-01-sign-in.pdf) · PDF, 47 KB

```
SEQ-01  Sign-in
Customer asks for a link by email, then opens it. There are no passwords.
Browser
Portal API
Postgres
Queue
Worker
Email
1  POST /api/session/link  { email }
2  find customer by email
3  customer or nothing
4  save sign-in token, good for 15 min
5  ok
6  send-link  { email, token }
opt
[email belongs to a customer]
7  202, same whether email is known or not
8  show "check your email"
9  send-link
10  sign-in link to customer
11  accepted
3 tries. After that the customer asks for a new link
12  GET /api/session/open?token=…
13  mark token used, if unused and in date
14  customer id or nothing
15  create session, 30 days
16  session id
17  302 to /quotes, session cookie set
18  302 to /sign-in?expired=1
19  show "that link has run out"
alt
[token was good]
[used, unknown or out of date]
call, waits for answer
hand-off, does not wait
answer
ours
outside or separate system
Claverick Casting Co.
Trade Portal
Sign-in
SEQ-01
Version
1.1
2026-03-18
D. Reed
```

## benchtrack.ts

[Open the file](inputs/benchtrack.ts) · TypeScript code, 3 KB

```
// apps/worker/src/lib/benchtrack.ts
// Client for the BenchTrack 7 REST service on the shop server (BENCH_URL, over the site VPN).
// API key goes in X-Api-Key. JSON both ways. These four calls are all we use.
import { UnrecoverableError } from 'bullmq';

const BASE = process.env.BENCH_URL!;
const TIMEOUT_MS = 10_000;

export type Stage = 'WAX' | 'INVEST' | 'CAST' | 'WEIGHED' | 'FINISH' | 'SHIPPED';

export interface NewJob {
  ext_ref: string; // our order number, e.g. CC-10482
  cust_code: string; // BenchTrack customer code, e.g. HALE02
  alloy: string;
  qty: number;
  est_weight_g: number;
  due_date: string; // YYYY-MM-DD
  model_url: string; // BenchTrack downloads the model from here while it creates the job,
  //                    and only answers once it has its own copy
}

export interface JobChange {
  job_no: string; // e.g. 26-3317
  stage: Stage;
  cast_weight_g?: number; // set from WEIGHED on
  tracking_no?: string; // set on SHIPPED
  changed_at: string;
}

async function call(method: string, path: string, body?: unknown) {
  // A timeout or refused connection throws here and the queue tries again.
  const res = await fetch(BASE + path, {
    method,
    headers: { 'X-Api-Key': process.env.BENCH_KEY!, 'Content-Type': 'application/json' },
    body: body ? JSON.stringify(body) : undefined,
    signal: AbortSignal.timeout(TIMEOUT_MS),
  });
  if (res.status >= 500) throw new Error(`BenchTrack ${res.status} on ${method} ${path}`);
  if (res.status >= 400) {
    // Our data is wrong (unknown alloy, dead customer code). Trying again won't help.
    throw new UnrecoverableError(`BenchTrack ${res.status}: ${await res.text()}`);
  }
  return res.status === 204 ? null : res.json();
}

// GET /v7/jobs?ext_ref=CC-10482  ->  200 { jobs: [{ job_no, stage }] }, empty list if none
export async function findJobByRef(extRef: string): Promise<string | null> {
  const { jobs } = await call('GET', `/v7/jobs?ext_ref=${encodeURIComponent(extRef)}`);
  return jobs[0]?.job_no ?? null;
}

// POST /v7/jobs  ->  201 { job_no }
export async function createJob(job: NewJob): Promise<string> {
  const { job_no } = await call('POST', '/v7/jobs', job);
  return job_no;
}

// GET /v7/jobs/changes?cursor=...  ->  200 { changes: JobChange[], next_cursor }
export async function getChanges(
  cursor: string,
): Promise<{ changes: JobChange[]; next_cursor: string }> {
  return call('GET', `/v7/jobs/changes?cursor=${encodeURIComponent(cursor)}`);
}

// POST /v7/jobs/{job_no}/release  { paid_ref }  ->  204
// Takes the payment hold off so shipping can print a label. Releasing twice is fine.
export async function releaseJob(jobNo: string, body: { paid_ref: string }): Promise<void> {
  await call('POST', `/v7/jobs/${jobNo}/release`, body);
}
```

## browser.client.ts

[Open the file](inputs/browser.client.ts) · TypeScript code, 3 KB

```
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
```

## orders.routes.ts

[Open the file](inputs/orders.routes.ts) · TypeScript code, 5 KB

```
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
```

## syncJobs.ts

[Open the file](inputs/syncJobs.ts) · TypeScript code, 3 KB

```
// apps/worker/src/jobs/syncJobs.ts
// BenchTrack can't call us, so every 10 minutes we ask it what moved on the shop floor.
import Stripe from 'stripe';
import { db } from '../lib/db';
import { sendEmail } from '../lib/email';
import { finalTotal } from '../lib/pricing';
import * as bench from '../lib/benchtrack';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

export async function syncJobs() {
  const { cursor } = await db.one(`select cursor from sync_state where name = 'benchtrack'`);
  const { changes, next_cursor } = await bench.getChanges(cursor);

  for (const ch of changes) {
    const order = await db.oneOrNone(
      `select o.*, q.price_per_g_cents, q.labor_cents, c.email, c.stripe_customer_id
         from orders o join quotes q on q.id = o.quote_id join customers c on c.id = o.customer_id
        where o.bench_job_no = $1`,
      [ch.job_no],
    );
    if (!order) continue; // walk-in and phone jobs, about two thirds of what comes back

    await db.query(`update orders set shop_stage = $2 where id = $1`, [order.id, ch.stage]);

    if (ch.stage === 'WEIGHED' && ['in_production', 'charging_balance'].includes(order.status)) {
      await chargeBalance(order, ch.cast_weight_g!);
    }

    if (ch.stage === 'SHIPPED' && order.status !== 'shipped') {
      await db.query(`update orders set status = 'shipped', tracking_no = $2 where id = $1`, [
        order.id,
        ch.tracking_no,
      ]);
      await sendEmail('shipped', order.email, {
        orderNo: order.order_no,
        trackingNo: ch.tracking_no,
      });
    }
    // WAX, INVEST, CAST, FINISH: just the stage, shows on the order page
  }

  // Only moves once the whole batch went through. If anything above throws, the next run
  // gets the same changes again.
  await db.query(`update sync_state set cursor = $1, ran_at = now() where name = 'benchtrack'`, [
    next_cursor,
  ]);
}

// Metal price is the one held on the quote. Only the weight changes.
async function chargeBalance(order: any, castWeightG: number) {
  const total = finalTotal(castWeightG, order.price_per_g_cents, order.labor_cents);
  const balance = total - order.deposit_cents;

  await db.query(
    `update orders set status = 'charging_balance', cast_weight_g = $2,
            final_total_cents = $3, balance_cents = $4
      where id = $1`,
    [order.id, castWeightG, total, balance],
  );

  try {
    await stripe.paymentIntents.create(
      {
        amount: balance,
        currency: 'usd',
        customer: order.stripe_customer_id,
        payment_method: order.payment_method_id,
        payment_method_types: ['card'],
        off_session: true,
        confirm: true,
        metadata: { orderId: String(order.id), kind: 'balance' },
      },
      { idempotencyKey: `balance-${order.id}` },
    );
    // Nothing more to do here. The webhook marks it paid and queues release-job.
  } catch (err) {
    if (!(err instanceof Stripe.errors.StripeCardError)) throw err;
    // declined, expired, or the bank wants the customer there in person
    await db.query(
      `update orders set status = 'balance_due', balance_intent_id = $2 where id = $1`,
      [order.id, err.payment_intent!.id],
    );
    await sendEmail('balance-declined', order.email, {
      orderNo: order.order_no,
      balanceCents: balance,
      payLink: `https://trade.claverickcasting.com/orders/${order.id}/balance`,
    });
  }
}
```

## uploads.routes.ts

[Open the file](inputs/uploads.routes.ts) · TypeScript code, 4 KB

```
// apps/api/src/routes/uploads.ts
// Upload a model, get a quote. The price itself is worked out in the worker (check-file).
import { randomUUID } from 'node:crypto';
import path from 'node:path';
import { Router } from 'express';
import { S3Client, PutObjectCommand, HeadObjectCommand } from '@aws-sdk/client-s3';
import { getSignedUrl } from '@aws-sdk/s3-request-presigner';
import { db } from '../lib/db';
import { queue } from '../lib/queue';
import { requireCustomer } from '../middleware/session';

const s3 = new S3Client({ region: 'us-east-1' });
const BUCKET = process.env.MODELS_BUCKET!;
const MAX_BYTES = 80 * 1024 * 1024;
const EXTENSIONS = ['.stl', '.3dm'];
const ALLOYS = ['SS925', '10KY', '14KY', '14KW', '14KR', '18KY', 'BRZ'];

export const uploadsRouter = Router();

// POST /api/files
uploadsRouter.post('/files', requireCustomer, async (req, res) => {
  const { name, bytes, alloy, qty } = req.body;
  const ext = path.extname(name ?? '').toLowerCase();

  if (!EXTENSIONS.includes(ext)) return res.status(422).json({ error: 'file_type' });
  if (bytes > MAX_BYTES) return res.status(422).json({ error: 'file_too_big' });
  if (!ALLOYS.includes(alloy) || !(qty >= 1 && qty <= 500)) {
    return res.status(422).json({ error: 'bad_options' });
  }

  const fileId = randomUUID();
  const key = `models/${req.customer.id}/${fileId}${ext}`;
  await db.query(
    `insert into files (id, customer_id, s3_key, original_name, alloy, qty)
     values ($1, $2, $3, $4, $5, $6)`,
    [fileId, req.customer.id, key, name, alloy, qty],
  );

  // Signed here with our own credentials, S3 isn't contacted until the browser does the PUT.
  const uploadUrl = await getSignedUrl(
    s3,
    new PutObjectCommand({ Bucket: BUCKET, Key: key }),
    { expiresIn: 15 * 60 },
  );
  res.status(201).json({ fileId, uploadUrl });
});

// POST /api/files/:id/complete   (browser calls this once its PUT to S3 has finished)
uploadsRouter.post('/files/:id/complete', requireCustomer, async (req, res) => {
  const file = await db.oneOrNone(
    `select * from files where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!file) return res.sendStatus(404);

  try {
    await s3.send(new HeadObjectCommand({ Bucket: BUCKET, Key: file.s3_key }));
  } catch (err: any) {
    if (err.name === 'NotFound') return res.status(409).json({ error: 'not_uploaded' });
    throw err;
  }

  const quoteId = await startQuote(file.id, req.customer.id);
  res.status(202).json({ quoteId });
});

// GET /api/quotes/:id   (polled by the browser while status is 'checking')
uploadsRouter.get('/quotes/:id', requireCustomer, async (req, res) => {
  const q = await db.oneOrNone(
    `select id, status, est_weight_g, total_cents, expires_at
       from quotes where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!q) return res.sendStatus(404);
  res.json(q);
});

// POST /api/quotes/:id/reprice   (quote ran out: same file, fresh quote at today's metal)
uploadsRouter.post('/quotes/:id/reprice', requireCustomer, async (req, res) => {
  const old = await db.oneOrNone(
    `select file_id from quotes where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!old) return res.sendStatus(404);
  const quoteId = await startQuote(old.file_id, req.customer.id);
  res.status(202).json({ quoteId });
});

async function startQuote(fileId: string, customerId: number): Promise<string> {
  const quoteId = randomUUID();
  await db.query(
    `insert into quotes (id, file_id, customer_id, status) values ($1, $2, $3, 'checking')`,
    [quoteId, fileId, customerId],
  );
  await queue.add('check-file', { quoteId }, {
    attempts: 3,
    backoff: { type: 'fixed', delay: 10_000 },
  });
  return quoteId;
}
```

## worker.ts

[Open the file](inputs/worker.ts) · TypeScript code, 6 KB

```
// apps/worker/src/index.ts
// One process, one BullMQ queue ('portal'). Runs on the same VPS as the API.
// Every BenchTrack call the portal makes starts in this process.
import { Worker, Job, UnrecoverableError } from 'bullmq';
import { GetObjectCommand, S3Client } from '@aws-sdk/client-s3';
import { getSignedUrl } from '@aws-sdk/s3-request-presigner';
import { db } from './lib/db';
import { queue, connection } from './lib/queue';
import { sendEmail } from './lib/email';
import { getSpot } from './lib/spotFeed';
import { measureModel, meshProblems } from './lib/mesh';
import { priceQuote } from './lib/pricing';
import { addBusinessDays } from './lib/dates';
import { sendSignInLink } from './jobs/sendLink';
import { syncJobs } from './jobs/syncJobs';
import * as bench from './lib/benchtrack';

const DESK = 'desk@claverickcasting.com';
const HOLD_HOURS = 4;
const s3 = new S3Client({ region: 'us-east-1' });
const BUCKET = process.env.MODELS_BUCKET!;

// ---------- check-file ----------

async function checkFile(quoteId: string) {
  const q = await db.one(
    `select q.id, f.s3_key, f.original_name, f.alloy, f.qty, c.email, c.company
       from quotes q join files f on f.id = q.file_id join customers c on c.id = q.customer_id
      where q.id = $1`,
    [quoteId],
  );

  const obj = await s3.send(new GetObjectCommand({ Bucket: BUCKET, Key: q.s3_key }));
  const model = await measureModel(await obj.Body!.transformToByteArray(), q.s3_key);

  // holes in the mesh, walls too thin for the alloy, bigger than a flask
  const problems = meshProblems(model, q.alloy);
  if (problems.length > 0) return sendToDesk(quoteId, problems);

  let spot;
  try {
    spot = await getSpot(); // GET to the spot feed, 4 s timeout
    await db.query(`insert into metal_prices (xau, xag, fetched_at) values ($1, $2, now())`, [
      spot.xau,
      spot.xag,
    ]);
  } catch {
    // feed down: last price we stored is good enough
    spot = await db.one(`select xau, xag from metal_prices order by fetched_at desc limit 1`);
  }

  const price = priceQuote(model, q.alloy, q.qty, spot);
  await db.query(
    `update quotes
        set status = 'ready', est_weight_g = $2, price_per_g_cents = $3, labor_cents = $4,
            total_cents = $5, lead_days = $6, expires_at = now() + $7 * interval '1 hour'
      where id = $1`,
    [quoteId, price.weightG, price.perGramCents, price.laborCents, price.totalCents,
      price.leadDays, HOLD_HOURS],
  );
  await sendEmail('quote-ready', q.email, { quoteId, totalCents: price.totalCents });
}

async function sendToDesk(quoteId: string, problems: string[]) {
  await db.query(`update quotes set status = 'needs_review', problems = $2 where id = $1`, [
    quoteId,
    problems,
  ]);
  await sendEmail('quote-needs-review', DESK, { quoteId, problems });
}

// ---------- push-job ----------

async function pushJob(orderId: string) {
  const o = await db.one(
    `select o.*, q.est_weight_g, q.lead_days, f.s3_key, f.alloy, f.qty,
            c.email, c.bench_code
       from orders o join quotes q on q.id = o.quote_id join files f on f.id = q.file_id
       join customers c on c.id = o.customer_id
      where o.id = $1`,
    [orderId],
  );
  if (o.bench_job_no) return; // already over there

  // BenchTrack will happily create the same job twice, so look before posting. This is what
  // saves us when a POST timed out on our side but had gone through on theirs.
  let jobNo = await bench.findJobByRef(o.order_no);

  if (!jobNo) {
    const modelUrl = await getSignedUrl(
      s3,
      new GetObjectCommand({ Bucket: BUCKET, Key: o.s3_key }),
      { expiresIn: 24 * 3600 },
    );
    jobNo = await bench.createJob({
      ext_ref: o.order_no,
      cust_code: o.bench_code ?? 'WEB00', // WEB00 until the desk gives them a code
      alloy: o.alloy,
      qty: o.qty,
      est_weight_g: o.est_weight_g,
      due_date: addBusinessDays(new Date(), o.lead_days),
      model_url: modelUrl,
    });
  }

  await db.query(
    `update orders set status = 'in_production', bench_job_no = $2 where id = $1`,
    [orderId, jobNo],
  );
  await sendEmail('order-confirmed', o.email, { orderNo: o.order_no, jobNo });
}

// ---------- release-job ----------

async function releaseJob(orderId: string) {
  const o = await db.one(
    `select o.*, c.email from orders o join customers c on c.id = o.customer_id where o.id = $1`,
    [orderId],
  );
  await bench.releaseJob(o.bench_job_no, { paid_ref: o.balance_intent_id }); // ok to repeat
  await db.query(`update orders set status = 'released' where id = $1`, [orderId]);
  await sendEmail('receipt', o.email, { orderNo: o.order_no, totalCents: o.final_total_cents });
}

// ---------- wiring ----------

const worker = new Worker(
  'portal',
  async (job: Job) => {
    switch (job.name) {
      case 'send-link': return sendSignInLink(job.data.email, job.data.token);
      case 'check-file': return checkFile(job.data.quoteId);
      case 'push-job': return pushJob(job.data.orderId);
      case 'release-job': return releaseJob(job.data.orderId);
      case 'sync-jobs': return syncJobs();
    }
  },
  { connection, concurrency: 4 },
);

// Fires on every failed attempt. Only act when there won't be another one.
worker.on('failed', async (job, err) => {
  if (!job) return;
  const last = err instanceof UnrecoverableError || job.attemptsMade >= (job.opts.attempts ?? 1);
  if (!last) return;

  if (job.name === 'check-file') {
    await sendToDesk(job.data.quoteId, [`check crashed: ${err.message}`]);
  }
  if (job.name === 'push-job' || job.name === 'release-job') {
    await db.query(`update orders set status = 'needs_attention' where id = $1`, [job.data.orderId]);
    await sendEmail('bench-call-failed', DESK, {
      orderId: job.data.orderId,
      step: job.name,
      error: err.message,
    });
  }
  // sync-jobs: nothing to do, the next run picks up from the same cursor
});

await queue.upsertJobScheduler('sync-jobs', { every: 10 * 60 * 1000 }, { name: 'sync-jobs' });
```
