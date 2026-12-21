/*
 * DriverLine web server, 3.9.0-rc2
 * Express 4 in front of Postgres. One process per container, three containers,
 * TLS ends at the load balancer.
 */
'use strict';

const path = require('path');
const bcrypt = require('bcrypt');
const express = require('express');
const rateLimit = require('express-rate-limit');
const session = require('express-session');
const PgStore = require('connect-pg-simple')(session);
const { Pool } = require('pg');
const { claimReceipt } = require('./receipt-pdf');

const PORT = process.env.PORT || 8080;
const isProd = process.env.NODE_ENV === 'production';
const DIST = path.join(__dirname, 'dist');

// The 3.8 claim route. Ops can open and close it without a deploy.
const v1ClaimsOpen = process.env.V1_DETENTION === 'on';

const DETENTION = { freeMinutes: 120, blockMinutes: 15, blockRate: 5.5, maxBlocks: 32 };
const REASONS = new Set(['no_dock', 'lumper', 'not_ready', 'paperwork', 'other']);
const BOL = /^[A-Z]{4}-(?!0+$)\d{7,10}$/;
const WALL_CLOCK = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/;

const pool = new Pool({ connectionString: process.env.DATABASE_URL, max: 12 });
const app = express();

app.disable('x-powered-by');
app.set('trust proxy', 1);

/* ------------------------------------------------------------------ */
/* Headers                                                             */
/* ------------------------------------------------------------------ */

const CSP = [
  "default-src 'self'",
  "script-src 'self'",
  "style-src 'self'",
  "img-src 'self' data:",
  "font-src 'self'",
  "connect-src 'self'",
  "worker-src 'self'",
  "manifest-src 'self'",
  "object-src 'none'",
  "base-uri 'self'",
  "form-action 'self'",
  "frame-ancestors 'none'",
].join('; ');

// Security wants this enforced on the live site. Elsewhere it only reports.
const CSP_HEADER = isProd ? 'Content-Security-Policy' : 'Content-Security-Policy-Report-Only';

app.use((req, res, next) => {
  res.set(CSP_HEADER, CSP);
  res.set('X-Content-Type-Options', 'nosniff');
  res.set('Referrer-Policy', 'same-origin');
  if (isProd) res.set('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
  next();
});

/* ------------------------------------------------------------------ */
/* Static files                                                        */
/* ------------------------------------------------------------------ */

app.use(
  '/assets',
  express.static(path.join(DIST, 'assets'), { maxAge: 0, etag: true, fallthrough: false })
);

app.get(['/sw.js', '/manifest.webmanifest'], (req, res) => {
  res.set('Cache-Control', 'no-cache');
  res.sendFile(path.join(DIST, req.path));
});

/* ------------------------------------------------------------------ */
/* Sessions                                                            */
/* ------------------------------------------------------------------ */

app.use(
  session({
    name: 'dl.sid',
    store: new PgStore({ pool, tableName: 'web_session' }),
    secret: process.env.SESSION_SECRET,
    resave: false,
    saveUninitialized: false,
    cookie: {
      httpOnly: true,
      secure: isProd,
      sameSite: 'lax',
      maxAge: 14 * 60 * 60 * 1000, // one shift
    },
  })
);

app.use(express.json({ limit: '32kb' }));

const wrap = (handler) => (req, res, next) => handler(req, res, next).catch(next);

function requireSession(req, res, next) {
  if (req.session.driverId) return next();
  return res.status(401).json({ message: 'Sign in first.' });
}

// Nothing from the API is kept by browsers or proxies.
app.use('/api', (req, res, next) => {
  res.set('Cache-Control', 'private, no-store');
  next();
});

/* ------------------------------------------------------------------ */
/* Sign in and out                                                     */
/* ------------------------------------------------------------------ */

// Counted per driver number. A whole terminal can share one address at shift change.
const signInLimit = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 8,
  skipSuccessfulRequests: true,
  keyGenerator: (req) => `pin:${String(req.body.number || '').slice(0, 6)}`,
});

app.post(
  ['/api/v1/login', '/api/v2/login'],
  signInLimit,
  wrap(async (req, res) => {
    const number = String(req.body.number || '');
    const pin = String(req.body.pin || '');
    const { rows } = await pool.query(
      'SELECT id, number, name, pin_hash FROM driver WHERE number = $1 AND active',
      [number]
    );
    const driver = rows[0];
    if (!driver || !(await bcrypt.compare(pin, driver.pin_hash))) {
      return res.status(401).json({ message: 'That driver number and PIN do not match.' });
    }
    await new Promise((resolve, reject) =>
      req.session.regenerate((err) => (err ? reject(err) : resolve()))
    );
    req.session.driverId = driver.id;
    return res.json({ id: driver.id, number: driver.number, name: driver.name });
  })
);

app.post(['/api/v1/logout', '/api/v2/logout'], (req, res, next) => {
  req.session.destroy((err) => {
    if (err) return next(err);
    res.clearCookie('dl.sid');
    return res.status(204).end();
  });
});

