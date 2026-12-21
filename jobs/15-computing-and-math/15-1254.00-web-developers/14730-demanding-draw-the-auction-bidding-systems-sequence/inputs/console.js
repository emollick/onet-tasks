'use strict';
/*
 * Rostrum 4.6.1 - saleroom console
 * Runs on the podium computer. The clerk's screen and the auctioneer's hammer
 * button both post here; the SOLD board listens on /board.
 * Talks straight to Postgres and Redis on the office server over the house LAN
 * so that the room never waits on the internet side.
 *
 * Maintainer: T. Wood                                   last change 2026-05-19
 */
const http = require('http');
const express = require('express');
const { WebSocketServer } = require('ws');
const Redis = require('ioredis');
const { Pool } = require('pg');

const SALE = process.env.SALE_ID;
const db = new Pool({ connectionString: process.env.DATABASE_URL, max: 4 });
const redis = new Redis(process.env.REDIS_URL);
const feed = new Redis(process.env.REDIS_URL);

function log(msg, fields = {}) {
  const kv = Object.entries(fields).map(([k, v]) => `${k}=${v}`).join(' ');
  console.log(`${new Date().toISOString()} console ${msg} ${kv}`.trim());
}

const getLot = async (lotNo) => (await db.query(
  `SELECT *, next_bid(current_amount) AS asking FROM lots WHERE sale_id = $1 AND lot_no = $2`,
  [SALE, lotNo]
)).rows[0];

async function publish(ev) {
  const msg = { ...ev, occurredAt: new Date().toISOString() };
  log('publish', { type: ev.type, lot: ev.lotNo, amt: ev.amount ?? '-' });
  await redis.publish('lotfeed', JSON.stringify(msg));
}

const app = express();
app.use(express.json());
app.use(express.static('public')); // clerk screen

app.post('/open', async (req, res) => {
  const { lotNo, start } = req.body;
  await db.query(
    `UPDATE lots SET status = 'open', current_amount = $3, opened_at = now() WHERE sale_id = $1 AND lot_no = $2`,
    [SALE, lotNo, start]
  );
  log('open', { lot: lotNo, start });
  const lot = await getLot(lotNo);
  await publish({ type: 'lot.opened', lotNo, amount: Number(start), asking: Number(lot.asking) });
  res.json({ ok: true });
});

app.post('/floor-bid', async (req, res) => {
  const { lotNo, amount, paddle } = req.body;
  const lot = await getLot(lotNo);
  log('floor-bid', { lot: lotNo, paddle, amt: amount, current: lot.current_amount, asking: lot.asking });
  if (lot.status !== 'open') return res.status(409).json({ error: 'lot_closed' });
  if (amount < Number(lot.asking)) return res.status(409).json({ error: 'below_minimum', asking: lot.asking });

  await db.query(
    `INSERT INTO bids (lot_id, source, bidder, amount) VALUES ($1, 'floor', $2, $3)`,
    [lot.id, paddle, amount]
  );
  const { rows: [after] } = await db.query(
    `UPDATE lots
        SET current_amount = $2, leader_source = 'floor', leader_ref = NULL, leader_bidder = $3, updated_at = now()
      WHERE id = $1
  RETURNING next_bid(current_amount) AS asking`,
    [lot.id, amount, paddle]
  );
  log('floor-bid written', { lot: lotNo, paddle, amt: amount });
  await publish({
    type: 'lot.price', lotNo, amount, asking: Number(after.asking), leaderSource: 'floor',
  });
  res.json({ ok: true });
});

app.post('/fair-warning', async (req, res) => {
  const { lotNo } = req.body;
  await publish({ type: 'lot.fair_warning', lotNo });
  res.json({ ok: true });
});

app.post('/hammer', async (req, res) => {
  const { lotNo } = req.body;
  log('hammer', { lot: lotNo });
  const { rows: [sold] } = await db.query(
    `UPDATE lots
        SET status = CASE WHEN leader_bidder IS NULL THEN 'passed' ELSE 'sold' END, hammer_at = $3
      WHERE sale_id = $1 AND lot_no = $2 AND status = 'open'
  RETURNING *`,
    [SALE, lotNo, new Date()]
  );
  if (!sold) return res.status(409).json({ error: 'not_open' });
  await publish({
    type: sold.status === 'sold' ? 'lot.sold' : 'lot.passed',
    lotNo,
    amount: Number(sold.current_amount),
    leaderSource: sold.leader_source,
    leaderRef: sold.leader_ref ?? undefined,
  });
  board({ lotNo, status: sold.status, amount: sold.current_amount, buyer: sold.leader_bidder });
  res.json({ ok: true });
});

// UNDO button: take off the last bid, put the lot back to the one before it.
app.post('/undo', async (req, res) => {
  const { lotNo } = req.body;
  const lot = await getLot(lotNo);
  if (lot.status !== 'open') return res.status(409).json({ error: 'not_open' });
  const { rows: [last] } = await db.query(
    `UPDATE bids SET voided = true
      WHERE id = (SELECT id FROM bids WHERE lot_id = $1 AND NOT voided ORDER BY id DESC LIMIT 1)
  RETURNING *`,
    [lot.id]
  );
  const { rows: [prev] } = await db.query(
    `SELECT * FROM bids WHERE lot_id = $1 AND NOT voided ORDER BY amount DESC, id LIMIT 1`,
    [lot.id]
  );
  log('undo', { lot: lotNo, off: last?.amount ?? '-', back_to: prev?.amount ?? '-' });
  if (!last || !prev) return res.status(409).json({ error: 'nothing_to_undo' });
  const { rows: [after] } = await db.query(
    `UPDATE lots
        SET current_amount = $2, leader_source = $3, leader_ref = $4, leader_bidder = $5, updated_at = now()
      WHERE id = $1
  RETURNING next_bid(current_amount) AS asking`,
    [lot.id, prev.amount, prev.source, prev.bid_ref, prev.bidder]
  );
  await publish({
    type: 'lot.price',
    lotNo,
    amount: Number(prev.amount),
    asking: Number(after.asking),
    leaderSource: prev.source,
    leaderRef: prev.source === 'exchange' ? prev.bid_ref : undefined,
  });
  res.json({ ok: true });
});

/* Clerk screen and SOLD board */
const server = http.createServer(app);
const screens = new WebSocketServer({ noServer: true });
const boards = new WebSocketServer({ noServer: true });
server.on('upgrade', (req, sock, head) => {
  const wss = req.url === '/board' ? boards : screens;
  wss.handleUpgrade(req, sock, head, (ws) => wss.emit('connection', ws, req));
});
function board(msg) {
  for (const ws of boards.clients) if (ws.readyState === ws.OPEN) ws.send(JSON.stringify(msg));
}

feed.subscribe('lotfeed');
feed.on('message', (_c, raw) => {
  const ev = JSON.parse(raw);
  log('feed recv', { type: ev.type, lot: ev.lotNo, amt: ev.amount ?? '-' });
  for (const ws of screens.clients) if (ws.readyState === ws.OPEN) ws.send(raw);
});

server.listen(7000, () => log('listening', { port: 7000 }));
