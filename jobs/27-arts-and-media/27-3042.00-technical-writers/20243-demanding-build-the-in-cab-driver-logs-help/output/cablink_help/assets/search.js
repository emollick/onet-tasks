/* CabLink Logs help: the search box.
   Needs window.HELP_PAGES from search_data_50.js or search_data_49.js:
   u = page, t = title, s = one-line answer, k = what drivers type, split by "|".
   To teach it a new word, add the word to k for the right page. */
(function () {
  'use strict';
  var box = document.getElementById('search'), out = document.getElementById('results'),
      count = document.getElementById('count'), topics = document.getElementById('topics'),
      SKIP = ' a an the i my me do does did is it to of in on for and or how what where when why can you your with have has at get im ',
      docs = [], i;

  function norm(s) {
    return s.toLowerCase().replace(/[‘’']/g, '')
      .replace(/(\d)\s*[-\/&]\s*(\d)/g, '$1/$2')
      .replace(/[^a-z0-9\/.: ]+/g, ' ').replace(/[.:](?!\d)/g, ' ').replace(/\s+/g, ' ').trim();
  }
  function words(s) {
    var a = norm(s).split(' ').filter(function (w) { return w; }),
        b = a.filter(function (w) { return SKIP.indexOf(' ' + w + ' ') < 0; });
    return b.length ? b : a;
  }
  /* letters to change to turn a into b, giving up past 2 */
  function dist(a, b) {
    if (Math.abs(a.length - b.length) > 2) { return 9; }
    var p = [], q, x, y;
    for (y = 0; y <= b.length; y++) { p[y] = y; }
    for (x = 1; x <= a.length; x++) {
      q = [x];
      for (y = 1; y <= b.length; y++) {
        q[y] = Math.min(p[y] + 1, q[y - 1] + 1, p[y - 1] + (a[x - 1] === b[y - 1] ? 0 : 1));
      }
      p = q;
    }
    return p[b.length];
  }
  for (i = 0; i < window.HELP_PAGES.length; i++) {
    var h = window.HELP_PAGES[i];
    docs.push({ h: h, n: i, phrases: h.k.split('|').map(norm), k: words(h.k.replace(/\|/g, ' ')), t: words(h.t), s: words(h.s) });
  }
  function best(w, list, full) {
    var r = 0, j, v, d;
    for (j = 0; j < list.length; j++) {
      v = list[j];
      if (v === w) { return full; }
      if (w.length > 2 && v.indexOf(w) === 0) { r = Math.max(r, full * 0.7); }
      else if (w.length > 3 && w.replace(/s$|ing$|ed$/, '') === v.replace(/s$|ing$|ed$/, '')) { r = Math.max(r, full * 0.8); }
      else if (w.length > 4 && /^[a-z]+$/.test(w) && v.length > 3) {
        d = dist(w, v);
        if (d === 1 || (d === 2 && w.length > 7)) { r = Math.max(r, full * 0.45); }
      }
    }
    return r;
  }
  function find(q) {
    var nq = norm(q), w = words(q), hits = [];
    if (!nq) { return hits; }
    docs.forEach(function (d) {
      var sc = 0, got = 0, sure = false, j, v, p;
      for (j = 0; j < w.length; j++) {
        v = Math.max(best(w[j], d.k, 10), best(w[j], d.t, 9), best(w[j], d.s, 3));
        if (v) { got++; sc += v; }
        if (d.k.indexOf(w[j]) >= 0 || d.t.indexOf(w[j]) >= 0) { sure = true; }
      }
      if (!got) { return; }
      for (j = 0; j < d.phrases.length; j++) {
        p = d.phrases[j];
        if (p === nq) { sc += 60 - Math.min(j, 20); break; }
        if (nq.length > 2 && p.indexOf(nq) === 0) { sc += 12; nq = nq + '\u0000'; }
      }
      nq = norm(q);
      hits.push({ h: d.h, n: d.n, all: got === w.length, sure: sure, sc: sc * got / w.length });
    });
    if (hits.some(function (x) { return x.all; })) { hits = hits.filter(function (x) { return x.all; }); }
    else { hits = hits.filter(function (x) { return x.sure; }); }
    hits.sort(function (a, b) { return b.sc - a.sc || a.n - b.n; });
    if (hits.length) { var top = hits[0].sc; hits = hits.filter(function (x) { return x.sc >= top * 0.12; }); }
    return hits.slice(0, 8).map(function (x) { return x.h; });
  }
  window.helpFind = find;

  function draw() {
    var q = box.value.trim(), r, li, a, s;
    out.textContent = '';
    topics.hidden = !!q;
    if (!q) { count.textContent = ''; return; }
    r = find(q);
    count.textContent = r.length ? (r.length === 1 ? '1 page' : r.length + ' pages') + ' for “' + q + '”'
      : 'Nothing for “' + q + '”. This help covers Logs only. Try one word, like split, break or red.';
    r.forEach(function (h) {
      li = document.createElement('li'); a = document.createElement('a'); s = document.createElement('span');
      a.href = h.u; a.textContent = h.t; s.className = 'sub'; s.textContent = h.s;
      a.appendChild(s); li.appendChild(a); out.appendChild(li);
    });
  }
  box.addEventListener('input', draw);
  document.getElementById('find').addEventListener('submit', function (e) { e.preventDefault(); draw(); box.blur(); });
  /* keep the words in the address so Back returns to the same results */
  out.addEventListener('click', function () { location.replace('#q=' + encodeURIComponent(box.value.trim())); });
  function start() {
    var m = /^#q=(.*)$/.exec(location.hash);
    if (m) { box.value = decodeURIComponent(m[1]); }
    if (location.hash === '#search') { box.focus(); }
    draw();
  }
  window.addEventListener('pageshow', start);
  window.addEventListener('hashchange', function () { if (location.hash === '#search') { box.focus(); } });
}());
