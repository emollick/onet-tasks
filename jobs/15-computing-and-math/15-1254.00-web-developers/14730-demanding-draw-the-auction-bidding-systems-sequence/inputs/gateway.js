'use strict';
/*
 * Rostrum 4.6.1 - gateway
 * Public HTTP API for house bidders, inbound half of Northway Connect v2,
 * and the live feed sockets. Two containers run this file (gateway-1, gateway-2).
 *
 * Maintainer: T. Wood                                   last change 2026-06-04
 */
const http = require('http');
const crypto = require('crypto');
const express = require('express');
const { WebSocketServer } = require('ws');
const Redis = require('ioredis');
const { createPool } = require('generic-pool');
const { Pool } = require('pg');

const NAME = process.env.SERVICE_NAME || 'gateway';
const SALE = process.env.SALE_ID;
const REPLY_WAIT_MS = Number(process.env.REPLY_WAIT_MS || 3000);
const REPLY_KEEP_S = Number(process.env.REPLY_KEEP_S || 600);
const CONNECT_SECRET = process.env.CONNECT_SECRET;

const db = new Pool({ connectionString: process.env.DATABASE_URL, max: 10 });
const redis = new Redis(process.env.REDIS_URL);
const feed = new Redis(process.env.REDIS_URL);

// BLPOP ties up a connection for as long as it waits, so each waiter borrows one.
const waiters = createPool(
  {
    create: async () => new Redis(process.env.REDIS_URL),
    destroy: async (c) => c.disconnect(),
  },
  { min: 4, max: 60 }
);

function log(msg, fields = {}) {
  const kv = Object.entries(fields).map(([k, v]) => `${k}=${v}`).join(' ');
  console.log(`${new Date().toISOString()} ${NAME} ${msg} ${kv}`.trim());
}

const app = express();
app.use(
  express.json({
    limit: '32kb',
    verify: (req, _res, buf) => { req.rawBody = buf; },
  })
);

/* ------------------------------------------------------------------ */
/* Shared: put a bid on the queue and wait for the engine's decision   */
/* ------------------------------------------------------------------ */

async function submitBid(bid) {
  const id = crypto.randomUUID();
  const entry = await redis.xadd('bidq', '*', 'id', id, 'bid', JSON.stringify(bid));
  log('queued', { ref: bid.ref, entry });

  const conn = await waiters.acquire();
  try {
    const hit = await conn.blpop(`reply:${id}`, REPLY_WAIT_MS / 1000);
    return hit ? JSON.parse(hit[1]) : null;
  } finally {
    waiters.release(conn);
  }
}

/* ------------------------------------------------------------------ */
/* House bidders (our own website)                                     */
/* ------------------------------------------------------------------ */

async function requireBidder(req, res, next) {
  const token = (req.headers.authorization || '').replace(/^Bearer /, '');
  const session = token && (await redis.get(`sess:${token}`));
  if (!session) return res.status(401).json({ error: 'sign_in' });
  req.bidder = JSON.parse(session); // { paddle, name, approved }
  if (!req.bidder.approved) return res.status(403).json({ error: 'not_approved' });
  next();
}

app.post('/api/lots/:lotNo/bids', requireBidder, async (req, res) => {
  const bid = {
    source: 'web',
    ref: `W-${crypto.randomBytes(4).toString('hex')}`,
    sale: SALE,
    lotNo: Number(req.params.lotNo),
    bidder: req.bidder.paddle,
    amount: Number(req.body.amount),
  };
  log('web bid received', { ref: bid.ref, lot: bid.lotNo, amt: bid.amount, bidder: bid.bidder });
  const t0 = Date.now();
  const reply = await submitBid(bid);
  if (!reply) return res.status(504).json({ error: 'no_reply' });
  log('web bid answered', { ref: bid.ref, disposition: reply.disposition, wait_ms: Date.now() - t0 });
  res.json(reply);
});

/* ------------------------------------------------------------------ */
/* Northway Connect v2, inbound                                        */
/* ------------------------------------------------------------------ */

function verifyConnect(req, res, next) {
  const want = crypto.createHmac('sha256', CONNECT_SECRET).update(req.rawBody).digest('hex');
  const got = String(req.headers['x-connect-signature'] || '');
  if (got.length !== want.length || !crypto.timingSafeEqual(Buffer.from(got), Buffer.from(want))) {
    return res.status(401).json({ error: 'signature' });
  }
  next();
}

