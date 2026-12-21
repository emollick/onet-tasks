/* fieldsheet-save.js  v2.3
 *
 * Every form in FieldSheet saves through here. The pages only use these:
 *
 *   FS.save(kind, id, base, body)   kind  'test.create' | 'test.update' | 'assembly.create' |
 *                                         'assembly.update' | 'visit.update'
 *                                   id    record id. For a new one pass null, you get a 'tmp-...' id back
 *                                         and can use it in the next save
 *                                   base  the version number the page loaded (updates only)
 *                                   body  what's on the form
 *   FS.count()                      how many are waiting
 *   FS.onchange = function (n) {}   called when that number changes
 *
 * In localStorage:
 *   fs.device   this phone's id
 *   fs.n        running number, one per save
 *   fs.queue    waiting to go
 *   fs.sent     gone, kept 15 days so we can look back
 */
(function (w) {
  'use strict';

  var URL_SAVE = '/api/save', TIMEOUT = 8000, EVERY = 60000, GIVE_UP = 3;
  var busy = false;

  function get(k, d) { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }
  function put(k, v) { localStorage.setItem(k, JSON.stringify(v)); }

  function save(kind, id, base, body) {
    var q = get('fs.queue', []);
    var n = get('fs.n', 0) + 1;
    put('fs.n', n);
    if (!id) id = 'tmp-' + Math.random().toString(36).slice(2, 8);
    if (kind === 'test.create') body.tested_on = new Date().toISOString().slice(0, 10);
    q.push({ n: n, at: Date.now(), kind: kind, id: id, base: base || null, body: body, tries: 0 });
    put('fs.queue', q);
    changed();
    flush();
    return id;
  }

  function flush() {
    if (busy) return;
    busy = true;
    next(0);
  }

  function next(i) {
    var q = get('fs.queue', []);
    while (i < q.length && q[i].tries >= GIVE_UP) i++;
    if (i >= q.length) { busy = false; return; }
    var op = q[i];

    var x = new XMLHttpRequest();
    x.open('POST', URL_SAVE);
    x.timeout = TIMEOUT;
    x.setRequestHeader('Content-Type', 'application/json');
    x.setRequestHeader('X-Device', get('fs.device', ''));
    x.setRequestHeader('X-Client-Time', String(Date.now()));
    x.onload = function () {
      if (x.status === 200) { done(op, x); next(i); }
      else { failed(op, x.status); next(i + 1); }
    };
    x.onerror = x.ontimeout = function () { failed(op, 0); busy = false; };
    x.send(JSON.stringify({ kind: op.kind, id: op.id, base: op.base, body: op.body }));
  }

  function done(op, x) {
    var q = get('fs.queue', []).filter(function (o) { return o.n !== op.n; });
    var r = {};
    try { r = JSON.parse(x.responseText); } catch (e) {}
    if (r.id && /^tmp-/.test(op.id)) {
      q.forEach(function (o) {
        if (o.id === op.id) o.id = r.id;
        if (o.body.assembly_id === op.id) o.body.assembly_id = r.id;
      });
    }
    put('fs.queue', q);

    var sent = get('fs.sent', []).filter(function (o) { return Date.now() - o.at < 15 * 864e5; });
    op.status = x.status;
    op.len = x.responseText.length;
    sent.push(op);
    put('fs.sent', sent);
    changed();
  }

  function failed(op, status) {
    var q = get('fs.queue', []);
    q.forEach(function (o) { if (o.n === op.n) { o.tries++; o.last = status; } });
    put('fs.queue', q);
  }

  function count() { return get('fs.queue', []).length; }
  function changed() { if (w.FS.onchange) w.FS.onchange(count()); }

  w.FS = { save: save, count: count, onchange: null };
  setInterval(flush, EVERY);
  w.addEventListener('online', flush);
  flush();
})(window);
