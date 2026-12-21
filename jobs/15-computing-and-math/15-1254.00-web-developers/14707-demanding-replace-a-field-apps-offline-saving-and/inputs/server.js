// FieldSheet API - phones talk to this, office screens are a separate process (office.js, port 3002)
// on the same database file. nginx in front, TLS ends there.
//
//   node server.js            Node 22, nothing to npm install
//   FS_DB=/srv/fieldsheet/fieldsheet.sqlite PORT=3001
//
// wk

'use strict';
const http = require('node:http');
const { DatabaseSync } = require('node:sqlite');

const PORT = process.env.PORT || 3001;
const db = new DatabaseSync(process.env.FS_DB || './fieldsheet.sqlite');
db.exec('PRAGMA foreign_keys = ON');

const MAX_BODY = 32 * 1024;

const ASSEMBLY_FIELDS = ['site_name', 'address', 'type', 'make', 'model', 'size', 'serial_no',
  'location_note', 'access_note', 'contact_name', 'contact_phone'];
const TEST_FIELDS = ['kind', 'cv1', 'cv2', 'rv', 'air', 'result', 'gauge_id', 'note', 'tested_on'];

const now = () => new Date().toISOString().slice(0, 19) + 'Z';

function json(res, code, obj) {
  const s = JSON.stringify(obj);
  res.writeHead(code, { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(s) });
  res.end(s);
}

function readBody(req, cb) {
  let size = 0;
  const parts = [];
  req.on('data', (c) => { size += c.length; if (size <= MAX_BODY) parts.push(c); });
  req.on('end', () => {
    if (size > MAX_BODY) return cb(413);
    try { cb(null, JSON.parse(Buffer.concat(parts).toString('utf8'))); } catch (e) { cb(400); }
  });
}

// X-Device is the id, the fs_session cookie is the login (8 am to 8 am, then they sign in again)
function whoIs(req) {
  const dev = db.prepare('SELECT d.id AS device_id, d.user_id FROM devices d WHERE d.id = ? AND d.active = 1')
    .get(req.headers['x-device'] || '');
  if (!dev) return null;
  if (process.env.FS_NOAUTH) return dev;                       // local dev
  const m = /(?:^|;\s*)fs_session=([a-f0-9]+)/.exec(req.headers.cookie || '');
  const s = m && db.prepare('SELECT user_id FROM sessions WHERE token = ? AND expires_at > ?').get(m[1], now());
  return s && s.user_id === dev.user_id ? dev : null;
}

function logChange(entity, id, version, field, oldV, newV, who, note) {
  db.prepare(`INSERT INTO changes (entity, entity_id, version, field, old_value, new_value, user_id, via, at, note)
              VALUES (?,?,?,?,?,?,?,?,?,?)`)
    .run(entity, String(id), version, field, oldV == null ? null : String(oldV),
      newV == null ? null : String(newV), who.user_id, 'phone', now(), note || null);
}

