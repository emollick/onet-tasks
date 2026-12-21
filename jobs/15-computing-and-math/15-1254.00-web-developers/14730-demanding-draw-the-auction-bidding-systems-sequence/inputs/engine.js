'use strict';
/*
 * Rostrum 4.6.1 - bid engine
 * Takes bids off the Redis stream "bidq" one at a time and decides them.
 * One container. Do not scale this service: order of decision is order of queue.
 *
 * Maintainer: T. Wood                                   last change 2026-06-08
 */
const Redis = require('ioredis');
const { Pool } = require('pg');

const CONNECT_URL = process.env.CONNECT_URL;
const CONNECT_TOKEN = process.env.CONNECT_TOKEN;
const LIMIT_THRESHOLD = Number(process.env.LIMIT_THRESHOLD || 1000);
const LIMIT_TIMEOUT_MS = Number(process.env.LIMIT_TIMEOUT_MS || 2500);
const LIMIT_CACHE_TTL_S = Number(process.env.LIMIT_CACHE_TTL_S || 900);

const db = new Pool({ connectionString: process.env.DATABASE_URL, max: 2 });
const redis = new Redis(process.env.REDIS_URL);
const queue = new Redis(process.env.REDIS_URL);

function log(msg, fields = {}) {
  const kv = Object.entries(fields).map(([k, v]) => `${k}=${v}`).join(' ');
  console.log(`${new Date().toISOString()} engine ${msg} ${kv}`.trim());
}

async function answer(id, body) {
  await redis.multi().lpush(`reply:${id}`, JSON.stringify(body)).expire(`reply:${id}`, 30).exec();
}

/* The Exchange holds its bidders' credit limits. Ask, and remember for 15 min. */
async function bidderLimit(bidder) {
  const cached = await redis.get(`limit:${bidder}`);
  if (cached !== null) return Number(cached);

  log('limit enquiry', { bidder });
  const t0 = Date.now();
  try {
    const res = await fetch(`${CONNECT_URL}/v2/bidders/${bidder}/limit`, {
      headers: { authorization: `Bearer ${CONNECT_TOKEN}` },
      signal: AbortSignal.timeout(LIMIT_TIMEOUT_MS),
    });
    if (!res.ok) throw new Error(`status ${res.status}`);
    const { limit } = await res.json();
    await redis.set(`limit:${bidder}`, limit, 'EX', LIMIT_CACHE_TTL_S);
    log('limit answer', { bidder, limit, ms: Date.now() - t0 });
    return Number(limit);
  } catch (err) {
    log('limit failed', { bidder, ms: Date.now() - t0, err: err.message });
    return null;
  }
}

async function decide(id, bid) {
  if (bid.source === 'exchange' && bid.amount >= LIMIT_THRESHOLD) {
    const limit = await bidderLimit(bid.bidder);
    if (limit === null) return answer(id, { disposition: 'rejected', reason: 'limit_unavailable' });
    if (bid.amount > limit) return answer(id, { disposition: 'rejected', reason: 'over_limit' });
  }

  const tx = await db.connect();
  let event = null;
  let body;
  try {
    await tx.query('BEGIN');
    const { rows: [lot] } = await tx.query(
      `SELECT id, lot_no, status, current_amount, next_bid(current_amount) AS asking,
              leader_source, leader_ref
         FROM lots WHERE sale_id = $1 AND lot_no = $2 FOR UPDATE`,
      [bid.sale, bid.lotNo]
    );
    log('read', { ref: bid.ref, lot: bid.lotNo, status: lot?.status, current: lot?.current_amount, asking: lot?.asking });

    if (!lot || lot.status !== 'open') {
      body = { disposition: 'rejected', reason: 'lot_closed' };
    } else if (bid.amount < Number(lot.asking)) {
      body = { disposition: 'rejected', reason: 'below_minimum', asking: Number(lot.asking) };
    } else {
      await tx.query(
        `INSERT INTO bids (lot_id, source, bid_ref, bidder, amount) VALUES ($1, $2, $3, $4, $5)`,
        [lot.id, bid.source, bid.ref, bid.bidder, bid.amount]
      );
      const { rows: [after] } = await tx.query(
        `UPDATE lots
            SET current_amount = $2, leader_source = $3, leader_ref = $4, leader_bidder = $5, updated_at = now()
          WHERE id = $1
      RETURNING next_bid(current_amount) AS asking`,
        [lot.id, bid.amount, bid.source, bid.ref, bid.bidder]
      );
      body = { disposition: 'accepted' };
      event = {
        type: 'lot.price',
        lotNo: bid.lotNo,
        amount: bid.amount,
        asking: Number(after.asking),
        leaderSource: bid.source,
        leaderRef: bid.ref,
        outbidRef: lot.leader_source === 'exchange' ? lot.leader_ref : undefined,
        occurredAt: new Date().toISOString(),
      };
    }
    await tx.query('COMMIT');
  } catch (err) {
    await tx.query('ROLLBACK');
    throw err;
  } finally {
    tx.release();
  }

  log(body.disposition === 'accepted' ? 'commit' : 'reject',
    { ref: bid.ref, lot: bid.lotNo, amt: bid.amount, reason: body.reason ?? '-' });

  if (event) await redis.publish('lotfeed', JSON.stringify(event));
  await answer(id, body);
}

async function take(entry) {
  const [entryId, f] = entry;
  const id = f[f.indexOf('id') + 1];
  const bid = JSON.parse(f[f.indexOf('bid') + 1]);
  log('take', { entry: entryId, ref: bid.ref });
  await decide(id, bid);
  await redis.xack('bidq', 'engine', entryId);
}

async function main() {
  await redis.xgroup('CREATE', 'bidq', 'engine', '$', 'MKSTREAM').catch(() => {});

  // Anything taken but not acknowledged before a restart comes first.
  const left = await queue.xreadgroup('GROUP', 'engine', 'e1', 'STREAMS', 'bidq', '0');
  for (const entry of left?.[0]?.[1] ?? []) await take(entry);

  log('ready');
  for (;;) {
    const got = await queue.xreadgroup(
      'GROUP', 'engine', 'e1', 'COUNT', 1, 'BLOCK', 5000, 'STREAMS', 'bidq', '>'
    );
    if (!got) continue;
    for (const entry of got[0][1]) await take(entry);
  }
}

main().catch((err) => { log('fatal', { err: err.message }); process.exit(1); });
