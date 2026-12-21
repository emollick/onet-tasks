/* site-search.js  -  Carondelet Boiler & Radiator Supply
 * J. Soto, rev 7, 2025-01-30
 * Runs the search box on the web site and on the counter kiosk.
 * Reads window.SEARCH_INDEX (search-index.js). Format is in search-notes.txt.
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.SiteSearch = factory();
}(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var FIELDS = ['title', 'keywords', 'summary', 'body'];
  var DEFAULT_WEIGHTS = { title: 10, keywords: 6, summary: 3, body: 1 };
  var MAX_PINS = 25;       // anything after the 25th pin is ignored
  var MAX_PHRASE = 4;      // longest synonym key, in words
  var MIN_WORD = 2;        // one-character words are thrown away

  function fold(s) {
    return String(s == null ? '' : s)
      .replace(/(\d)([¼-¾⅐-⅞])/g, '$1 $2')
      .normalize('NFKD').replace(/[̀-ͯ]/g, '')
      .replace(/⁄/g, '/')
      .replace(/[‘’′]/g, "'")
      .replace(/[“”″]/g, '"')
      .replace(/[‐-―]/g, '-')
      .toLowerCase();
  }

  function squash(s) { return fold(s).replace(/[^a-z0-9]/g, ''); }

  function stem(w) {        // takes off one final s, nothing cleverer
    return (w.length > 3 && /[^su]s$/.test(w)) ? w.slice(0, -1) : w;
  }

  function Engine(index) {
    var cfg = index.config || {};
    var rewrites = (cfg.rewrites || []).map(function (r) {
      return [fold(r[0]), ' ' + fold(r[1]) + ' '];
    });
    var weights = {};
    FIELDS.forEach(function (f) {
      weights[f] = (cfg.weights && cfg.weights[f] != null) ? cfg.weights[f] : DEFAULT_WEIGHTS[f];
    });

    function words(s) {
      s = fold(s);
      rewrites.forEach(function (r) { if (r[0]) s = s.split(r[0]).join(r[1]); });
      return s.replace(/'/g, '').split(/[^a-z0-9]+/)
        .filter(function (w) { return w.length >= MIN_WORD; }).map(stem);
    }

    var stop = {};
    (cfg.stop || []).forEach(function (w) { words(w).forEach(function (x) { stop[x] = true; }); });

    var syn = {};
    Object.keys(cfg.synonyms || {}).forEach(function (k) {
      var key = words(k).join(' ');
      if (!key) return;
      syn[key] = (syn[key] || []).concat(
        cfg.synonyms[k].map(words).filter(function (a) { return a.length; }));
    });

    var pins = {};
    Object.keys(cfg.pins || {}).slice(0, MAX_PINS).forEach(function (k) {
      pins[words(k).join(' ')] = cfg.pins[k];
    });

    var recs = (index.records || []).map(function (r, i) {
      var sets = {};
      FIELDS.forEach(function (f) {
        var t = Array.isArray(r[f]) ? r[f].join(' ') : r[f], o = Object.create(null);
        words(t).forEach(function (w) { o[w] = true; });
        sets[f] = o;
      });
      return { r: r, i: i, sets: sets, boost: r.boost == null ? 1 : r.boost,
               codes: (r.codes || []).map(function (c) { return [squash(c), c]; }) };
    });

    // best field weight for one word in one record; half marks for a word beginning
    function wordScore(rec, w, prefix) {
      var best = 0;
      FIELDS.forEach(function (f) {
        var set = rec.sets[f];
        if (set[w]) best = Math.max(best, weights[f]);
        else if (prefix) {
          for (var k in set) if (k.length > w.length && k.lastIndexOf(w, 0) === 0) {
            best = Math.max(best, weights[f] * 0.5); break;
          }
        }
      });
      return best;
    }

    // a run of words scores its average, and nothing if any word is missing
    function runScore(rec, run, prefix) {
      var sum = 0;
      for (var i = 0; i < run.length; i++) {
        var s = wordScore(rec, run[i], prefix && i === run.length - 1);
        if (!s) return 0;
        sum += s;
      }
      return sum / run.length;
    }

    function parse(q) {
      var w = words(q), groups = [], i = 0;
      while (i < w.length) {
        var n, key = null;
        for (n = Math.min(MAX_PHRASE, w.length - i); n > 0; n--) {
          if (syn[w.slice(i, i + n).join(' ')]) { key = w.slice(i, i + n).join(' '); break; }
        }
        if (key) { groups.push({ run: w.slice(i, i + n), alts: syn[key], last: i + n === w.length }); i += n; }
        else { if (!stop[w[i]]) groups.push({ run: [w[i]], alts: [], last: i === w.length - 1 }); i++; }
      }
      return groups;
    }

    function codeHit(rec, whole, parts) {
      var best = null;
      rec.codes.forEach(function (c) {
        var pts = 0;
        if (c[0].length < 3) return;
        if (c[0] === whole) pts = 1000;
        else if (parts.indexOf(c[0]) >= 0) pts = 900;
        else if (whole.length >= 4 && c[0].lastIndexOf(whole, 0) === 0) pts = 400;
        if (pts && (!best || pts > best.pts)) best = { pts: pts, code: c[1] };
      });
      return best;
    }

    // returns { mode: 'all' | 'some' | 'none', hits: [{record, score, code}] }
    function search(q) {
      var groups = parse(q), whole = squash(q), hasDigit = /\d/.test(whole);
      var parts = fold(q).split(/\s+/).map(squash)
        .filter(function (p) { return p.length >= 3 && /\d/.test(p); });
      var full = [], some = [];
      recs.forEach(function (rec) {
        var got = 0, sum = 0;
        groups.forEach(function (g) {
          var s = runScore(rec, g.run, g.last);
          g.alts.forEach(function (a) { s = Math.max(s, 0.8 * runScore(rec, a, false)); });
          if (s) { got++; sum += s; }
        });
        var code = (hasDigit && whole.length >= 3) ? codeHit(rec, whole, parts) : null;
        var hit = { record: rec.r, i: rec.i, got: got, code: code ? code.code : null,
                    score: rec.boost * sum + (code ? code.pts + 10 * rec.boost : 0) };
        if (code || (groups.length && got === groups.length)) full.push(hit);
        else if (got) some.push(hit);
      });
      function order(a, b) { return b.score - a.score || a.i - b.i; }
      var hits, mode;
      if (full.length) { hits = full.sort(order); mode = 'all'; }
      else if (some.length) {
        hits = some.sort(function (a, b) { return b.got - a.got || order(a, b); }); mode = 'some';
      } else { hits = []; mode = 'none'; }

      var pin = pins[words(q).join(' ')];
      if (pin) {
        var top = [];
        pin.forEach(function (id) {
          recs.forEach(function (rec) {
            if (rec.r.id === id) top.push({ record: rec.r, i: rec.i, score: 9999, code: null });
          });
        });
        hits = top.concat(hits.filter(function (h) { return pin.indexOf(h.record.id) < 0; }));
        if (top.length) mode = 'all';
      }
      return { mode: mode, hits: hits };
    }

    return { search: search, words: words, parse: parse, size: recs.length };
  }

  return { Engine: Engine };
}));