/* ------------------------------------------------------------------ */
/* Receipts                                                            */
/* ------------------------------------------------------------------ */

app.get(
  '/api/v2/receipts/:id(\\d+)',
  wrap(async (req, res) => {
    const { rows } = await pool.query(
      `SELECT c.id, c.amount, c.minutes, c.arrived, c.departed, c.bol, c.created_at,
              s.facility, d.name, d.number
         FROM detention_claim c
         JOIN stop s ON s.id = c.stop_id
         JOIN driver d ON d.id = c.driver_id
        WHERE c.id = $1`,
      [req.params.id]
    );
    if (!rows.length) return res.status(404).json({ message: 'No such receipt.' });
    res.type('application/pdf');
    res.set('Content-Disposition', `inline; filename="detention-${rows[0].id}.pdf"`);
    return res.send(await claimReceipt(rows[0]));
  })
);

/* ------------------------------------------------------------------ */
/* Everything below needs a signed-in driver                           */
/* ------------------------------------------------------------------ */

app.use(['/api/v1', '/api/v2'], requireSession);

app.get(
  ['/api/v1/me', '/api/v2/me'],
  wrap(async (req, res) => {
    const { rows } = await pool.query('SELECT id, number, name FROM driver WHERE id = $1', [
      req.session.driverId,
    ]);
    return res.json(rows[0]);
  })
);

app.get(
  ['/api/v1/trips', '/api/v2/trips'],
  wrap(async (req, res) => {
    const { rows } = await pool.query(
      `SELECT t.id, t.number, t.status, t.miles,
              json_agg(json_build_object(
                'id', s.id, 'kind', s.kind, 'facility', s.facility, 'city', s.city,
                'state', s.state, 'notes', s.notes, 'appointment', s.appointment
              ) ORDER BY s.seq) AS stops
         FROM trip t
         JOIN trip_driver td ON td.trip_id = t.id AND td.driver_id = $1
         JOIN stop s ON s.trip_id = t.id
        WHERE t.status IN ('assigned', 'rolling', 'delivered')
        GROUP BY t.id
        ORDER BY min(s.appointment)`,
      [req.session.driverId]
    );
    return res.json({ asOf: new Date().toISOString(), trips: rows });
  })
);

app.put(
  ['/api/v1/trips/:id(\\d+)/sheet', '/api/v2/trips/:id(\\d+)/sheet'],
  wrap(async (req, res) => {
    const b = req.body;
    const numbersOk =
      Number.isInteger(b.odoStart) && Number.isInteger(b.odoEnd) && b.odoEnd > b.odoStart;
    if (!numbersOk || !b.trailer || b.dvir !== true) {
      return res.status(422).json({ message: 'Check the odometer, trailer and inspection box.' });
    }
    const { rowCount } = await pool.query(
      `INSERT INTO trip_sheet (trip_id, driver_id, odo_start, odo_end, fuel, trailer, seal, notes)
       SELECT $1, $2, $3, $4, $5, $6, $7, $8
        WHERE EXISTS (SELECT 1 FROM trip_driver WHERE trip_id = $1 AND driver_id = $2)
       ON CONFLICT (trip_id, driver_id) DO UPDATE
         SET odo_start = EXCLUDED.odo_start, odo_end = EXCLUDED.odo_end, fuel = EXCLUDED.fuel,
             trailer = EXCLUDED.trailer, seal = EXCLUDED.seal, notes = EXCLUDED.notes,
             updated_at = now()`,
      [
        req.params.id,
        req.session.driverId,
        b.odoStart,
        b.odoEnd,
        b.fuel ?? null,
        String(b.trailer).slice(0, 10),
        b.seal ? String(b.seal).slice(0, 14) : null,
        String(b.notes || '').slice(0, 500),
      ]
    );
    if (!rowCount) return res.status(403).json({ message: 'That trip is not yours.' });
    return res.status(204).end();
  })
);

app.get(
  ['/api/v1/settlement', '/api/v2/settlement'],
  wrap(async (req, res) => {
    const period = await pool.query(
      `SELECT to_char(starts_on, 'YYYY-MM-DD') AS "from", to_char(ends_on, 'YYYY-MM-DD') AS "to",
              to_char(pays_on, 'YYYY-MM-DD') AS "paysOn"
         FROM settlement_period WHERE current_date BETWEEN starts_on AND ends_on`
    );
    const { from, to, paysOn } = period.rows[0];
    const { rows } = await pool.query(
      `SELECT to_char(worked_on, 'YYYY-MM-DD') AS day, item, amount::float8 AS amount
         FROM settlement_line
        WHERE driver_id = $1 AND worked_on BETWEEN $2 AND $3
        ORDER BY worked_on, id`,
      [req.session.driverId, from, to]
    );
    const total = rows.reduce((sum, r) => sum + Math.round(r.amount * 100), 0) / 100;
    return res.json({ from, to, paysOn, total, lines: rows });
  })
);

