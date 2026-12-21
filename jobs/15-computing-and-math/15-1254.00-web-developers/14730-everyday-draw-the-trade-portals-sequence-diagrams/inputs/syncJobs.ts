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