const handlers = {
  'assembly.create'(op, who) {
    const b = op.body;
    const last = db.prepare("SELECT MAX(CAST(SUBSTR(id,3) AS INTEGER)) AS n FROM assemblies").get().n;
    const id = 'A-' + (last + 1);
    db.prepare(`INSERT INTO assemblies (id, ${ASSEMBLY_FIELDS.join(', ')}, status, version, updated_at)
                VALUES (?, ${ASSEMBLY_FIELDS.map(() => '?').join(', ')}, 'active', 1, ?)`)
      .run(id, ...ASSEMBLY_FIELDS.map((f) => b[f] ?? ''), now());
    return [200, { ok: true, id }];
  },

  'assembly.update'(op, who) {
    const a = db.prepare('SELECT * FROM assemblies WHERE id = ?').get(op.id);
    if (!a) return [404, { ok: false, error: 'no such assembly' }];
    if (a.status === 'merged') return [409, { ok: false, error: 'merged' }];
    if (a.version !== op.base) return [200, { ok: false, error: 'stale' }];
    const v = a.version + 1;
    for (const f of ASSEMBLY_FIELDS) {
      if (f in op.body && op.body[f] !== a[f]) {
        db.prepare(`UPDATE assemblies SET ${f} = ? WHERE id = ?`).run(op.body[f], a.id);
        logChange('assembly', a.id, v, f, a[f], op.body[f], who);
      }
    }
    db.prepare('UPDATE assemblies SET version = ?, updated_at = ? WHERE id = ?').run(v, now(), a.id);
    return [200, { ok: true, version: v }];
  },

  'visit.update'(op, who) {
    const r = db.prepare('SELECT * FROM visits WHERE id = ?').get(op.id);
    if (!r) return [404, { ok: false, error: 'no such visit' }];
    if (r.version !== op.base) return [200, { ok: false, error: 'stale' }];
    db.prepare('UPDATE visits SET status = ?, version = version + 1, updated_at = ? WHERE id = ?')
      .run(op.body.status, now(), r.id);
    logChange('visit', r.id, r.version + 1, 'status', r.status, op.body.status, who);
    return [200, { ok: true, version: r.version + 1 }];
  },

  'test.create'(op, who) {
    const b = op.body;
    const a = db.prepare('SELECT status FROM assemblies WHERE id = ?').get(b.assembly_id);
    if (!a) return [404, { ok: false, error: 'no such assembly' }];
    if (a.status === 'merged') return [409, { ok: false, error: 'merged' }];
    const g = db.prepare('SELECT cal_due FROM gauges WHERE id = ?').get(b.gauge_id);
    if (!g || b.tested_on > g.cal_due) return [422, { ok: false, error: 'gauge' }];
    const r = db.prepare(`INSERT INTO tests (assembly_id, visit_id, tech_id, ${TEST_FIELDS.join(', ')}, status, version, created_at)
                          VALUES (?,?,?, ${TEST_FIELDS.map(() => '?').join(', ')}, 'live', 1, ?)`)
      .run(b.assembly_id, b.visit_id ?? null, who.user_id, ...TEST_FIELDS.map((f) => b[f] ?? null), now());
    return [200, { ok: true, id: Number(r.lastInsertRowid) }];
  },

  'test.update'(op, who) {
    const t = db.prepare('SELECT * FROM tests WHERE id = ?').get(op.id);
    if (!t) return [404, { ok: false, error: 'no such test' }];
    if (t.filing_id) return [200, { ok: false, error: 'filed' }];
    for (const f of TEST_FIELDS) {
      if (f in op.body && op.body[f] !== t[f]) {
        db.prepare(`UPDATE tests SET ${f} = ? WHERE id = ?`).run(op.body[f], t.id);
        logChange('test', t.id, t.version + 1, f, t[f], op.body[f], who);
      }
    }
    db.prepare('UPDATE tests SET version = version + 1 WHERE id = ?').run(t.id);
    return [200, { ok: true, version: t.version + 1 }];
  },
};

http.createServer((req, res) => {
  const url = new URL(req.url, 'http://x');

  if (req.method === 'GET' && url.pathname === '/api/jobs') {
    const who = whoIs(req);
    if (!who) return json(res, 401, { ok: false, error: 'login' });
    const day = url.searchParams.get('d');
    const visits = db.prepare(`SELECT * FROM visits WHERE tech_id = ? AND scheduled_on = ? ORDER BY id`).all(who.user_id, day);
    const get = db.prepare('SELECT * FROM assemblies WHERE id = ?');
    return json(res, 200, { ok: true, visits, assemblies: visits.map((v) => get.get(v.assembly_id)) });
  }

  if (req.method === 'POST' && url.pathname === '/api/save') {
    const who = whoIs(req);
    if (!who) return json(res, 401, { ok: false, error: 'login' });
    return readBody(req, (err, op) => {
      if (err) return json(res, err, { ok: false });
      const h = handlers[op.kind];
      if (!h) return json(res, 400, { ok: false, error: 'kind' });
      try {
        const [code, out] = h(op, who);
        json(res, code, out);
      } catch (e) {
        console.error(now(), op.kind, op.id, e.message);
        json(res, 500, { ok: false, error: 'server' });
      }
    });
  }

  json(res, 404, { ok: false });
}).listen(PORT, () => console.log('fieldsheet api on', PORT));