/* ------------------------------------------------------------------ */
/* Detention                                                           */
/* ------------------------------------------------------------------ */

/* Wall clock to wall clock at the stop, so the zone drops out. */
function priceClaim(arrived, departed) {
  const minutes = (Date.parse(`${departed}Z`) - Date.parse(`${arrived}Z`)) / 60000;
  const blocks = Math.min(
    DETENTION.maxBlocks,
    Math.max(0, Math.floor((minutes - DETENTION.freeMinutes) / DETENTION.blockMinutes))
  );
  return { minutes, amount: blocks * DETENTION.blockRate };
}

function claimProblem(b) {
  if (!Number.isInteger(b.tripId) || !Number.isInteger(b.stopId)) return 'Pick the trip and the stop.';
  if (!BOL.test(b.bol || '')) return 'That bill of lading number is not one of ours.';
  if (!WALL_CLOCK.test(b.arrived || '') || !WALL_CLOCK.test(b.departed || '')) return 'Check the times.';
  const { minutes } = priceClaim(b.arrived, b.departed);
  if (!(minutes > 0 && minutes <= 1440)) return 'Check the times.';
  if (!REASONS.has(b.reason)) return 'Pick what held you up.';
  return null;
}

/*
 * The driver comes from the session, never from the body. Relay and team loads
 * have more than one driver and dispatch moves them late, so we check that the
 * stop is on the trip but not who was assigned; payroll looks at that.
 */
async function saveClaim(driverId, b, key) {
  const { minutes, amount } = priceClaim(b.arrived, b.departed);
  const made = await pool.query(
    `INSERT INTO detention_claim
       (driver_id, trip_id, stop_id, bol, arrived, departed, reason, minutes, amount, idempotency_key)
     SELECT $1, s.trip_id, s.id, $4, $5, $6, $7, $8, $9, $10
       FROM stop s WHERE s.id = $3 AND s.trip_id = $2
     ON CONFLICT (idempotency_key) DO NOTHING
     RETURNING id, amount::float8 AS amount`,
    [driverId, b.tripId, b.stopId, b.bol, b.arrived, b.departed, b.reason, minutes, amount, key]
  );
  if (made.rows.length) return { status: 201, claim: made.rows[0] };
  if (key) {
    const old = await pool.query(
      `SELECT id, amount::float8 AS amount FROM detention_claim
        WHERE idempotency_key = $1 AND driver_id = $2`,
      [key, driverId]
    );
    if (old.rows.length) return { status: 200, claim: old.rows[0] };
  }
  return { status: 422, claim: { message: 'That stop is not on that trip.' } };
}

app.post(
  '/api/v1/detention',
  wrap(async (req, res) => {
    if (!v1ClaimsOpen) return res.status(410).json({ message: 'Update DriverLine to send claims.' });
    const problem = claimProblem(req.body);
    if (problem) return res.status(422).json({ message: problem });
    const { status, claim } = await saveClaim(req.session.driverId, req.body, null);
    return res.status(status).json(claim);
  })
);

app.post(
  '/api/v2/detention',
  wrap(async (req, res) => {
    const key = req.get('Idempotency-Key');
    if (!key || key.length > 64) return res.status(400).json({ message: 'Missing idempotency key.' });
    const problem = claimProblem(req.body);
    if (problem) return res.status(422).json({ message: problem });
    const { status, claim } = await saveClaim(req.session.driverId, req.body, key);
    return res.status(status).json(claim);
  })
);

app.get(
  ['/api/v1/detention', '/api/v2/detention'],
  wrap(async (req, res) => {
    const { rows } = await pool.query(
      `SELECT c.id, s.facility, to_char(c.arrived, 'YYYY-MM-DD') AS day, c.minutes,
              c.amount::float8 AS amount, c.status
         FROM detention_claim c JOIN stop s ON s.id = c.stop_id
        WHERE c.driver_id = $1 AND c.created_at > now() - interval '45 days'
        ORDER BY c.created_at DESC LIMIT 25`,
      [req.session.driverId]
    );
    return res.json({ claims: rows });
  })
);

app.use('/api', (req, res) => res.status(404).json({ message: 'Not found.' }));

/* ------------------------------------------------------------------ */
/* App shell and errors                                                */
/* ------------------------------------------------------------------ */

app.get('*', (req, res) => {
  res.set('Cache-Control', 'no-cache');
  res.sendFile(path.join(DIST, 'index.html'));
});

// eslint-disable-next-line no-unused-vars
app.use((err, req, res, next) => {
  const status = err.status || err.statusCode || 500;
  if (status >= 500) console.error(req.method, req.path, err);
  res.status(status).json({ message: status === 404 ? 'Not found.' : 'Something went wrong. Try again.' });
});

app.listen(PORT, () => console.log(`DriverLine on ${PORT} (${process.env.NODE_ENV})`));
