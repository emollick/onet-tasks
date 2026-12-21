'use strict';
/*
 * Rostrum 4.6.1 - Northway Connect v2, outbound
 * Listens to the lot feed and posts what the Exchange needs to know.
 * One container.
 *
 * Maintainer: T. Wood                                   last change 2026-06-02
 */
const Redis = require('ioredis');

const SALE = process.env.SALE_ID;
const CONNECT_URL = process.env.CONNECT_URL;
const CONNECT_TOKEN = process.env.CONNECT_TOKEN;
const RELAY_TIMEOUT_MS = Number(process.env.RELAY_TIMEOUT_MS || 1500);
const BACKOFF_MS = [500, 1000];

const feed = new Redis(process.env.REDIS_URL);

function log(msg, fields = {}) {
  const kv = Object.entries(fields).map(([k, v]) => `${k}=${v}`).join(' ');
  console.log(`${new Date().toISOString()} relay ${msg} ${kv}`.trim());
}
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// our event type -> Connect v2 event type
const TYPES = {
  'lot.opened': 'lot.opened',
  'lot.price': 'lot.price',
  'lot.sold': 'lot.sold',
  'lot.passed': 'lot.passed',
};

let seq = 0;
const waiting = [];
let busy = false;

function toConnect(ev) {
  return {
    seq: ++seq,
    type: TYPES[ev.type],
    lot_no: ev.lotNo,
    amount: ev.amount,
    asking: ev.asking,
    leader: ev.leaderSource && (ev.leaderSource === 'exchange' ? 'exchange' : 'saleroom'),
    leader_ref: ev.leaderSource === 'exchange' ? ev.leaderRef : undefined,
    outbid_ref: ev.outbidRef,
    occurred_at: ev.occurredAt,
  };
}

async function post(body) {
  const res = await fetch(`${CONNECT_URL}/v2/sales/${SALE}/events`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', authorization: `Bearer ${CONNECT_TOKEN}` },
    body: JSON.stringify(body),
    signal: AbortSignal.timeout(RELAY_TIMEOUT_MS),
  });
  if (!res.ok) throw new Error(`status ${res.status}`);
  return res.status;
}

async function deliver(body) {
  const t0 = Date.now();
  for (let attempt = 1; ; attempt++) {
    try {
      const status = await post(body);
      log('sent', { seq: body.seq, type: body.type, lot: body.lot_no, status, attempt, ms: Date.now() - t0 });
      return;
    } catch (err) {
      log('send failed', { seq: body.seq, attempt, err: err.message });
      if (attempt > BACKOFF_MS.length) {
        log('giving up', { seq: body.seq, type: body.type, lot: body.lot_no });
        return;
      }
      await sleep(BACKOFF_MS[attempt - 1]);
    }
  }
}

async function pump() {
  if (busy) return;
  busy = true;
  while (waiting.length) {
    const ev = waiting.shift();
    if (!TYPES[ev.type]) {
      log('skip', { type: ev.type, lot: ev.lotNo });
      continue;
    }
    await deliver(toConnect(ev));
  }
  busy = false;
}

feed.subscribe('lotfeed', () => log('start', { seq }));
feed.on('message', (_channel, raw) => {
  waiting.push(JSON.parse(raw));
  pump();
});