// Sent once for each bidder when the Exchange approves them for the sale.
app.post('/connect/v2/bidders', verifyConnect, async (req, res) => {
  const { bidder, display_name: name } = req.body;
  await db.query(
    `INSERT INTO connect_bidders (sale_id, bidder, display_name, approved_at)
     VALUES ($1, $2, $3, now())
     ON CONFLICT (sale_id, bidder) DO UPDATE SET display_name = EXCLUDED.display_name`,
    [SALE, bidder, name]
  );
  log('connect bidder registered', { bidder });
  res.status(201).json({ bidder });
});

app.post('/connect/v2/bids', verifyConnect, async (req, res) => {
  const { bid_ref: ref, lot_no: lotNo, bidder, amount } = req.body;
  log('connect bid received', { ref, lot: lotNo, amt: amount, bidder });

  // ROS-88: the Exchange may send the same bid_ref again. Give the same answer.
  const prior = await redis.get(`connect:bid:${ref}`);
  if (prior) {
    log('connect bid answered from store', { ref });
    return res.json(JSON.parse(prior));
  }

  const known = await db.query(
    'SELECT 1 FROM connect_bidders WHERE sale_id = $1 AND bidder = $2',
    [SALE, bidder]
  );
  if (known.rowCount === 0) {
    return res.json({ bid_ref: ref, disposition: 'rejected', reason: 'unknown_bidder' });
  }

  const t0 = Date.now();
  const reply = await submitBid({
    source: 'exchange', ref, sale: SALE, lotNo, bidder, amount,
  });
  if (!reply) {
    log('connect bid no reply', { ref, wait_ms: Date.now() - t0 });
    return res.status(504).json({ error: 'no_reply' });
  }

  const body = { bid_ref: ref, disposition: reply.disposition };
  if (reply.reason) body.reason = reply.reason;
  await redis.set(`connect:bid:${ref}`, JSON.stringify(body), 'EX', REPLY_KEEP_S);
  log('connect bid answered', { ref, disposition: reply.disposition, wait_ms: Date.now() - t0 });
  res.json(body);
});

// The Exchange asks for this when it wants the whole position at once.
app.get('/connect/v2/sales/:sale/snapshot', async (req, res) => {
  const { rows } = await db.query(
    `SELECT lot_no, status, current_amount, next_bid(current_amount) AS asking,
            leader_source, leader_ref
       FROM lots WHERE sale_id = $1 ORDER BY lot_no`,
    [req.params.sale]
  );
  res.json({
    sale_id: req.params.sale,
    generated_at: new Date().toISOString(),
    lots: rows.map((r) => ({
      lot_no: r.lot_no,
      status: r.status,
      amount: Number(r.current_amount),
      asking: Number(r.asking),
      leader: r.leader_source === 'exchange' ? 'exchange' : 'saleroom',
      leader_ref: r.leader_source === 'exchange' ? r.leader_ref : null,
    })),
  });
});

app.get('/healthz', (_req, res) => res.send('ok'));

/* ------------------------------------------------------------------ */
/* Live feed to house bidders' browsers                                */
/* ------------------------------------------------------------------ */

const server = http.createServer(app);
const wss = new WebSocketServer({ server, path: '/live' });

wss.on('connection', async (sock) => {
  const { rows } = await db.query(
    `SELECT lot_no, status, current_amount, next_bid(current_amount) AS asking
       FROM lots WHERE sale_id = $1 AND status = 'open'`,
    [SALE]
  );
  sock.send(JSON.stringify({ type: 'hello', lots: rows }));
});

feed.subscribe('lotfeed');
feed.on('message', (_channel, raw) => {
  const ev = JSON.parse(raw);
  log('feed recv', { type: ev.type, lot: ev.lotNo, amt: ev.amount ?? '-' });
  const out = JSON.stringify({
    type: ev.type, lotNo: ev.lotNo, amount: ev.amount, asking: ev.asking, leader: ev.leaderSource,
  });
  for (const sock of wss.clients) {
    if (sock.readyState === sock.OPEN) sock.send(out);
  }
});

server.listen(8080, () => log('listening', { port: 8080 }));
