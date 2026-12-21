'use strict';
/* The map: one hexagon per O*NET task. WebGL draws the land, a 2D canvas on top draws the words. */
const $ = (s, el = document) => el.querySelector(s);
/* browsers from before 2022 (an iPhone with iOS 15) cannot draw a box with round corners themselves */
CanvasRenderingContext2D.prototype.roundRect ||= function (x, y, w, h, r) { this.moveTo(x + r, y); this.arcTo(x + w, y, x + w, y + h, r); this.arcTo(x + w, y + h, x, y + h, r); this.arcTo(x, y + h, x, y, r); this.arcTo(x, y, x + w, y, r); this.closePath(); };
/* raw: text as it was written, for the request, the AI's files and their names. esc: our own texts, which were typed with straight quotes and get real ones */
const raw = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const esc = s => raw(curl(s));
/* letters that nobody can read. PDFs made from Word take their bullets and boxes from a font of signs, sheet music its notes, and some fonts two letters in one. The first are known; a line with nothing else goes, and what is left becomes … */
const legible = (s, name = '') => {
  if (!/[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f\ue000-\uf8ff]/.test(s)) return s; if (/\.mrc$/i.test(name)) s = s.replace(/\x1f/g, '‡').replace(/[\x1d\x1e]/g, '\n');
  return s.replace(/[\uf0b7\uf0a7]/g, '•').replace(/[\uf06f\uf0a8]/g, '☐').replace(/\x0c/g, '\n').replace(/^[^\S\n]*(?:[\x00-\x08\x0b\x0e-\x1f\x7f-\x9f\ue000-\uf8ff]+[^\S\n]*)+$\n?/gm, '').replace(/(?:[\x00-\x08\x0b\x0e-\x1f\x7f-\x9f\ue000-\uf8ff]+ ?)+/g, m => m.endsWith(' ') ? '… ' : '…');
};
/* a file of data that was read as if it were text */
const noText = f => !/\.(pdf|mrc)$/i.test(f.n) && (f.text.match(/[\x00-\x08\x0b\x0e-\x1f\x7f-\x9f\ufffd]/g) || []).length > .04 * f.text.length;
function curl(s) {
  s = String(s ?? ''); if (!/['"]/.test(s)) return s; s = s.replace(/\\(?=['"])/g, ''); const on = {}, pair = { "'": '‘’', '"': '“”' };
  return s.replace(/['"]/g, (c, k) => {
    const a = s[k - 1] || ' ', b = s[k + 1] || ' ';
    if (c === "'" && /[\p{L}\p{N}]/u.test(a) && /\p{L}/u.test(b)) return '’';                       // don't, a worker's
    if (/[\s([{\/—–‘“'"=-]/.test(a) && /\S/.test(b)) { if (c === "'" && /^(\d\d|em|til|tis|twas|n|d)\b/i.test(s.slice(k + 1)) && !/[^\s(]'(?![\p{L}\p{N}])/u.test(s.slice(k + 1))) return '’'; on[c] = 1; return pair[c][0]; }  // '46 and 'em stand alone
    if (!on[c] && /[\d½¼¾]/.test(a)) return c;                                                  // feet and inches stay straight
    on[c] = 0; return pair[c][1];
  });
}
const fmt = n => Number(n).toLocaleString('en-US');
const plural = (n, one, many) => `${fmt(n)} ${n === 1 ? one : many || one + 's'}`;
/* PROS: how many of 100 professionals would do better, the fourth way to look at the work, is not shown for now (nor what rests on the same answer of the judges). true brings it back here; PROS in code/state.py does the same for the texts and the tables. */
const PROS = false;
/* Two kinds of assignment for a task, and four ways to look at the work: the time of a person it still needs, the time it saves, its mistakes, and how it stands against professionals. Band 5 is best, or the most time saved.
   A row of results: [mistakes that matter, of 100 professionals would do better, title, text file, picture, minutes the AI took, hours for a person from scratch, harmless slips, minutes left for a person, how many of three judges say nothing is left, minutes to read the work] */
const KIND = { e: 'Everyday', h: 'Demanding' };
const WAY = {
  t: { h: 'What is left for a person to do', band: ['', 'Over 2 hours', '45 minutes to 2 hours', '15 to 45 minutes', 'Up to 15 minutes', 'No human effort needed'], of: v => v < .05 ? 5 : v < 15.5 ? 4 : v < 45.5 ? 3 : v < 120.5 ? 2 : 1 },
  s: { h: 'Hours saved on one task', band: ['', 'Under 5 hours', '5 to 10 hours', '10 to 20 hours', '20 to 40 hours', 'Over 40 hours'], of: v => v >= 40.5 ? 5 : v >= 19.5 ? 4 : v >= 9.95 ? 3 : v >= 4.95 ? 2 : 1 },
  m: { h: 'Mistakes that matter', band: ['', 'Seven or more', 'Four to six', 'Two or three', 'One', 'None'], of: v => v < .5 ? 5 : v < 1.5 ? 4 : v < 3.5 ? 3 : v < 6.5 ? 2 : 1 },
  b: { h: 'Professionals who would do better', band: ['', '50 or more of 100', '25 to 49 of 100', '15 to 24 of 100', '10 to 14 of 100', 'Fewer than 10 of 100'], of: v => v < 9.5 ? 5 : v < 14.5 ? 4 : v < 24.5 ? 3 : v < 49.5 ? 2 : 1 } };
const WAYS = [['t', 'Time left'], ['s', 'Time saved'], ['m', 'Mistakes'], ...(PROS ? [['b', 'Professionals']] : [])], BANDS = [5, 4, 3, 2, 1]; let LEVEL = 'e', BY = 't';
/* what each of them takes from a row. Time saved: the hours from scratch, less what is left */
const VAL = { t: r => r[8], s: r => Math.max(0, r[6] - r[8] / 60), m: r => r[0], b: r => r[1] };
/* hours saved have a color scale of their own, and their lists begin with the most */
const hue = (l, by = BY) => (by === 's' ? 'h' : 'g') + l, sign = () => BY === 's' ? -1 : 1;
const bandOf = v => WAY[BY].of(v), BAND = l => WAY[BY].band[l];
const dec = v => v == null ? '' : v > 0 && v < .05 ? 'under 0.1' : v >= 9.95 ? String(Math.round(v)) : (Math.round(v * 10) / 10).toFixed(Number.isInteger(v) ? 0 : 1);
const COUNT = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'];
const mist = n => n ? `${fmt(n)} ${n === 1 ? 'mistake that matters' : 'mistakes that matter'}` : 'No mistake that matters', stand = b => `${Math.round(b)} of 100 professionals would do better`;
/* minutes of a person's time: short for labels, long for sentences */
const mins = v => v < .05 ? '0 min' : v < 1 ? '<1 min' : v < 89.5 ? `${Math.round(v)} min` : `${dec(v / 60)} h`;
const minutes = v => v < .05 ? 'nothing' : v < 1 ? 'under a minute' : v < 89.5 ? plural(Math.round(v), 'minute') : `${dec(v / 60)} hours`;
const left = v => v < .05 ? 'No human effort needed' : `${sentence(minutes(v))} left for a person`;
const hrs = v => v < .95 ? mins(60 * v) : `${+dec(v)} h`, hours = v => v < .95 ? minutes(60 * v) : plural(+dec(v), 'hour');
const gain = v => v < .01 ? 'Saves a person nothing' : `Saves a person about ${hours(v)}`, ONE = { t: v => left(v), s: gain, m: v => mist(v), b: v => stand(v) };
const saved = s => s >= 1 ? '100%' : s > .995 ? 'over 99%' : Math.round(100 * Math.max(0, s)) + '%';
const tag = v => BY === 't' ? mins(v) : BY === 's' ? hrs(v) : BY === 'm' ? dec(v) : String(Math.round(v)); /* the number alone */
const says = i => jury() ? theySay(i) : ONE[BY](SC[i]); /* one task */
const miss = v => `${dec(v)} ${dec(v) === '1' ? 'mistake' : 'mistakes'}`;
const avg = v => ({ t: v < .05 ? 'nothing left to do' : `${mins(v)} left a task`, s: `${hrs(v)} saved a task`, m: `${miss(v)} a task`, b: `${Math.round(v)} of 100 do better` })[BY]; /* many tasks, in few words */
const avgs = v => ({ t: v < .05 ? 'no human effort needed' : `${minutes(v)} left for a person per task`, s: `about ${hours(v)} saved per task`, m: `${miss(v)} that matter${dec(v) === '1' ? 's' : ''} per task`, b: `about ${Math.round(v)} of 100 professionals would do better` })[BY];
const sentence = s => s ? s[0].toUpperCase() + s.slice(1) : s;
const sum = a => a.reduce((x, y) => x + y, 0), mean = a => a.length ? sum(a) / a.length : null;
const span = h => h < 1 ? `${Math.round(h * 60)} minutes` : `${dec(h)} ${h === 1 ? 'hour' : 'hours'}`;
/* hours and minutes, as people say them */
const hm = m => { m = m < 60 ? Math.round(m) : Math.round(m / 5) * 5; const h = Math.floor(m / 60), r = m % 60; return h ? `${plural(h, 'hour')}${r ? ` ${plural(r, 'minute')}` : ''}` : plural(r, 'minute'); };
const median = a => { if (!a.length) return null; const b = [...a].sort((x, y) => x - y), k = b.length >> 1; return b.length % 2 ? b[k] : (b[k - 1] + b[k]) / 2; };
const row = (id, l = LEVEL) => RES[l]?.[id], taskAt = (i, l = LEVEL) => `task-${M.id[i]}${l === 'h' ? '-demanding' : ''}`, has = l => Object.keys(RES[l] || {}).length;
const ZONE = { 1: 'Little or none', 2: 'High school or some training', 3: 'Vocational or associate degree', 4: 'Bachelor’s degree', 5: 'Graduate degree' };
const MISSING = ['', 'hands-on work', 'being there in person', 'live contact with people', 'leading people'];
const DIRS = [[1, 0], [0, 1], [-1, 1], [-1, 0], [0, -1], [1, -1]];
const R3 = Math.sqrt(3) / 2;
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

let M, RES, SEARCH = null, N = 0;
let X, Y, PX, PY, CODE, TINT, KEY = new Map(), LV, SC, TI, ROT = 0; /* ROT: on an upright phone the map is turned a quarter, so computer work is at the top */
let JOB = [], FAM = [], cellOf = new Map();
const cam = { x: 0, y: 0, s: 6 }; let fit = 6, flight = null, dirty = true, reveal = still ? 1 : 0, t0 = 0;
let W = 0, H = 0, DPR = 1, padR = 0, padL = 0, padB = 0, padT = 0;
let hover = -1, selCell = -1, selJob = -1, selFam = -1, show = [0, 1, 1, 1, 1, 1];
let C = {};

/* ---------- loading ---------- */
/* large files can come packed to keep the map within what one page may hold: gzip, written as text. Such a text begins with 91: (13 bits in every two of 91 signs; the sign after the mark says how many bits at the end are filling) or with H4sI (base64) */
const from91 = t => { const D = new Uint8Array(128); let k = 0; for (let c = 33; c < 127; c++) if (c !== 34 && c !== 60 && c !== 92) D[c] = k++; const n = t.length, a = new Uint8Array((13 * (n - 4) / 2 - D[t.charCodeAt(3)]) >> 3); let v = 0, bits = 0, o = 0; for (let i = 4; i < n; i += 2) { v = v << 13 | D[t.charCodeAt(i)] * 91 + D[t.charCodeAt(i + 1)]; bits += 13; while (bits > 7) { bits -= 8; a[o++] = v >> bits; } v &= (1 << bits) - 1; } return a; };
const unpack = async s => { const m = /^"?(91:|H4sI)/.exec(s); if (!m) return s; const t = s.replace(/^"|"\s*$/g, ''); let a; if (m[1] === '91:') a = from91(t); else { const b = atob(t); a = new Uint8Array(b.length); for (let i = 0; i < a.length; i++) a[i] = b.charCodeAt(i); } return new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('gzip'))).text(); };
const getText = u => fetch(u).then(r => { if (!r.ok) throw new Error(u + ' ' + r.status); return r.text(); }).then(unpack), getJSON = u => getText(u).then(JSON.parse);
async function boot() {
  [M, RES, OTH, SECOND, CREW, PICS] = await Promise.all([getJSON('data/map.json'), getJSON('data/results.json'), ...['other', 'second', 'team'].map(f => getJSON(`data/${f}.json`).catch(() => null)), getJSON('data/pics.json').catch(() => ({}))]);
  N = M.q.length; X = new Float32Array(N); Y = new Float32Array(N); PX = new Float32Array(N); PY = new Float32Array(N); CODE = new Float32Array(N); TINT = new Float32Array(N); LV = new Uint8Array(N); SC = new Float32Array(N); TI = new Array(N); MX = new Float32Array(N); MY = new Float32Array(N); ZX = new Float32Array(N).fill(1); ZY = new Float32Array(N).fill(1); DL = new Float32Array(N); GRP = new Uint8Array(N); SPOT = new Float32Array(N * 9);
  FAM = M.fam.map((f, i) => ({ ...f, i, jobs: [], cells: 0, n: [0, 0, 0], box: [0, 0, 0, 0] }));
  JOB = M.jobs.map((j, i) => { const o = { ...j, t: curl(j.t), i, cells: [], box: [0, 0, 0, 0] }; FAM[j.f].jobs.push(o); return o; });
  for (let i = 0; i < N; i++) { PX[i] = M.q[i] + M.r[i] * .5; PY[i] = M.r[i] * R3; KEY.set(M.q[i] * 1000 + M.r[i], i); cellOf.set(M.id[i], i); const j = JOB[M.j[i]], f = FAM[j.f]; j.cells.push(i); f.cells++; f.n[M.k[i]]++; }
  for (const j of JOB) { j.r = Math.sqrt(j.cells.length / Math.PI / R3); j.rc = Math.sqrt(Math.max(j.n[0], 0) / Math.PI / R3); j.share = j.n[0] / j.cells.length; }
  readOther(); setView(...parts()); tally();
  theme(); initGL(); legend(); lede(); resize(true);
  addEventListener('resize', () => { resize(); requestAnimationFrame(squeeze); }); { const o = new ResizeObserver(() => requestAnimationFrame(() => { squeeze(); rehome(); })); o.observe($('#legend')); o.observe($('#lede')); } $('#legend').addEventListener('scroll', fade, { passive: true }); addEventListener('hashchange', () => route());
  new MutationObserver(theme).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', theme);
  t0 = performance.now(); requestAnimationFrame(frame); route(true);
  /* canvas text does not ask for web fonts by itself */
  Promise.allSettled(['400 16px "Alegreya Sans"', '500 16px "Alegreya Sans"', '700 16px "Alegreya Sans"', '800 16px "Alegreya Sans"', 'italic 400 16px "Alegreya Sans"', '800 16px "Alegreya"'].map(f => document.fonts.load(f))).then(() => { dirty = true; wrapCache.clear(); });
  setTimeout(loadSearch, 900);
}
/* computer tasks that were tried but stay without a result, and why; and whether every computer task is done or among these */
let FULL = false, NEAR = false; const why = i => RES.not?.[LEVEL]?.[M.id[i]] || '', going = () => LEVEL === 'e' || (RES.going || '').includes(LEVEL), yet = () => going() ? ' yet' : '', noneYet = () => FULL ? 'no result' : going() ? 'no result yet' : 'not tried';  // going: every computer task gets this kind of assignment, and the rest is on its way
const loadSearch = () => SEARCH ? Promise.resolve(SEARCH) : (loadSearch.p ||= getJSON('data/search.json').then(s => { SEARCH = s; dirty = true; return s; }));

/* fill in the grades for the chosen kind of assignment and the chosen way to grade */
function tally() {
  { const open = sum(FAM.map(f => f.n[0])) - Object.keys({ ...RES[LEVEL], ...RES.not?.[LEVEL] }).length; FULL = open <= 0; NEAR = open <= 5; }  // NEAR: all but a handful, so the run reads as finished
  SHOWN = SRC === 'us' && BY === 's' ? 'hrs' : SRC; for (const o of [...JOB, ...FAM]) Object.assign(o, { lv: [0, 0, 0, 0, 0, 0], ms: [], bs: [], ls: [], hs: [], g: 0 });
  for (let i = 0; i < N; i++) {
    const r = row(M.id[i]), two = jury() && drawn(M.id[i]); LV[i] = SC[i] = TINT[i] = 0; TI[i] = curl(r?.[2] || ''); CODE[i] = [2, 1, 0][M.k[i]]; if (!r || (jury() && !two)) continue;
    SC[i] = two ? mean(two.map(v => v[1])) : VAL[BY](r); LV[i] = bandOf(SC[i]); CODE[i] = 2 + LV[i];
    for (const o of [JOB[M.j[i]], FAM[JOB[M.j[i]].f]]) { if (two) for (const v of two) { o.lv[bandOf(v[1])] += 1 / two.length; o.ls.push(v[1]); o.hs.push(v[2]); } else { o.lv[LV[i]]++; o.ls.push(r[8]); o.hs.push(r[6]); } o.ms.push(r[0]); o.bs.push(r[1]); o.g++; }
  }
  for (const o of [...JOB, ...FAM]) { o.m = mean(o.ms); o.b = mean(o.bs); o.left = mean(o.ls); o.free = o.ls.filter(x => !x).length; o.saved = o.g ? 1 - sum(o.ls) / 60 / sum(o.hs) : null; o.gain = mean(o.hs.map((h, k) => Math.max(0, h - o.ls[k] / 60))); o.av = { t: o.left, s: o.gain, m: o.m, b: o.b }[BY]; }
  for (const j of JOB) if (j.g) for (const i of j.cells) if (CODE[i] === 2) TINT[i] = bandOf(j.av);
  sortOut();
}
/* a new choice: hexagons whose color changes turn over, from left to right */
function recolor() {
  const was = CODE.slice(), tint = TINT.slice(); WAS = SHOWN; tally(); paint(was, tint); reveal = still ? 1 : 0; t0 = performance.now() - 200; legend(); lede(); crumbKey = '?'; dirty = true;
}
function choose(level, by) {
  if (level === LEVEL && by === BY) return; LEVEL = level; BY = by; JB = 'us'; faces.clear(); recolor(); readdress(); if (ARR === 'shares' && settle(1100)) fly(LAY.home, 900); if (!$('#panel').hidden || document.body.classList.contains('sheeted')) route(null);
}
document.addEventListener('click', e => { const b = e.target.closest('[data-level],[data-by]'); if (b) choose(b.dataset.level || LEVEL, b.dataset.by || BY); });
const pick = (what, opts, on) => `<div class="sw${opts.length > 3 ? ' four' : ''}" role="group">${opts.map(([k, n]) => `<button type="button" data-${what}="${k}" aria-pressed="${k === on}">${n}</button>`).join('')}</div>`;
const levels = (long = ' work') => has('e') && has('h') ? pick('level', [['e', 'Everyday' + long], ['h', 'Demanding' + long]], LEVEL) : '';

/* put every task in its place; a quarter turn on upright phones */
function place() {
  for (const o of [...JOB, ...FAM]) { o.sx = o.sy = 0; o.box = [1e9, 1e9, -1e9, -1e9]; }
  for (let i = 0; i < N; i++) {
    const x = MX[i] = ROT ? -PY[i] : PX[i], y = MY[i] = ROT ? PX[i] : PY[i], j = JOB[M.j[i]];
    for (const o of [j, FAM[j.f]]) { o.sx += x; o.sy += y; o.box = [Math.min(o.box[0], x), Math.min(o.box[1], y), Math.max(o.box[2], x), Math.max(o.box[3], y)]; }
  }
  for (const j of JOB) { j.x = j.sx / j.cells.length; j.y = j.sy / j.cells.length; }
  labelPoints();
}
/* where each family's name should sit: deep inland, near the middle */
function labelPoints() {
  const d = new Int16Array(N).fill(-1); let q = [];
  for (let i = 0; i < N; i++) for (const [a, b] of DIRS) if (!KEY.has((M.q[i] + a) * 1000 + M.r[i] + b)) { d[i] = 0; q.push(i); break; }
  while (q.length) { const n = []; for (const i of q) for (const [a, b] of DIRS) { const k = KEY.get((M.q[i] + a) * 1000 + M.r[i] + b); if (k !== undefined && d[k] < 0) { d[k] = d[i] + 1; n.push(k); } } q = n; }
  for (const f of FAM) {
    const cx = f.sx / f.cells, cy = f.sy / f.cells; let best = -1e9;
    for (const j of f.jobs) for (const i of j.cells) { const v = Math.min(d[i], 5) - .22 * Math.hypot(MX[i] - cx, (MY[i] - cy) * 1.4); if (v > best) { best = v; f.x = MX[i]; f.y = MY[i]; } }
  }
}

/* ---------- WebGL ---------- */
let gl, flat, P1, P2, vaoA, vaoC, coastN = 0, HEXES, hexBuf, spotBuf;
const VS1 = `#version 300 es
in vec2 a_c; in vec2 a_p; uniform vec2 u_cam; uniform float u_s; uniform vec2 u_view; uniform float u_ext; uniform float u_rot; out vec2 v_p;
void main(){ v_p=a_c*u_ext; vec2 w=a_p+v_p; if(u_rot>.5) w=vec2(-w.y,w.x); vec2 px=(w-u_cam)*u_s; gl_Position=vec4(px.x/u_view.x*2.,-px.y/u_view.y*2.,0.,1.); }`;
/* a hexagon flies from a_a to a_b (place and size); a_h says how late it leaves */
const VS2 = `#version 300 es
in vec2 a_c; in vec2 a_p; in vec4 a_d; in float a_t; in vec4 a_a; in vec4 a_b; in float a_h; uniform vec2 u_cam; uniform float u_s; uniform vec2 u_view; uniform float u_ext; uniform float u_rot; uniform float u_go; out vec2 v_p; flat out vec4 v_d; flat out vec2 v_w; flat out float v_t; flat out vec2 v_z;
void main(){ float e=clamp(u_go*1.8-a_h*.8,0.,1.); e=e*e*(3.-2.*e); vec4 q=mix(a_a,a_b,e); vec2 d=a_b.xy-a_a.xy; float up=sin(3.14159265*e); q.xy+=vec2(-d.y,d.x)*.07*up; v_z=q.zw*(1.-.3*up*min(1.,length(d)*.1));
  v_p=a_c*u_ext; v_d=a_d; v_w=a_p; v_t=a_t; vec2 l=u_rot>.5?vec2(-v_p.y,v_p.x):v_p; vec2 px=(q.xy+l*v_z-u_cam)*u_s; gl_Position=vec4(px.x/u_view.x*2.,-px.y/u_view.y*2.,0.,1.); }`;
const FS1 = `#version 300 es
precision highp float; in vec2 v_p; uniform vec3 u_col; uniform float u_s; uniform float u_r; uniform float u_round; uniform float u_al; out vec4 o;
void main(){ vec2 p=abs(v_p); float d=u_round>.5?length(v_p):max(p.x,p.x*.5+p.y*.8660254); float aa=.7/u_s; float a=(1.-smoothstep(u_r-aa,u_r+aa,d))*u_al; if(a<=0.) discard; o=vec4(u_col*a,a); }`;
/* u_pal holds two sets of eight colors: before and after a change. u_free: 0 on the map, 1 in the rows, where a hexagon stands alone */
const FS2 = `#version 300 es
precision highp float; in vec2 v_p; flat in vec4 v_d; flat in vec2 v_w; flat in float v_t; flat in vec2 v_z; out vec4 o; uniform float u_tint; uniform float u_free;
uniform float u_s; uniform float u_gap; uniform vec3 u_pal[16]; uniform vec3 u_line; uniform vec3 u_coast; uniform float u_show[6]; uniform float u_reveal; uniform float u_fj; uniform float u_ff; uniform float u_dim; uniform float u_lw;
const vec2 D[6]=vec2[6](vec2(1.,0.),vec2(.5,.8660254),vec2(-.5,.8660254),vec2(-1.,0.),vec2(-.5,-.8660254),vec2(.5,-.8660254));
vec3 tone(int k,int n,int w){ if(k>2) return mix(u_pal[w+2],u_pal[w+k],u_show[k-2]); vec3 f=u_pal[w+k]; if(k==2&&n>0) f=mix(f,u_pal[w+n+2],u_tint*u_show[n]); if(k==1&&n>0) f=mix(f,mix(u_pal[w],u_pal[w+2],.1+.1*float(n)),u_free); return f; }
void main(){
  vec2 p=abs(v_p); float d=max(p.x,p.x*.5+p.y*.8660254); float fw=fwidth(d); float aa=u_free>.001?max(fw*.7,1e-4):.7/u_s; float px=1./u_s; if(d>.5+aa) discard;
  int c=int(v_d.x+.5)&15; int b=int(v_d.x+.5)>>4; vec3 land=u_pal[8]; float gap=c==0?u_gap*u_free:u_gap;
  float t=clamp(u_reveal*2.4-(v_w.x+100.)/200.*1.1-fract(sin(dot(v_w,vec2(12.9898,78.233)))*43758.5453)*.3,0.,1.); t=t*t*(3.-2.*t);
  vec3 f0=tone(b,int(v_t+.5)>>3,0); vec3 f1=tone(c,int(v_t+.5)&7,8); vec3 fill=mix(f0,f1,t);
  if(c>2&&b==2){ if(u_show[c-2]>.5) gap=mix(.28,gap,t); } else if(c!=b){ fill=t<.5?f0:f1; gap=mix(gap,.5,1.-abs(2.*t-1.)); }
  float a=1.-smoothstep(.5-gap-aa,.5-gap+aa,d); vec3 col=mix(mix(land,fill,c==0?0.:a),fill,u_free); float al=mix(1.,a,u_free);
  bool out_=(u_fj>=0.&&abs(v_d.y-u_fj)>.5)||(u_ff>=0.&&abs(v_d.w-u_ff)>.5); if(out_){ col=mix(col,land,u_dim*(1.-u_free)); al*=1.-.66*u_free; }
  int m=int(v_d.z+.5); float l=0.; float k=0.;
  if(u_free<1.) for(int i=0;i<6;i++){ float e=.5-dot(v_p,D[i]); if((m>>i&1)==1) l=max(l,1.-smoothstep(u_lw*px*.5-aa*.6,u_lw*px*.5+aa*.9,e)); if((m>>(i+6)&1)==1) k=max(k,1.-smoothstep(1.1*px-aa*.5,1.1*px+aa,e)); }
  col=mix(col,u_line,l*(1.-u_free)); col=mix(col,u_coast,k*(1.-u_free)); o=vec4(col*al,al); }`;
function prog(vs, fs) {
  const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(h)); gl.attachShader(p, h); }
  ['a_c', 'a_p', 'a_d', 'a_t', 'a_a', 'a_b', 'a_h'].forEach((n, i) => gl.bindAttribLocation(p, i, n)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) console.error(gl.getProgramInfoLog(p));
  const u = {}; const n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i).name.replace('[0]', ''); u[a] = gl.getUniformLocation(p, a); } return { p, u };
}
function initGL() {
  gl = $('#gl').getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance' }); if (!gl) { flat = $('#gl').getContext('2d'); return; }
  P1 = prog(VS1, FS1); P2 = prog(VS2, FS2);
  const quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const A = HEXES = new Float32Array(N * 7), coast = [];
  for (let i = 0; i < N; i++) {
    let m = 0, sea = false; DIRS.forEach(([a, b], k) => { const n = KEY.get((M.q[i] + a) * 1000 + M.r[i] + b); if (n === undefined) { m |= 64 << k; sea = true; } else if (M.j[n] !== M.j[i]) m |= JOB[M.j[n]].f !== JOB[M.j[i]].f ? 64 << k : 1 << k; });
    A.set([PX[i], PY[i], CODE[i] + 16 * Math.min(CODE[i], 2), M.j[i], m, JOB[M.j[i]].f, TINT[i]], i * 7); if (sea) coast.push(PX[i], PY[i], 0, 0, 0, 0, 0);
  }
  coastN = coast.length / 7;
  const mk = data => { const v = gl.createVertexArray(), b = gl.createBuffer(); gl.bindVertexArray(v); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW); for (const [l, n, o] of [[1, 2, 0], [2, 4, 8], [3, 1, 24]]) { gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, n, gl.FLOAT, false, 28, o); gl.vertexAttribDivisor(l, 1); } return [v, b]; };
  [vaoC] = mk(new Float32Array(coast)); [vaoA, hexBuf] = mk(A);
  spotBuf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, spotBuf); gl.bufferData(gl.ARRAY_BUFFER, SPOT, gl.DYNAMIC_DRAW); for (const [l, n, o] of [[4, 4, 0], [5, 4, 16], [6, 1, 32]]) { gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, n, gl.FLOAT, false, 36, o); gl.vertexAttribDivisor(l, 1); }
}
const sendSpots = () => { if (!gl) return; gl.bindBuffer(gl.ARRAY_BUFFER, spotBuf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, SPOT); };
function paint(was, tint) { if (!gl) return; for (let i = 0; i < N; i++) { HEXES[i * 7 + 2] = CODE[i] + 16 * was[i]; HEXES[i * 7 + 6] = TINT[i] + 8 * tint[i]; } gl.bindBuffer(gl.ARRAY_BUFFER, hexBuf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, HEXES); }
const hex3 = h => { h = h.trim().replace('#', ''); if (h.length === 3) h = [...h].map(c => c + c).join(''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16) / 255); };
function theme() {
  const s = getComputedStyle(document.documentElement), v = n => s.getPropertyValue('--' + n).trim();
  for (const n of ['sea', 'sea-1', 'sea-2', 'sea-3', 'land', 'land-part', 'land-line', 'coast', 'todo', 'ink', 'ink-2', 'ink-3', 'mark', 'plate-solid', 'rule', 'g1', 'g2', 'g3', 'g4', 'g5', 'h1', 'h2', 'h3', 'h4', 'h5', 'n0', 'n1', 'n2', 'p1', 'u1', 'u2', 'u3', 'u4']) C[n] = v(n);
  C.dark = hex3(C.ink)[0] > .5; C.body = v('body'); C.display = v('display'); dirty = true; FIELD?.();
}
/* from afar, how strongly untried computer tasks take their job's color; gone by the time single tasks can be read */
const tintNow = () => .46 * clamp((34 - cam.s) / 16, 0, 1) * (1 - FREE);
/* the same land without WebGL, for browsers that have it switched off */
function drawFlat() {
  const c = flat, s = cam.s, r = s / Math.sqrt(3), x0 = wx(-s * 5), x1 = wx(W + s * 5), y0 = wy(-s * 5), y1 = wy(H + s * 5), seen = [], coast = []; c.setTransform(DPR, 0, 0, DPR, 0, 0); c.fillStyle = C.sea; c.fillRect(0, 0, W, H);
  const U = Array.from({ length: 6 }, (_, k) => { const a = Math.PI * (1 / 6 + k / 3 + ROT / 2); return [Math.cos(a) * r, Math.sin(a) * r]; }), edge = k => { const a = (-30 + k * 60 + ROT * 90) * Math.PI / 180, b = a + Math.PI / 3; return [Math.cos(a) * r, Math.sin(a) * r, Math.cos(b) * r, Math.sin(b) * r]; }, E = DIRS.map((_, k) => edge(k));
  for (let i = 0; i < N; i++) if (X[i] > x0 && X[i] < x1 && Y[i] > y0 && Y[i] < y1) { seen.push(i); if (DIRS.some(([a, b]) => !KEY.has((M.q[i] + a) * 1000 + M.r[i] + b))) coast.push(i); }
  for (const [n, w] of [['sea-1', 4.6], ['sea-2', 3], ['sea-3', 1.6]]) { c.fillStyle = C[n]; c.beginPath(); for (const i of coast) { const x = sx(X[i]), y = sy(Y[i]); c.moveTo(x + w * s, y); c.arc(x, y, w * s, 0, 7); } c.fill(); }
  const hexes = (list, k) => { c.beginPath(); for (const i of list) { const x = sx(X[i]), y = sy(Y[i]); U.forEach(([a, b], n) => n ? c.lineTo(x + a * k, y + b * k) : c.moveTo(x + a * k, y + b * k)); } c.fill(); }, gap = .07 * Math.min(1, Math.max(0, (s - 7) / 14)), col = PAL[SHOWN][0];
  c.fillStyle = C.land; hexes(seen, 1.04); const out = i => (selJob >= 0 && M.j[i] !== selJob) || (selJob < 0 && selFam >= 0 && JOB[M.j[i]].f !== selFam);
  for (const dim of [1, 0]) { c.globalAlpha = dim ? .38 : 1; for (let k = 1; k < 8; k++) { const l = seen.filter(i => (k > 2 && !show[k - 2] ? 2 : k) === k && (CODE[i] > 2 && !show[CODE[i] - 2] ? 2 : CODE[i]) === k && out(i) === !!dim); if (l.length) { c.fillStyle = C[col[k]]; hexes(l, 1 - gap); } } } c.globalAlpha = 1;
  const tn = tintNow(); if (tn > 0) for (const k of BANDS) if (show[k]) { const l = seen.filter(i => CODE[i] === 2 && TINT[i] === k && !out(i)); if (l.length) { c.globalAlpha = tn; c.fillStyle = C[hue(k)]; hexes(l, 1 - gap); } } c.globalAlpha = 1;
  const lines = (test, color, w) => { c.beginPath(); for (const i of seen) for (let k = 0; k < 3; k++) { const n = KEY.get((M.q[i] + DIRS[k][0]) * 1000 + M.r[i] + DIRS[k][1]); if (!test(i, n)) continue; const x = sx(X[i]), y = sy(Y[i]), e = E[k]; c.moveTo(x + e[0], y + e[1]); c.lineTo(x + e[2], y + e[3]); } for (const i of coast) for (let k = 3; k < 6; k++) { const n = KEY.get((M.q[i] + DIRS[k][0]) * 1000 + M.r[i] + DIRS[k][1]); if (n !== undefined || !test(i, n)) continue; const x = sx(X[i]), y = sy(Y[i]), e = E[k]; c.moveTo(x + e[0], y + e[1]); c.lineTo(x + e[2], y + e[3]); } c.strokeStyle = color; c.lineWidth = w; c.stroke(); };
  lines((i, n) => n !== undefined && M.j[n] !== M.j[i] && JOB[M.j[n]].f === JOB[M.j[i]].f, C['land-line'], s < 9 ? .8 : s < 20 ? 1.1 : 1.8); lines((i, n) => n === undefined || JOB[M.j[n]].f !== JOB[M.j[i]].f, C.coast, 1.4);
}
function drawGL() {
  if (!gl) return flat && (LAY ? flatRows() : drawFlat()); const { x, y, s } = cam, S = s * DPR, cx = x + (padR - padL) / 2 / s, cy = y + (padB - padT) / 2 / s;
  gl.viewport(0, 0, gl.canvas.width, gl.canvas.height); gl.clearColor(...hex3(C.sea), 1); gl.clear(gl.COLOR_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  const common = (P, ext) => { gl.useProgram(P.p); gl.uniform2f(P.u.u_cam, cx, cy); gl.uniform1f(P.u.u_s, S); gl.uniform2f(P.u.u_view, gl.canvas.width, gl.canvas.height); gl.uniform1f(P.u.u_ext, ext); gl.uniform1f(P.u.u_rot, ROT); };
  if (FREE < 1) { gl.bindVertexArray(vaoC); for (const [c, r] of [['sea-1', 4.6], ['sea-2', 3], ['sea-3', 1.6]]) { common(P1, r + 2 / S); gl.uniform1f(P1.u.u_al, 1 - FREE); gl.uniform3fv(P1.u.u_col, hex3(C[c])); gl.uniform1f(P1.u.u_r, r); gl.uniform1f(P1.u.u_round, 1); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, coastN); }
    gl.bindVertexArray(vaoA); common(P1, .62 + 2 / S); gl.uniform3fv(P1.u.u_col, hex3(C.land)); gl.uniform1f(P1.u.u_r, .5 + .8 / S); gl.uniform1f(P1.u.u_round, 0); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, N); }
  gl.bindVertexArray(vaoA); common(P2, .6); const u = P2.u, gap = .035 * Math.min(1, Math.max(0, (s - 7) / 14)); gl.uniform1f(u.u_gap, gap + (Math.max(gap, clamp(.32 / s, .012, .09)) - gap) * FREE); gl.uniform3fv(u.u_pal, both()); gl.uniform1f(u.u_free, FREE); gl.uniform1f(u.u_go, GO); gl.uniform3fv(u.u_line, hex3(C['land-line'])); gl.uniform3fv(u.u_coast, hex3(C.coast)); gl.uniform1fv(u.u_show, show); gl.uniform1f(u.u_reveal, reveal); gl.uniform1f(u.u_tint, tintNow());
  gl.uniform1f(u.u_fj, selJob); gl.uniform1f(u.u_ff, selJob < 0 ? selFam : -1); gl.uniform1f(u.u_dim, .62); gl.uniform1f(u.u_lw, (s < 9 ? .8 : s < 20 ? 1.1 : 1.8) * DPR); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, N);
}

/* ---------- words ---------- */
const ink = $('#ink'), cx2 = ink.getContext('2d'); const wrapCache = new Map();
const sx = x => (x - cam.x) * cam.s + (W - padR + padL) / 2, sy = y => (y - cam.y) * cam.s + (H - padB + padT) / 2;
const wx = px => (px - (W - padR + padL) / 2) / cam.s + cam.x, wy = py => (py - (H - padB + padT) / 2) / cam.s + cam.y;
function cellAt(px, py) {
  if (LAY) return cellIn(px, py);
  const a = wx(px), b = wy(py), x = ROT ? b : a, y = ROT ? -a : b, r = y / R3, q = x - r / 2; let rq = Math.round(q), rr = Math.round(r); const rs = Math.round(-q - r), dq = Math.abs(rq - q), dr = Math.abs(rr - r), ds = Math.abs(rs + q + r);
  if (dq > dr && dq > ds) rq = -rr - rs; else if (dr > ds) rr = -rq - rs; return KEY.get(rq * 1000 + rr) ?? -1;
}
/* width: one number, or one for each line where a hexagon gets narrower */
function wrap(text, font, width, max) {
  const each = Array.isArray(width), at = n => each ? width[Math.min(n, width.length - 1)] : width, k = font + '|' + (each ? width.map(Math.round) : Math.round(width)) + '|' + max + '|' + text; let r = wrapCache.get(k); if (r) return r; if (wrapCache.size > 6000) wrapCache.clear();
  cx2.font = font; const words = text.split(/\s+/), end = n => { let z = r[n]; while (z && cx2.measureText(z + '…').width > at(n)) z = z.slice(0, -1); r[n] = z.trimEnd() + '…'; }; r = []; let l = '';
  for (const w of words) { const t = l ? l + ' ' + w : w; if (cx2.measureText(t).width <= at(r.length) || !l) l = t; else { r.push(l); l = w; if (r.length === max) break; } }
  if (r.length < max) r.push(l); else end(max - 1); if (each) r.forEach((t, n) => { if (cx2.measureText(t).width > at(n) + 1) end(n); });
  wrapCache.set(k, r); return r;
}
const halo = (t, x, y, w) => { cx2.lineWidth = w; cx2.strokeText(t, x, y); cx2.fillText(t, x, y); };
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const onInk = (lv, by = 't') => by === 's' ? inkOn(C['h' + lv]) : C.dark ? (lv >= 2 ? '#0c1a20' : '#fff') : (lv === 2 || lv === 3 ? '#14252d' : lv === 4 ? '#0a2a25' : '#fff');
/* what is written inside one hexagon; s: its width on the screen */
function inHex(i, s, dim) {
  const c = cx2, x = sx(X[i]), y = sy(Y[i]), lv = LV[i]; c.globalAlpha = dim ? .35 : 1; c.textAlign = 'center';
  if (SRC !== 'us') return inOther(i, s, x, y);
      const colr = lv && show[lv] && !dim ? onInk(lv, BY) : C['ink-2'];
      if (s < 88) { if (lv && s >= 34) { c.fillStyle = colr; c.font = `700 ${clamp(s * .31, 12, 21)}px ${C.body}`; c.fillText(tag(SC[i]), x, y + 1); } }
      else {
        const thumb = lv ? thumbFor(i) : null, text = lv ? TI[i] : curl(SEARCH?.tasks[M.id[i]] || ''); const fs = clamp(s * .088, 11.5, 19), font = `${lv ? 700 : 400} ${fs}px ${C.body}`, lh = fs * 1.16;
        /* under a picture the title is in the narrowing part of the hexagon; d: how far below the middle a line ends */
        const scoreH = lv ? fs * 1.9 : 0, gap = thumb ? fs * .5 : 0, low = (lh * 2 + scoreH + s * .39 + gap) / 2, room = d => Math.min(.74 * s, (ROT ? 1.155 * (s - d) : 2 * s - d / .289) - fs * .9);
        const lines = thumb ? s < 165 ? [] : wrap(text, font, [room(low - lh), room(low)], 2) : wrap(text, font, s * .78, lv ? 4 : 5), th = thumb ? s * (lines.length ? .39 : .54) : 0; let yy = y - (lines.length * lh + scoreH + th + gap) / 2;
        c.fillStyle = colr;
        if (thumb) { const a = thumb.w / thumb.h, w = Math.min(s * .7, th * a), h = w / a; c.save(); c.shadowColor = '#0005'; c.shadowBlur = 8; c.shadowOffsetY = 2; c.fillStyle = '#fff'; c.fillRect(x - w / 2, yy, w, h); c.restore(); c.drawImage(thumb.img, thumb.x, thumb.y, thumb.w, thumb.h, x - w / 2, yy, w, h); yy += th + gap; c.fillStyle = colr; }
        if (lv) { const t = BY === 'm' ? plural(SC[i], 'mistake') : BY === 'b' ? `${SC[i]} of 100` : BY === 's' ? `${sentence(hours(SC[i]))} saved` : SC[i] ? `${mins(SC[i])} left to do` : 'Nothing left to do'; c.font = `800 ${fs * 1.55}px ${C.body}`; const wide = c.measureText(t).width / (s * (ROT ? .68 : .76)); if (wide > 1) c.font = `800 ${fs * 1.55 / wide}px ${C.body}`; c.fillText(t, x, yy + fs * .75); yy += scoreH; }
        c.font = font; for (const l of lines) { c.fillText(l, x, yy + lh / 2); yy += lh; }
      }
}
/* the same when another study colors the map: the task and what the study says about it */
function inOther(i, s, x, y) {
  const c = cx2, G = groups()[GRP[i]], col = inkOn(C[LAY ? G.c : PAL[SRC][0][G.k]]); if (s < 88) return; const fs = clamp(s * .088, 11.5, 19), f = `${LV[i] ? 700 : 400} ${fs}px ${C.body}`, w = s * (ROT ? .68 : .76), l = wrap(TI[i] || SEARCH?.tasks[M.id[i]] || '', f, w, 4), h = `800 ${fs * 1.12}px ${C.body}`, k = wrap(SRC === 'used' ? LISTED[i] ? USE === 'n' || GOOD[i] < 0 ? `${fmt(LISTED[i])} conversations` : `${GOOD[i]}% successful` : 'Not listed' : G.n, h, w, 2), lh = fs * 1.16, all = k.length * lh * 1.1 + fs * .35 + l.length * lh; let yy = y - all / 2;
  c.fillStyle = col; c.font = h; for (const t of k) { c.fillText(t, x, yy + lh * .55); yy += lh * 1.1; } yy += fs * .35; c.font = f; for (const t of l) { c.fillText(t, x, yy + lh / 2); yy += lh; }
}
const lum = h => { const [r, g, b] = hex3(h).map(v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; }, inkOn = h => lum(h) > .28 ? '#14252d' : '#fff';
function drawInk() {
  tick++; ink.style.opacity = veil(); if (LAY) return drawRows(); const c = cx2, s = cam.s; c.setTransform(DPR, 0, 0, DPR, 0, 0); c.clearRect(0, 0, W, H); c.lineJoin = 'round'; c.textAlign = 'center'; c.textBaseline = 'middle';
  const x0 = wx(-s), x1 = wx(W + s), y0 = wy(-s), y1 = wy(H + s);
  /* inside the hexagons */
  if (s >= 30) {
    const vis = [], [ax, bx, ay, by] = ROT ? [y0, y1, -x1, -x0] : [x0, x1, y0, y1], r0 = Math.floor(ay / R3), r1 = Math.ceil(by / R3);
    for (let r = r0; r <= r1; r++) for (let q = Math.floor(ax - r / 2); q <= Math.ceil(bx - r / 2); q++) { const i = KEY.get(q * 1000 + r); if (i !== undefined) vis.push(i); }
    for (const i of vis) inHex(i, s, (selJob >= 0 && M.j[i] !== selJob) || (selJob < 0 && selFam >= 0 && JOB[M.j[i]].f !== selFam));
    c.globalAlpha = 1;
  }
  /* outlines of the hovered and chosen places */
  const ring = (i, col, w) => { const x = sx(X[i]), y = sy(Y[i]), r = s / Math.sqrt(3); c.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI * (1 / 6 + k / 3 + ROT / 2); c.lineTo(x + r * Math.cos(a), y + r * Math.sin(a)); } c.closePath(); c.strokeStyle = col; c.lineWidth = w; c.stroke(); };
  const outline = (cells, test, col, w) => { const r = s / Math.sqrt(3); c.beginPath(); for (const i of cells) DIRS.forEach(([a, b], k) => { const n = KEY.get((M.q[i] + a) * 1000 + M.r[i] + b); if (n !== undefined && test(n)) return; const a0 = (-30 + k * 60 + ROT * 90) * Math.PI / 180, a1 = a0 + Math.PI / 3, x = sx(X[i]), y = sy(Y[i]); c.moveTo(x + r * Math.cos(a0), y + r * Math.sin(a0)); c.lineTo(x + r * Math.cos(a1), y + r * Math.sin(a1)); }); c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.stroke(); };
  if (hover >= 0 && mode() !== 'fam' && M.j[hover] !== selJob) outline(JOB[M.j[hover]].cells, n => M.j[n] === M.j[hover], C.ink, 1.6);
  if (selJob >= 0) outline(JOB[selJob].cells, n => M.j[n] === selJob, C.mark, 2.4);
  if (hover >= 0 && mode() === 'task') ring(hover, C.ink, 2); if (selCell >= 0) ring(selCell, C.mark, 4);
  /* names */
  const put = [], free = (x, y, w, h) => { for (const p of put) if (x < p[0] + p[2] && x + w > p[0] && y < p[1] + p[3] && y + h > p[1]) return false; put.push([x, y, w, h]); return true; }; if (document.body.classList.contains('deep')) for (const q of ['#crumbs', '#find']) { const r = $(q).getBoundingClientRect(); if (r.width) put.push([r.x - 4, r.y - 4, r.width + 8, r.height + 8]); } const bars = [...put]; /* no label under the trail or the search field at the top */
  const haloCol = C.dark ? '#0c1a20' : '#ffffff';
  if (s >= 12.5 && s < 42) {
    const list = JOB.filter(j => j.x > x0 - 3 && j.x < x1 + 3 && j.y > y0 - 3 && j.y < y1 + 3).sort((a, b) => (b.i === selJob) - (a.i === selJob) || b.n[0] + Math.log10(b.e || 1) * 2 - a.n[0] - Math.log10(a.e || 1) * 2);
    const fs = clamp(8.5 + s * .2, 11.5, 19), font = `700 ${fs}px ${C.body}`, lh = fs * 1.06; c.lineJoin = 'round';
    for (const j of list) {
      const lines = wrap(j.t.replace(/, Except.*$/, ''), font, Math.max(74, j.r * 1.7 * s), s < 22 ? 2 : 3); c.font = font; const w = Math.max(...lines.map(l => c.measureText(l).width)) + 6, h = lines.length * lh;
      const x = sx(j.x), y = sy(j.y) + (s >= 30 ? Math.min(j.rc + .25, Math.max(j.r - .9, .4)) * s + h / 2 - (j.rc + .25 > j.r - .9 ? 0 : 0) : 0); if (!free(x - w / 2, y - h / 2 - 1, w, h + 2) && j.i !== selJob) continue;
      c.fillStyle = C.ink; c.strokeStyle = haloCol; c.globalAlpha = (selJob >= 0 && j.i !== selJob) ? .5 : 1; lines.forEach((l, k) => halo(l, x, y - h / 2 + lh * (k + .5), 3.4)); c.globalAlpha = 1;
    }
  }
  if (s >= 42) for (const j of JOB) { if (j.box[2] < x0 || j.box[0] > x1 || j.box[3] < y0 || j.box[1] > y1) continue; const top = j.cells.reduce((a, b) => Y[b] < Y[a] - .01 ? b : a), x = sx(X[top]), font = `700 ${s < 88 ? 14.5 : 16}px ${C.body}`; let y = sy(Y[top]) - s * .5; c.font = font; c.globalAlpha = selJob >= 0 && j.i !== selJob ? .45 : 1; const w = c.measureText(j.t).width + 20; if (j.i === selJob) for (const p of bars) if (x - w / 2 < p[0] + p[2] && x + w / 2 > p[0] && y - 14 < p[1] + p[3] && y + 14 > p[1]) y = p[1] + p[3] + 15; if (selJob >= 0 && j.i !== selJob && JOB[selJob].cells.some(i => Math.abs(sx(X[i]) - x) < w / 2 + s * .5 && Math.abs(sy(Y[i]) - y) < s * .6 + 8)) continue; if (!free(x - w / 2, y - 14, w, 28)) continue; c.fillStyle = j.i === selJob ? C.mark : C.ink; c.beginPath(); c.roundRect(x - w / 2, y - 14, w, 28, 6); c.fill(); c.fillStyle = j.i === selJob && C.dark ? '#2b0f20' : C['plate-solid']; c.fillText(j.t, x, y + 1); c.globalAlpha = 1; }
  if (s < 15) {
    const fs = clamp(s * 2.1, 12.5, 27); c.globalAlpha = clamp((15 - s) / 2.5, 0, 1); if ('letterSpacing' in c) c.letterSpacing = (fs * .02).toFixed(1) + 'px'; c.strokeStyle = haloCol;
    for (const f of [...FAM].sort((a, b) => b.cells - a.cells)) {
      const small = f.cells < 420, z = small ? Math.max(12, fs * .82) : fs; c.font = `800 ${z}px ${C.display}`; const lines = wrap(f.s, c.font, Math.max(70, (f.box[2] - f.box[0]) * s * .8), 2), lh = z * .98, x = sx(f.x), sub = s <= 4.4 ? '' : SRC !== 'us' ? brief(f) : f.g > 9 ? avg(f.av) : ''; let y = sy(f.y) - (sub ? z * .45 : 0);
      const wide = Math.max(...lines.map(l => c.measureText(l).width)), tall = lines.length * lh + (sub ? z * .8 : 0), at = [0, -.6, .6, -1.2, 1.2, 1.8, -1.8].find(k => free(x - wide / 2, y + k * z - lines.length * lh / 2, wide, tall)); if (at === undefined) continue; y += at * z;
      c.fillStyle = C.ink; lines.forEach((l, k) => halo(l, x, y + (k - (lines.length - 1) / 2) * lh, 4.5));
      if (sub) { const z2 = Math.max(11.5, z * .74); c.font = `500 ${z2}px ${C.body}`; if ('letterSpacing' in c) c.letterSpacing = '0px'; halo(sub, x, y + (lines.length - 1) / 2 * lh + z * .5 + z2 * .62, 4); if ('letterSpacing' in c) c.letterSpacing = (fs * .02).toFixed(1) + 'px'; }
    }
    if ('letterSpacing' in c) c.letterSpacing = '0px'; c.globalAlpha = 1;
  }
  margins(c, s, free);
}
/* a family in two or three words when another study colors the map */
const brief = f => { const c = counts(f.jobs.flatMap(j => j.cells)), p = k => Math.round(100 * c.n[k] / c.all); return `${p(0)}% ${SRC === 'pred' ? 'expected' : 'in use'}`; };
/* what the directions on the map mean, printed in the sea; a pair is left out where names or the button leave no room for it */
function margins(c, s, free) {
  if (s > fit * 1.7) return; const z = clamp(s * 1.9, 11.5, 17); c.font = `italic 400 ${z}px ${C.body}`; c.fillStyle = C['ink-2']; c.globalAlpha = clamp((fit * 1.7 - s) / (fit * .4), 0, 1);
  const up = -Math.PI / 2, cta = $('#start .cta')?.getBoundingClientRect(), clear = (x, y, w, h) => !(cta?.width && x < cta.right + 8 && x + w > cta.left && y < cta.bottom && y + h > cta.top) && free(x, y, w, h);
  const put = (...pair) => { const at = pair.map(([t, x, y, a, dx, dy]) => { const w = c.measureText(t).width, [bw, bh] = a ? [z, w] : [w, z]; for (const k of [0, .7, 1.4]) { const X = sx(x) + dx * k * z, Y = sy(y) + dy * k * z; if (clear(X - bw / 2, Y - bh / 2, bw, bh)) return [t, X, Y, a]; } });
    if (at.every(Boolean)) for (const [t, x, y, a] of at) { c.save(); c.translate(x, y); c.rotate(a); c.fillText(t, 0, 0); c.restore(); } };
  if (ROT) { put(['more of the job is at a computer \u2191', 3, -105.5, 0, 0, -1], ['less of the job is at a computer \u2193', 4, 101.5, 0, 0, 1]); put(['\u2190 more work with machines', -67.5, 2, up, -1, 0], ['more work with people \u2192', 67.5, 0, up, 1, 0]); }
  else { put(['\u2190 more of the job is at a computer', -100.5, -21, up, -1, 0], ['less of the job is at a computer \u2192', 99.8, -2, up, 1, 0]); put(['more work with people \u2191', -14, -64.6, 0, 0, -1], ['more work with machines and materials \u2193', 4, 65.2, 0, 0, 1]); }
  c.globalAlpha = 1;
}
const mode = () => cam.s < Math.max(13, fit * 1.55) ? 'fam' : cam.s < 44 ? 'job' : 'task';

/* ---------- pictures of the work ---------- */
const once = {}, sprites = new Map(); const load = u => once[u] ||= getJSON(PICS[u.slice(5, -5)] ? '/_blob/' + PICS[u.slice(5, -5)] : u).catch(e => { delete once[u]; console.error(e); return null; });
const loadJobs = () => load('data/jobs.json'), loadTask = (id, l = LEVEL) => row(id, l) ? load(`data/${l}${row(id, l)[3]}.json`).then(c => c && c[id]) : Promise.resolve(null);
/* each sheet holds many pictures; the ones used longest ago are let go so memory stays small */
const KEEP = W0 => W0 < 821 ? 9 : 22; let tick = 0, PICS = {}; /* PICS: where a sheet of pictures (a12) or a file of texts (e12) is kept if it is not a file of this page */
function sprite(k) {
  let im = sprites.get(k); if (!im) { im = new Image(); im.decoding = 'async'; im.onload = () => { im.ok = true; dirty = true; }; im.src = PICS[k] ? '/_blob/' + PICS[k] : `img/${k}.webp`; sprites.set(k, im); if (sprites.size > KEEP(innerWidth)) { const old = [...sprites].filter(([, v]) => v.ok && v !== im).sort((a, b) => a[1].used - b[1].used)[0]; if (old && tick - old[1].used > 2) sprites.delete(old[0]); } }
  im.used = tick; return im;
}
const faces = new Map(); /* the full page of a task that has been opened, sharper than its thumbnail */
function thumbFor(i) {
  const id = M.id[i], f = i === selCell && faces.get(id), p = f && sprite(f[4]).ok ? f : row(id)?.[4]; if (!p) return null; const im = sprite(p[4]); return im.ok ? { img: im, x: p[0], y: p[1], w: p[2], h: Math.min(p[3], p[2] * 1.45) } : null;
}

/* ---------- camera ---------- */
function resize(first) {
  W = innerWidth; H = innerHeight; DPR = Math.min(devicePixelRatio || 1, 2); for (const c of [$('#gl'), ink]) { c.width = W * DPR; c.height = H * DPR; }
  const phone = W < 821, rot = phone && H > W * 1.15 ? 1 : 0; if (first || rot !== ROT) { if (!first) [cam.x, cam.y] = rot ? [-cam.y, cam.x] : [cam.y, -cam.x]; ROT = rot; place(); SPOT.ready = false; }
  const b = ROT ? [-62, -101, 62, 97] : [-101, -62, 97, 62], low = LOW(), top = low ? 62 : phone ? HT = headTop() : H < 561 ? 64 : 78, key = phone && !low && ARR === 'map' ? H - keyTop() : 0, bot = low ? 66 : phone ? (key > 0 && key < H * .6 ? key + 27 : ROT ? 250 : 172) : H < 561 ? 26 : 40, left = low ? 262 : phone ? 10 : W < 1250 ? 334 : 304, right = low ? 66 : phone ? 10 : 28; const f = Math.min((W - left - right) / (b[2] - b[0] + 3), (H - top - bot) / (b[3] - b[1] + 5)); fit = f; /* the key keeps the left side for itself */
  home.x = (b[0] + b[2]) / 2 - (left - right) / 2 / f; home.y = (b[1] + b[3]) / 2 - (top - bot) / 2 / f; home.s = f; pads(); if (settle(0) && LAY || first) Object.assign(cam, homeView()); dirty = true;
}
let HT = 0; /* phones: where the map begins, below the words of the headline */
const headTop = () => { const b = $('#lede').getBoundingClientRect(), t = ROT ? 180 : 150; return ARR !== 'map' ? t : b.height ? Math.max(t, Math.round(b.bottom) + 20) : HT || t; };
function rehome() { if (!W || W > 820 || ARR !== 'map' || headTop() === HT) return; const at = !flight && ['x', 'y', 's'].every(k => cam[k] === home[k]); resize(); if (at) Object.assign(cam, home); }
const home = { x: 0, y: 0, s: 6 }, LOW = () => W < 821 && W > H && H < 481; /* LOW: a phone on its side; the key stands beside the map */
function pads() { const p = !$('#panel').hidden, phone = W < 821, t = tour >= 0, aside = t && !p && H < 561 && W > H; /* in a low window the tour's card stands at the side */ padR = aside ? $('#tour').offsetWidth + 20 : phone ? 0 : p ? 468 : t ? 440 : 0; padL = p && W > 1200 ? 314 : 0; padB = !phone || aside ? 0 : p ? H * .62 : t ? $('#tour').offsetHeight + 14 : 0; padT = p && phone ? 58 : 0; }
function fly(to, ms) {
  if (still || ms === 0) { Object.assign(cam, to); flight = null; dirty = true; return; }
  /* smooth zoom and pan (van Wijk and Nuij) */
  const rho = 1.35, w0 = Math.max(W, H) / cam.s, w1 = Math.max(W, H) / to.s, dx = to.x - cam.x, dy = to.y - cam.y, u1 = Math.hypot(dx, dy), a = { ...cam }; let S, f;
  if (u1 < 1e-3) { S = Math.abs(Math.log(w1 / w0)) / rho; const k = w1 < w0 ? -1 : 1; f = t => ({ x: a.x, y: a.y, w: w0 * Math.exp(k * rho * t * S) }); }
  else { const r2 = rho * rho, b = i => { const w = i ? w1 : w0, b = (w1 * w1 - w0 * w0 + (i ? -1 : 1) * r2 * r2 * u1 * u1) / (2 * w * r2 * u1); return Math.log(Math.sqrt(b * b + 1) - b); }, r0 = b(0), r1 = b(1); S = (r1 - r0) / rho; f = t => { const q = t * S, u = w0 / r2 * (Math.cosh(r0) * Math.tanh(rho * q + r0) - Math.sinh(r0)); return { x: a.x + u / u1 * dx, y: a.y + u / u1 * dy, w: w0 * Math.cosh(r0) / Math.cosh(rho * q + r0) }; }; }
  flight = { f, to, t: performance.now(), ms: ms || clamp(S * 620, 350, 1900) };
}
function flyBox(b, pad = 2.5, max = 60) { const w = b[2] - b[0] + pad * 2, h = b[3] - b[1] + pad * 2; fly({ x: (b[0] + b[2]) / 2, y: (b[1] + b[3]) / 2, s: Math.min((W - padR - padL) / w, (H - padB - padT - (W < 821 ? 4 : 60)) / h, max) }); }
const maxS = () => Math.min(460, Math.min(W, H) * .8) * (LAY ? 1.6 : 1);
function zoomAt(k, px = (W - padR + padL) / 2, py = (H - padB + padT) / 2) { const s = clamp(cam.s * k, least(), maxS()), x = wx(px), y = wy(py); flight = null; cam.x = x - (x - cam.x) * cam.s / s; cam.y = y - (y - cam.y) * cam.s / s; cam.s = s; dirty = true; }
let lastMode = '';
function frame(t) {
  if (flight) { const k = clamp((t - flight.t) / flight.ms, 0, 1), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2, p = flight.f(e); cam.x = p.x; cam.y = p.y; cam.s = Math.max(W, H) / p.w; if (k === 1) { Object.assign(cam, flight.to); flight = null; } dirty = true; }
  if (moving(t)) dirty = true;
  if (reveal < 1) { reveal = clamp((t - t0 - 250) / 1900, 0, 1); dirty = true; }
  if (vel && !drag) { cam.x -= vel.x; cam.y -= vel.y; vel.x *= .92; vel.y *= .92; if (Math.hypot(vel.x, vel.y) * cam.s < .15) vel = null; dirty = true; }
  if (dirty) { dirty = false; const b = LAY ? LAY.box : ROT ? [-80, -106, 80, 102] : [-106, -80, 102, 80]; if (!flight && GO === 1) { cam.x = clamp(cam.x, b[0], b[2]); cam.y = clamp(cam.y, b[1], b[3]); } drawGL(); drawInk(); crumbs(); }
  requestAnimationFrame(frame);
}

/* ---------- pointer and keys ---------- */
const pts = new Map(); let drag = null, vel = null, pinch = null;
ink.addEventListener('pointerdown', e => { ink.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); flight = null; vel = null; if (pts.size === 1) drag = { x: e.clientX, y: e.clientY, moved: 0, t: e.timeStamp }; else { drag = null; pinch = spread(); } tip(); });
const spread = () => { const [a, b] = [...pts.values()]; return { d: Math.hypot(a[0] - b[0], a[1] - b[1]), x: (a[0] + b[0]) / 2, y: (a[1] + b[1]) / 2 }; };
ink.addEventListener('pointermove', e => {
  if (pts.has(e.pointerId)) pts.set(e.pointerId, [e.clientX, e.clientY]);
  if (pts.size === 2 && pinch) { const p = spread(); cam.x -= (p.x - pinch.x) / cam.s; cam.y -= (p.y - pinch.y) / cam.s; zoomAt(p.d / pinch.d, p.x, p.y); pinch = p; return; }
  if (drag) { const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.moved += Math.hypot(dx, dy); if (drag.moved > 4) { ink.classList.add('dragging'); cam.x -= dx / cam.s; cam.y -= dy / cam.s; vel = { x: dx / cam.s, y: dy / cam.s }; dirty = true; } drag.x = e.clientX; drag.y = e.clientY; drag.t = e.timeStamp; return; }
  if (e.pointerType === 'mouse') { const i = cellAt(e.clientX, e.clientY); if (i !== hover) { hover = i; dirty = true; } ink.classList.toggle('hot', i >= 0); tip(e.clientX, e.clientY); }
});
const up = e => { const was = drag, many = pts.size > 1; pts.delete(e.pointerId); ink.classList.remove('dragging'); if (pts.size < 2) pinch = null; if (many) { drag = null; return; } drag = null; if (!was) return; if (was.moved <= 4) { vel = null; click(e.clientX, e.clientY); } else if (e.timeStamp - was.t > 60 || still) vel = null; };
ink.addEventListener('pointerup', up); ink.addEventListener('pointercancel', e => { pts.delete(e.pointerId); drag = pinch = null; });
ink.addEventListener('pointerleave', () => { if (hover >= 0) { hover = -1; dirty = true; } tip(); });
ink.addEventListener('wheel', e => { e.preventDefault(); const u = e.deltaMode === 1 ? 18 : 1; zoomAt(Math.exp(-e.deltaY * u * (e.ctrlKey ? .011 : .0019)), e.clientX, e.clientY); tip(); }, { passive: false });
/* two fingers on the trackpad, in Safari on a Mac: it sends these instead of a wheel with ctrl. On a touch screen the pointers above do the work */
{ let was = 1; const on = (t, f) => ink.addEventListener(t, e => { e.preventDefault(); f(e); }, { passive: false }); on('gesturestart', e => { was = e.scale || 1; }); on('gesturechange', e => { if (!pts.size && e.scale) { zoomAt(e.scale / was, e.clientX, e.clientY); tip(); } was = e.scale || was; }); on('gestureend', () => {}); }
/* the browser can take the graphics away (a phone put aside, a driver that starts again) and give them back later: the land is then built anew */
$('#gl').addEventListener('webglcontextlost', e => e.preventDefault()); $('#gl').addEventListener('webglcontextrestored', () => { initGL(); dirty = true; });
ink.addEventListener('keydown', e => { const k = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (k) { cam.x += k[0] * 90 / cam.s; cam.y += k[1] * 90 / cam.s; flight = null; dirty = true; e.preventDefault(); } else if (e.key === '+' || e.key === '=') zoomAt(1.35); else if (e.key === '-') zoomAt(1 / 1.35); else if (e.key === '0') go(''); else if (e.key === 'Enter') click((W - padR) / 2, (H - padB + padT) / 2); });
addEventListener('keydown', e => { if (e.key === '/' && document.activeElement !== $('#q')) { e.preventDefault(); $('#q').focus(); } if (tour >= 0 && !e.target.closest('input')) { if (e.key === 'Escape') return endTour(true); if (e.key === 'ArrowRight' && tour < FD.tour.length - 1) return stop(tour + 1); if (e.key === 'ArrowLeft' && tour) return stop(tour - 1); } if (e.key === 'Escape' && !$('dialog[open]')) { if (!$('#hits').hidden) return closeHits(); if (selCell >= 0) go('job-' + slug(JOB[selJob])); else if (selJob >= 0) go('family-' + FAM[JOB[selJob].f].c); else go(''); } });
$('#zin').onclick = () => { fly({ ...cam, s: clamp(cam.s * 1.7, least(), maxS()) }, 260); }; $('#zout').onclick = () => { fly({ ...cam, s: clamp(cam.s / 1.7, least(), maxS()) }, 260); }; $('#zall').onclick = () => go('');
function click(px, py) { if (LAY) return clickRow(px, py); const i = cellAt(px, py), m = mode(); if (i < 0) { if (selJob >= 0 || selFam >= 0) go(''); return; } const j = JOB[M.j[i]]; if (m === 'fam' && selFam !== j.f) go('family-' + FAM[j.f].c); else if (m === 'task' || (LV[i] && selJob === j.i)) go(taskAt(i)); else go('job-' + slug(j)); }
function tip(px, py) {
  const el = $('#tip'); if (px === undefined || (hover < 0 && !(LAY && rowAt(px, py)))) { el.hidden = true; return; } const j = JOB[M.j[Math.max(0, hover)]], f = FAM[j.f], m = mode(); let h;
  if (LAY) h = tipRow(px, py);
  else if (SRC !== 'us') h = m === 'fam' ? `<b>${esc(f.s)}</b><span>${shareText(counts(f.jobs.flatMap(j => j.cells)))}</span><br><span>Here: ${esc(j.t)}</span>` : m === 'job' ? `<b>${esc(j.t)}</b><span>${shareText(counts(j.cells))}</span>` : `<b>${esc(TI[hover] || SEARCH?.tasks[M.id[hover]] || '')}</b><span>${esc(known(hover))}.</span>`;
  else if (m === 'fam') h = `<b>${esc(f.s)}</b><span>${plural(f.jobs.length, 'job')}. ${Math.round(100 * f.n[0] / f.cells)}% of their tasks are computer work.${f.g ? ` ${fmt(f.g)} ${triedBy()}: ${avgs(f.av)}.` : ''}</span><br><span>Here: ${esc(j.t)}</span>`;
  else if (m === 'job') h = `<b>${esc(j.t)}</b><span>${j.n[0]} of ${j.cells.length} tasks are computer work.${j.g ? ` ${j.g} ${triedBy()}: ${j.g > 1 ? avgs(j.av) : ONE[BY](j.av).toLowerCase()}.` : ''}</span>`;
  else h = `<b>${esc(TI[hover] || SEARCH?.tasks[M.id[hover]] || '')}</b><span>${LV[hover] ? says(hover) : [jury() ? 'Computer work, not judged by the other AIs' : why(hover) ? 'Computer work, no result' : `Computer work, not tried${yet()}`, PART[hover] ? `Partly computer work, about ${PART[hover]}% of the time. Not attempted` : 'Partly computer work, not attempted', 'Not computer work, not attempted'][M.k[hover]]}</span>`;
  el.innerHTML = h; el.hidden = false; const w = el.offsetWidth, hh = el.offsetHeight; el.style.transform = `translate(${px + 18 + w > W - padR ? px - w - 14 : px + 18}px, ${py + 18 + hh > H ? py - hh - 12 : py + 18}px)`;
}

/* ---------- key, title, trail ---------- */
function legend() {
  document.body.classList.toggle('inrows', ARR === 'shares'); document.body.classList.toggle('lent', SRC !== 'us');
  if (ARR === 'shares' || SRC !== 'us') { $('#legend').innerHTML = plate(); $('#untried').innerHTML = ''; $('#legend').onclick = keyClick; return; }
  const tot = [0, 0, 0, 0, 0, 0]; FAM.forEach(f => f.lv.forEach((n, i) => tot[i] += n)); const n = tot.reduce((a, b) => a + b, 0), k = [0, 0, 0]; FAM.forEach(f => f.n.forEach((v, i) => k[i] += v)); const pct = v => n ? (100 * v / n).toFixed(v && 100 * v / n < 1 ? 1 : 0) + '%' : '', P = RES.pro?.pair || RES.pro; show = [0, 1, 1, 1, 1, 1];
  const J = jury(), all = J ? Object.values(SECOND.r).flatMap(r => r.slice(1, 3)).map(v => [, , , , , , v[2], , v[1]]) : Object.values(RES[LEVEL] || {}), H = sum(all.map(r => r[6])), M_ = sum(all.map(r => r[8])) / 60, ten = v => fmt(v < 100 ? Math.round(v) : Math.round(v / 10) * 10);
  $('#legend').innerHTML = `${nowLine(ownLine())}${OTH ? `<div class="by1"><p class="lab">Color by</p>${pick('src', SWITCH, SRC)}</div>` : ''}${levels()}${n ? `<p class="head"><b>${hours(mean(all.map(VAL.s)))}</b> saved per task<small class="est"> ${saved(1 - M_ / H)} of a person’s time, say AI judges</small></p><p class="tell">${J ? `Two AIs from other companies judged each of ${fmt(n)} requests. By their answers, ${saved(1 - M_ / H)} of a person’s time is saved. The color is their average.` : `AI judges estimate that these ${fmt(n)} ${LEVEL === 'h' ? 'demanding' : 'ordinary'} requests would take people ${ten(H)} hours. After the AI ${ten(M_)} are left, a saving of ${saved(1 - M_ / H)}. Reading its work would take another ${ten(sum(all.map(r => r[10])) / 60)}.`}</p>` : ''}${pick('by', WAYS, BY)}<h2>${WAY[BY].h}</h2><div class="key">${BANDS.map(l => `<button type="button" data-l="${l}" aria-pressed="true" style="--c:var(--${hue(l)})"><i class="hex"></i><span>${innerWidth < 560 && BY === 't' ? BAND(l).replace(/minutes/g, 'min').replace('2 hours', '2 h') : BAND(l)}</span><span class="n">${J ? part100(SECOND.sum.lvl.bands[l]) : pct(tot[l])}</span></button>`).join('')}</div>${BY === 's' ? `<div class="ref sec avs"><p>A person’s hours for the average task</p>${hourBars(['e', 'h'].map(l => averages(Object.keys(RES[l] || {}), l)))}</div>` : ''}${secondLine()}${P && !J && BY !== 's' ? `<p class="ref">Professionals’ own work on ${P.n} other requests: ${{ t: `${minutes(P.left)} left`, m: `${dec(P.m)} mistakes each`, b: `about ${Math.round(P.b)} of 100 would do better` }[BY]}, say the same judges. <button type="button" data-go="findings">Compare</button></p>` : ''}`;
  $('#untried').innerHTML = `<div class="key">${k[0] > n ? `<div style="--c:var(--todo)"><i class="hex"></i><span>${J ? 'Computer work, not judged' : `Computer work, ${noneYet()}`}${n ? '<small>Tinted by its job’s result so far</small>' : ''}</span><span class="n">${fmt(k[0] - n)}</span></div>` : ''}<div style="--c:var(--land-part)"><i class="hex ring"></i><span>Partly computer work, not tried</span><span class="n">${fmt(k[1])}</span></div><div style="--c:var(--land)"><i class="hex ring"></i><span>Not computer work, not tried</span><span class="n">${fmt(k[2])}</span></div></div>`;
  $('#legend').onclick = keyClick;
}
function keyClick(e) {
  if (e.target.closest('.opts')) return fold(!$('#legend').classList.contains('open')); const b = e.target.closest('button[data-l]'); if (!b) return; const l = +b.dataset.l, on = show.slice(1).filter(Boolean).length; if (on === 5) { show = [0, 0, 0, 0, 0, 0]; show[l] = 1; } else { show[l] = show[l] ? 0 : 1; if (!show.slice(1).some(Boolean)) show = [0, 1, 1, 1, 1, 1]; } $('#legend').querySelectorAll('button[data-l]').forEach(x => x.setAttribute('aria-pressed', !!show[+x.dataset.l])); dirty = true;
}
function lede() {
  const all = Object.values(RES[LEVEL] || {}), n = all.length, total = FAM.reduce((a, f) => a + f.n[0], 0);
  const rest = Object.values(RES[LEVEL === 'h' ? 'e' : 'h'] || {}), [pct, other] = [all, rest].map(l => Math.round(100 * l.filter(r => !r[8]).length / l.length)), [own_, far] = [all, rest].map(l => mean(l.map(VAL.s)) || 0), x = far / own_;  // the same share, and the hours saved, for the other kind of assignment
  const only = `the ${fmt(total)} that need only a computer`, hard = LEVEL === 'h' ? 'demanding ' : '';
  $('#lede').innerHTML = ARR === 'shares' || SRC !== 'us' ? `<span class="say">${sharesLede()}</span>` : !n ? `Each hexagon is one of the ${fmt(N)} tasks that make up American jobs.` : `<span class="more">Each hexagon is one of the ${fmt(N)} tasks that make up American jobs. An AI ${NEAR || !going() ? `has done invented ${hard}assignments for ${n < total ? `${fmt(n)} of ` : ''}${only}` : `is doing invented ${hard}assignments for ${only}, ${fmt(n)} so far`}. ${LEVEL === 'h' ? `As judged by copies of itself, it saves a person about <b>${hours(own_)}</b> a task, and <b>${pct}%</b> of its work needs no human effort.${SECOND?.sum.hard ? ` AIs from other companies are stricter and say <b>${part100(SECOND.sum.hard.none)}</b>.` : ''}<span class="harder"> On ordinary requests, its copies say <b>${hours(far)}</b> and <b>${other}%</b>.</span>` : !SECOND ? `As judged by copies of itself, <b>${pct}%</b> of its work needs no human effort.` : jury() ? `As judged by AIs from other companies, <b>${part100(SECOND.sum.lvl.none)}</b> of its work needs no human effort. Copies of the AI itself say ${pct}%.` : `As judged by copies of itself, it saves a person about <b>${hours(own_)}</b> a task, and <b>${pct}%</b> of its work needs no human effort. AIs from other companies are stricter and say <b>${part100(SECOND.sum.lvl.none)}</b>.${rest.length > 900 && other < pct ? `<span class="harder"> On much harder versions of the tasks${(RES.going || '').includes('h') ? `, ${fmt(rest.length)} so far` : ''}, the ${pct}% falls to <b>${other}%</b>${x > 1.2 ? `, but the time saved ${x > 1.8 && x < 2.25 ? 'doubles' : 'rises'} to <b>${hours(far)}</b> a task` : ''}.</span>` : ''}`}</span><span class="brief">Each hexagon is a task from an American job. <span class="lean">An AI has tried ${NEAR || !going() ? `${n < total ? `${fmt(n)} of ` : ''}the ${fmt(total)} that need only a computer` : `${fmt(n)} of ${fmt(total)} so far`}, in invented ${hard}assignments that other AIs judged.</span><span class="nums">An AI ${NEAR || !going() ? 'did' : 'is doing'} invented ${hard}assignments for those that need only a computer${NEAR || !going() ? '' : `, ${fmt(n)} so far`}. ${jury() && LEVEL === 'e' ? `AIs from other companies say <b>${part100(SECOND.sum.lvl.none)}</b> of its work needs no human effort, copies of itself ${pct}%` : `Copies of itself say <b>${pct}%</b> of its work needs no human effort${SECOND && (LEVEL === 'e' || SECOND.sum.hard) ? `, stricter AIs from other companies <b>${part100(LEVEL === 'h' ? SECOND.sum.hard.none : SECOND.sum.lvl.none)}</b>` : ''}`}.</span></span>`;
  if (n) $('#start').innerHTML = RES.tour ? '<button type="button" class="cta" data-go="tour">Take the tour</button> <span>or <button type="button" data-go="film">watch the film</button><i class="rnd">, or open <button type="button" data-go="random">a random task</button></i></span>' : 'Open <button type="button" data-go="random">a random task</button>';
  squeeze(); rehome();
}
const lucky = () => { const l = []; for (let i = 0; i < N; i++) if (LV[i] && i !== selCell) l.push(i); return taskAt(l[Math.floor(Math.random() * l.length)]); };
let crumbKey = '';
function crumbs() {
  const deep = cam.s > base() * 1.5 || selFam >= 0 || selJob >= 0; document.body.classList.toggle('deep', deep); let f = selFam, j = selJob;
  if (deep && j < 0 && !LAY) { const i = cellAt((W - padR + padL) / 2, (H - padB + padT) / 2); if (i >= 0) { const g = JOB[M.j[i]]; if (f < 0 || f === g.f) { f = g.f; if (cam.s > 34) j = g.i; } } }
  const key = deep ? f + '/' + j : ''; if (key === crumbKey) return; crumbKey = key;
  $('#crumbs').innerHTML = deep && (f >= 0 || tour < 0) ? `<button type="button" data-go="">All work</button>${f >= 0 ? `<button type="button" data-go="family-${FAM[f].c}">${esc(FAM[f].s)}</button>` : ''}${j >= 0 ? `<button type="button" data-go="job-${slug(JOB[j])}">${esc(JOB[j].t)}</button>` : ''}` : '';
}
document.addEventListener('click', e => { const b = e.target.closest('[data-go]'); if (b?.dataset.go === 'tour') return startTour(); if (b?.dataset.go === 'film') return film(); if (b) go({ random: lucky, revised: luckyCrew }[b.dataset.go]?.() ?? b.dataset.go); });

/* ---------- the tour: a few stops, each a place on the map and a short text ---------- */
let tour = -1; const SPAN = () => ROT ? [-62, -101, 62, 97] : [-101, -62, 97, 62];
async function startTour() { FD ||= await getJSON('data/findings.json').catch(() => ({})); if (!FD.tour?.length) return; if (SECOND?.sum.tour && !FD.tour.some(t => t.jury)) FD.tour.splice(Math.max(1, FD.tour.findIndex(t => t.by)), 0, SECOND.sum.tour); if (location.hash.length > 1) history.replaceState(null, '', '#'); if (SRC !== 'us') { SRC = 'us'; recolor(); } if (ARR !== 'map') { ARR = 'map'; legend(); lede(); settle(0); } sheet(null); $('#panel').hidden = true; document.body.classList.remove('paneled'); document.body.classList.add('touring'); stop(0); }
function stop(k) {
  tour = k; const t = FD.tour[k], m = /^(family|job|task)-([\d-]+\d|[a-z0-9-]+?)(-demanding)?$/.exec(t.at || ''), last = k === FD.tour.length - 1; selFam = selJob = selCell = -1; if ((t.level || 'e') !== LEVEL || (t.by || 't') !== BY || (t.jury || 'us') !== JB) { LEVEL = t.level || 'e'; BY = t.by || 't'; JB = SECOND && t.jury || 'us'; faces.clear(); recolor(); }
  $('#tour').innerHTML = `<p class="where">${k + 1} of ${FD.tour.length}</p><h2>${esc(t.h)}</h2><p>${t.p}</p><div class="go">${k ? '<button type="button" data-t="-1">Back</button>' : ''}<button type="button" class="next" data-t="1">${last ? 'Explore the map' : 'Next'}</button>${m ? `<button type="button" class="see" data-go="${t.at}">${{ task: 'Open this task', job: 'Open this job', family: 'Open this family' }[m[1]]}</button>` : ''}</div><button type="button" class="x" data-t="0" aria-label="End the tour">&times;</button>`;
  $('#tour').hidden = false; pads(); $('#tour .next').focus({ preventScroll: true });
  if (m?.[1] === 'family') { selFam = FAM.find(f => f.c === m[2]).i; flyBox(FAM[selFam].box, 3); }
  else if (m?.[1] === 'job') { const j = JOB.find(j => slug(j) === m[2]); selJob = j.i; selFam = j.f; flyBox(j.box, 2.4, t.s || 74); }
  else if (m?.[1] === 'task') { const i = cellOf.get(+m[2]); selCell = i; selJob = M.j[i]; selFam = JOB[selJob].f; fly({ x: X[i], y: Y[i], s: clamp(Math.min(W - padR - padL, H - padB - padT) * .58, 150, 440) }); loadTask(+m[2]).then(t => { const pg = t?.files.find(x => x.pages)?.pages[0]; if (pg) { faces.set(+m[2], pg); dirty = true; } }); }
  else if (t.box) flyBox(ROT ? [-t.box[3], t.box[0], -t.box[1], t.box[2]] : t.box, 4); else flyBox(SPAN(), W < 821 ? 9 : 4, W < 821 ? 60 : fit); /* no key on a phone during the tour: the whole map may be larger than at home */
  crumbKey = '?'; dirty = true;
}
function endTour(home_) { if (tour < 0) return; tour = -1; if (JB !== 'us') { JB = 'us'; recolor(); } $('#tour').hidden = true; document.body.classList.remove('touring'); selFam = selJob = selCell = -1; pads(); crumbKey = '?'; dirty = true; if (home_) { fly(homeView()); ink.focus({ preventScroll: true }); } }
$('#tour').onclick = e => { const b = e.target.closest('[data-t]'); if (!b) return; const k = tour + +b.dataset.t; +b.dataset.t && k < FD.tour.length ? stop(k) : endTour(true); };

/* ---------- search ---------- */
const q = $('#q'), hits = $('#hits'); let hitIdx = -1;
const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f'’]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); /* café is found as cafe, men's as mens */
/* the words of every task, in its title and in O*NET's statement, put in order once */
const HAY = [], hay = i => { const t = TI[i] || '', h = HAY[i]; return h?.[0] === t ? h : (HAY[i] = [t, ' ' + norm(t), h ? h[2] : ' ' + norm(SEARCH.tasks[M.id[i]])]); };
const dot = (lv, can) => `<i class="hex${lv || can ? '' : ' ring'}" style="--c:var(--${lv ? hue(lv) : can ? 'todo' : 'land'})"></i>`;
async function find() {
  const v = norm(q.value); if (v.length < 2) return closeHits(); await loadSearch(); if (norm(q.value) !== v) return; const words = v.split(' '), jobs = [], tasks = [];
  JOB.forEach((j, k) => { const t = norm(j.t); let s = t === v ? 100 : t.startsWith(v) ? 80 : words.every(w => (' ' + t).includes(' ' + w)) ? 60 : 0, via = ''; if (s < 60) { for (const a of SEARCH.titles[k]) { const n = norm(a); const z = n === v ? 70 : n.startsWith(v) ? 50 : words.every(w => (' ' + n).includes(' ' + w)) ? 40 : 0; if (z > s) { s = z; via = a; } } } if (s) jobs.push([s + Math.log10(j.e || 1) + (j.g ? 6 : 0), j, via]); });
  jobs.sort((a, b) => b[0] - a[0]); const p = ' ' + v, all = t => words.every(w => t.includes(' ' + w));
  if (v.length > 2) for (let i = 0; i < N; i++) { const [, a, b] = hay(i); if (words.every(w => a.includes(' ' + w) || b.includes(' ' + w))) tasks.push([(a.startsWith(p) ? 5 : a.includes(p) ? 4 : all(a) ? 3 : b.startsWith(p) ? 2.5 : b.includes(p) ? 1.5 : 1) + (LV[i] ? 1.2 : M.k[i] ? 0 : .5), i]); } /* best are words in the title, then tasks that were tried */
  tasks.sort((a, b) => b[0] - a[0]);
  hits.innerHTML = jobs.slice(0, 7).map(([, j, via]) => `<button type="button" role="option" data-go="job-${slug(j)}">${dot(j.g ? bandOf(j.av) : 0, j.n[0])}<span>${esc(j.t)}<small>${via ? 'Also called ' + esc(via) + '. ' : ''}${esc(FAM[j.f].s)}. ${j.g ? (j.g > 1 ? sentence(avgs(j.av)) : says(j.cells.find(i => LV[i]))) : j.n[0] ? 'Not tried' + yet() : 'No task for a computer alone'}</small></span></button>`).join('') + tasks.slice(0, 7).map(([, i]) => `<button type="button" role="option" data-go="${taskAt(i)}">${dot(LV[i], M.k[i] === 0)}<span>${esc(TI[i] || SEARCH.tasks[M.id[i]])}<small>${LV[i] ? says(i) + '. ' : ''}${esc(JOB[M.j[i]].t)}</small></span></button>`).join('') + unseen(jobs.length - 7, tasks.length - 7) || '<p>No job or task matches. Try a plainer word.</p>';
  hits.scrollTop = 0; hits.hidden = false; hitIdx = -1; q.setAttribute('aria-expanded', 'true');
}
const unseen = (j, t) => { j = Math.max(0, j); t = Math.max(0, t); return j + t ? `<p>${[j && plural(j, 'more job'), t && plural(t, 'more task')].filter(Boolean).join(' and ')} ${j + t === 1 ? 'matches' : 'match'}. Add a word to narrow it down.</p>` : ''; };
function closeHits() { hits.hidden = true; q.setAttribute('aria-expanded', 'false'); }
q.addEventListener('input', find); q.addEventListener('focus', () => q.value && find());
q.addEventListener('keydown', e => { const b = [...hits.querySelectorAll('button')]; if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { if (!b.length) return; e.preventDefault(); hitIdx = (hitIdx + (e.key === 'ArrowDown' ? 1 : -1) + b.length) % b.length; b.forEach((x, i) => x.setAttribute('aria-selected', i === hitIdx)); b[hitIdx].scrollIntoView({ block: 'nearest' }); } else if (e.key === 'Enter' && b.length) { e.preventDefault(); b[Math.max(0, hitIdx)].click(); } });
hits.addEventListener('click', e => { if (e.target.closest('button')) { closeHits(); q.blur(); } });
document.addEventListener('pointerdown', e => { if (!e.target.closest('#find')) closeHits(); });

/* ---------- places: everything on the page follows the address ---------- */
const slug = j => j.c.replace('.', '-');
/* PLACE: how far each sheet was scrolled when the reader left it. The browser's way back leads there again, a link to the top. WENT: a link was followed */
const PLACE = {}; let WENT = false;
/* a link from a table or the findings opens on the map, in our own colors */
function go(h) {
  endTour(); const inSheet = document.body.classList.contains('sheeted'), top = h === 'map' || h === 'shares', a = h === 'jobs' ? tableAt() : /^(findings|about)$/.test(h) ? h : address(top ? '' : h, top ? h : inSheet ? 'map' : ARR, inSheet && !top ? 'us' : SRC); if (location.hash.slice(1) === a) { if (inSheet) $('#sheet').scrollTop = 0; route(); } else { WENT = true; location.hash = a; }
}
function route(first) {
  const back = !WENT; WENT = false; const [full, view] = parts(), h = full.replace(/^(shares-?|map$)/, ''), m = /^(family|job|task)-(.+)$/.exec(h), page = { jobs: 'table', findings: 'findings', about: 'about' }[h];
  if (!page) { const v = setView(full, view); if (v === 2) recolor(); else if (v) { legend(); lede(); } if (view.includes('others') && JB === 'us') readdress(); } else if (page === 'table' && setTable(view)) recolor(); sheet(page || null, back); if (page) return;
  selFam = selJob = selCell = -1; if (ARR === 'shares') return routeRows(m, h, first); if (settle(first === true ? 0 : 1500) && first !== null && !m) first = undefined;
  if (m?.[1] === 'family') { const f = FAM.find(f => f.c === m[2]); if (f) { selFam = f.i; openPanel(familyPanel(f)); first === null || flyBox(f.box, 3); } }
  else if (m?.[1] === 'job') { const j = JOB.find(j => slug(j) === m[2]); if (j) { selFam = j.f; selJob = j.i; jobPanel(j); first === null || flyBox(j.box, 2.2, 74); } }
  else if (m?.[1] === 'task') { const i = cellOf.get(parseInt(m[2])); if (i !== undefined) { const j = JOB[M.j[i]]; selCell = i; selJob = j.i; selFam = j.f; taskPanel(i); const s = clamp(Math.min(W - padR - padL, H - padB - padT) * (padT ? .5 : .42), 120, 300); first === null || fly({ x: X[i], y: Y[i], s }); } }
  else { $('#panel').hidden = true; document.body.classList.remove('paneled'); pads(); if (first !== true && first !== null) fly(home); }
  crumbKey = '?'; dirty = true;
}
/* the same addresses in the rows. A family opens as one row for each of its jobs; a job or a task also opens its page */
function routeRows(m, h, first) {
  let i; if (m?.[1] === 'family') selFam = FAM.find(f => f.c === m[2])?.i ?? -1; else if (m?.[1] === 'job') { const j = JOB.find(j => slug(j) === m[2]); if (j) { selJob = j.i; selFam = j.f; } } else if (m?.[1] === 'task') { i = cellOf.get(parseInt(m[2])); if (i !== undefined) { selCell = i; selJob = M.j[i]; selFam = JOB[selJob].f; } }
  if (selCell >= 0) taskPanel(selCell); else if (selJob >= 0) jobPanel(JOB[selJob]); else { $('#panel').hidden = true; document.body.classList.remove('paneled'); } pads(); document.body.classList.toggle('deep', selFam >= 0); legend(); lede();
  const moved = settle(first === true ? 0 : 1400); if (first === null) { if (moved) fly(LAY.home, 900); return; } const r = selJob >= 0 && LAY.rows.find(r => r.is === 'job' && r.i === selJob);
  if (selCell >= 0 && ZX[selCell]) { const z = Math.min(ZX[selCell], ZY[selCell]), s = clamp(Math.min(W - padR - padL, H - padB - padT) * (padT ? .5 : .42), 120, 300) / z; fly({ x: X[selCell], y: Y[selCell], s: Math.min(s, maxS()) }, first === true ? 0 : 1500); }
  else if (r && LAY.kind === 'all') fly({ x: (r.x0 + r.x1) / 2, y: (r.y0 + r.y1) / 2, s: Math.min((W - padR - padL - 40) / (r.x1 - r.x0) * .8, 34) }, first === true ? 0 : 1300);
  else { const v = { ...LAY.home }; if (r && LAY.h > LAY.R.h) v.y = clamp((r.y0 + r.y1) / 2, v.y, Math.max(v.y, LAY.box[3] - LAY.R.h / 2 / LAY.s)); fly(v, first === true ? 0 : 1300); }
  crumbKey = '?'; dirty = true;
}
function openPanel(html) { $('#panel-body').innerHTML = html; $('#panel').hidden = false; $('#panel-body').scrollTop = 0; /* after it shows: a hidden box keeps its old place */ document.body.classList.add('paneled'); pads(); }
$('#panel-close').onclick = () => { const i = selCell >= 0 ? selCell : -1; $('#panel').hidden = true; document.body.classList.remove('paneled'); if (ARR === 'shares') return go(ROWS === 'fam' && selFam >= 0 ? 'family-' + FAM[selFam].c : ''); selCell = -1; pads(); history.replaceState(null, '', '#' + address('')); selJob = selFam = -1; crumbKey = '?'; dirty = true; };
$('#views').onclick = e => { const v = e.target.closest('button')?.dataset.view; if (v) go(v === 'table' ? 'jobs' : v); };

const bar = (lv, todo = 0) => `<div class="bar" aria-hidden="true">${BANDS.map(l => lv[l] ? `<i style="--c:var(--${hue(l)});flex:${lv[l]}"></i>` : '').join('')}${todo ? `<i style="--c:var(--todo);flex:${todo}"></i>` : ''}</div>`;
const barkey = lv => `<div class="barkey">${BANDS.filter(l => lv[l]).map(l => `<span style="--c:var(--${hue(l)})"><i class="hex"></i>${BAND(l)}: ${jury() ? plural(Math.round(2 * lv[l]), 'answer') : fmt(lv[l])}</span>`).join('')}</div>`;
const money = w => w ? '$' + fmt(w) : 'Not published';
const marks = o => jury() ? `<div><dt>Time saved, they say</dt><dd>${saved(o.saved)}</dd></div><div><dt>No human effort needed, they say</dt><dd>${fmt(o.free)} of ${fmt(o.ls.length)} answers</dd></div>` : `<div><dt>Time saved${o.g > 1 ? ', per task' : ''}</dt><dd>${sentence(hours(o.gain))}<small>${saved(o.saved)}</small></dd></div><div><dt>No human effort needed</dt><dd>${o.g > 1 ? `${fmt(o.free)} of ${fmt(o.g)} tasks` : o.free ? 'Yes' : `${sentence(minutes(o.left))} left`}</dd></div><div><dt>Mistakes that matter${o.g > 1 ? ', per task' : ''}</dt><dd>${dec(o.m)}</dd></div>${PROS ? `<div><dt>Of 100 professionals, would do better</dt><dd>${Math.round(o.b)}</dd></div>` : ''}`;
const even = (a, b) => PROS ? a.b - b.b : (b.gain || 0) - (a.gain || 0); /* jobs that are level: which comes first */
const ORDER = { t: ', least work left first', s: ', most time saved first', m: ', fewest mistakes first', b: ', strongest first' };
function familyPanel(f) {
  const js = [...f.jobs].sort((a, b) => (a.av == null) - (b.av == null) || (a.av - b.av) * sign() || even(a, b) || b.n[0] - a.n[0]), none = jury() ? 0 : f.jobs.flatMap(j => j.cells).filter(why).length, todo = jury() ? 0 : f.n[0] - f.g - none;
  return `<p class="where">Job family</p><h2>${esc(f.s)}</h2><p class="desc">O*NET calls this group ${esc(f.l)} Occupations.</p>
  <dl class="facts"><div><dt>Jobs</dt><dd>${f.jobs.length}</dd></div><div><dt>Tasks</dt><dd>${fmt(f.cells)}</dd></div><div><dt>Computer work</dt><dd>${Math.round(100 * f.n[0] / f.cells)}%</dd></div>${f.g ? marks(f) : ''}</dl>
  ${levels(' tasks')}${backLine()}${f.g ? `<h3>${todo && !going() ? `${fmt(f.g)} of ${plural(f.n[0], 'task')} tried` : `${plural(f.g, 'task')} ${triedBy()}${todo ? `, ${fmt(todo)} to go` : ''}${none ? `, ${none} without a result` : ''}`}</h3>${bar(f.lv, 0)}${barkey(f.lv)}` : `<h3>Not tried${yet()}</h3><p class="quiet">${plural(f.n[0], 'task')} in this family can be done at a computer.</p>`}${f.g ? hoursBox(f.jobs.flatMap(j => j.cells)) : ''}
  <h3>Jobs${f.g ? ORDER[BY] : ''}</h3><ul class="rows">${js.map(j => `<li><button type="button" data-go="job-${slug(j)}"><i class="hex" style="--c:${j.g ? `var(--${hue(bandOf(j.av))})` : j.n[0] ? 'var(--todo)' : 'var(--rule)'}"></i><span>${esc(j.t)}<small>${j.n[0]} of ${j.cells.length} tasks are computer work</small></span><span class="s">${j.g ? tag(j.av) : ''}</span></button></li>`).join('')}</ul>${otherJobs(f.jobs.flatMap(j => j.cells), f.i)}`;
}
async function jobPanel(j) {
  const f = FAM[j.f], draw = d => {
    const order = [...j.cells].sort((a, b) => M.k[a] - M.k[b] || (LV[b] > 0) - (LV[a] > 0) || (SC[a] - SC[b]) * sign()), row_ = i => { const t = SEARCH?.tasks[M.id[i]] || ''; return row(M.id[i]) ? `<li><button type="button" data-go="${taskAt(i)}"><i class="hex" style="--c:var(--${LV[i] ? hue(LV[i]) : 'todo'})"></i><span>${esc(TI[i])}<small>${esc(t)}</small></span><span class="s">${LV[i] ? tag(SC[i]) : ''}</span></button></li>` : `<li><div><i class="hex" style="--c:var(${['--todo', '--land-part', '--rule'][M.k[i]]})"></i><span class="quiet">${esc(t)}${M.k[i] ? `<small>${partRow(i) || `Needs ${MISSING[SEARCH?.miss[i] || 0] || 'more than a computer'}`}</small>` : why(i) ? `<small>${esc(why(i))}</small>` : ''}</span></div></li>`; };
    const g = k => order.filter(i => M.k[i] === k), tried = g(0).filter(i => LV[i]), rest = g(0).filter(i => !LV[i]), todo = rest.filter(i => jury() || !why(i)), none = jury() ? [] : rest.filter(why);
    return `<p class="where"><button type="button" data-go="family-${f.c}">${esc(f.s)}</button></p><h2>${esc(j.t)}</h2><p class="desc">${esc(d?.[0] || '')}</p>
    <dl class="facts"><div><dt>Computer work</dt><dd>${j.n[0]} of ${j.cells.length} tasks</dd></div>${j.g ? marks(j) : ''}<div><dt>Median pay</dt><dd>${money(j.w)}</dd></div><div><dt>People employed</dt><dd>${j.e ? fmt(j.e) : 'Not published'}</dd></div><div><dt>Usual preparation</dt><dd style="font-size:16px;line-height:1.2">${ZONE[j.z] || 'Not rated'}</dd></div></dl>${d?.[1] ? `<p class="quiet" style="margin-top:8px;font-size:15px">Pay and employment are published for ${esc(d[1])}, which includes this job.</p>` : ''}
    ${j.n[0] ? levels(' tasks') : ''}${backLine()}${j.g ? `<h3>${jury() ? `What AIs from other companies say about ${plural(j.g, 'task')}` : `What the AI did with ${plural(j.g, 'task')}`}</h3>${bar(j.lv)}${barkey(j.lv)}${hoursBox(j.cells)}<h3>${tried.length > 1 ? `Its tasks${ORDER[BY]}` : 'The task'}</h3><ul class="rows">${tried.map(row_).join('')}</ul>` : ''}
    ${todo.length ? `<h3>${jury() ? 'Computer work they did not judge' : `Computer work, not tried${yet()}`}</h3><ul class="rows">${todo.map(row_).join('')}</ul>` : ''}${none.length ? `<h3>Computer work without a result</h3><ul class="rows">${none.map(row_).join('')}</ul>` : ''}${!g(0).length ? '<h3>Nothing to try</h3><p class="quiet">None of this job’s listed tasks can be done start to finish at a computer.</p>' : ''}
    ${g(1).length ? `<details><summary>${plural(g(1).length, 'task')} partly done at a computer${partOf(g(1)) ? `, about ${partOf(g(1))}% of the time` : ''}</summary><div><ul class="rows">${g(1).map(row_).join('')}</ul></div></details>` : ''}${g(2).length ? `<details><summary>${plural(g(2).length, 'task')} not done at a computer</summary><div><ul class="rows">${g(2).map(row_).join('')}</ul></div></details>` : ''}${otherJobs(j.cells, j.f)}`; };
  openPanel(draw(null)); const [d] = await Promise.all([loadJobs(), loadSearch(), j.n[1] && OTH?.s ? loadParts() : 0]); if (selJob === j.i && selCell < 0) openPanel(draw(d?.[j.c]));
}

/* ---------- one task: the request, the work, the grades ---------- */
const ASPECT = ['accuracy', 'coverage', 'judgment', 'clarity', 'finish'], GRADE = ['', 'Wrong or unsafe', 'Not good enough', 'Good enough', 'Professional', 'Better than most'];
const listed = a => a.length > 1 ? a.slice(0, -1).join(', ') + ' and ' + a.at(-1) : a[0] || '';
async function taskPanel(i) {
  const j = JOB[M.j[i]], f = FAM[j.f], id = M.id[i], lev = LEVEL, both = row(id, 'e') && row(id, 'h'), head = `<p class="where"><button type="button" data-go="family-${f.c}">${esc(f.s)}</button> / <button type="button" data-go="job-${slug(j)}">${esc(j.t)}</button></p>${both ? pick('level', [['e', 'Everyday assignment'], ['h', 'Demanding assignment']], LEVEL) : ''}`; openPanel(head + `<h2>${esc(TI[i] || '')}</h2>`);
  const [t, said, crew] = await Promise.all([loadTask(id), loadSaid(id, lev), loadCrew(id, lev), loadSearch(), PART[i] ? loadParts() : 0]); if (selCell !== i || lev !== LEVEL) return; const text = SEARCH.tasks[id];
  if (!t) { const o = lev === 'e' ? 'h' : 'e'; openPanel(`${head}<h2>${esc(text)}</h2><p class="desc">${row(id, lev) ? 'This task did not load. The map may have been updated since you opened it, so please reload the page.' : [why(i) || (lev === 'h' && row(id, 'e') ? going() ? 'The demanding assignment for this task is not done yet.' : 'This can be done at a computer, but the AI got no demanding assignment for it.' : 'This can be done at a computer, but it has not been tried yet.'), `Part of this is computer work, but it also needs ${MISSING[SEARCH.miss[i]] || 'something else'}, so it was not attempted. That is different from failing it.`, `This needs ${MISSING[SEARCH.miss[i]] || 'more than a computer'}, so it was not attempted. That is different from failing it.`][M.k[i]]}</p>${M.k[i] === 1 ? partBox(i) : ''}${row(id, o) ? `<p style="margin-top:14px"><button type="button" class="plain" style="margin:0" data-level="${o}">See the ${KIND[o].toLowerCase()} assignment for this task</button></p>` : ''}${otherTask(i)}`); return; }
  const pg = t.files.find(x => x.pages)?.pages[0]; if (pg) { faces.set(id, pg); dirty = true; }
  const stray = /\bopened an unrelated /.test(t.note) ? '<p class="quiet">The other document mentioned here was one of this experiment’s own invented files. That computer holds no other documents, and each agent now works in a folder that the others cannot see.</p>' : '';
  const got = t.msg && t.note ? [...t.files, { n: 'The AI’s reply', md: 1, text: t.note, after: stray }] : t.files;  // the graders had it beside the files
  const r = row(id), b = r[1], rest = r[8], big = t.mistakes.filter(x => x[1]), small = t.mistakes.filter(x => !x[1]), V = [...t.votes].sort((x, y) => x.better - y.better), mid = V[1], asp = ASPECT.map((a, k) => [a, t.votes.map(v => v.asp[k]).sort((x, y) => x - y)[1]]), of = s => listed(asp.filter(a => a[1] === s).map(a => a[0]));
  const agree = (t.right || []).filter(x => x[0] === 'agrees').length, wrong = (t.right || []).filter(x => x[0].endsWith('work is wrong')).length, told = x => t.said?.includes(x) ? '<small>The AI’s covering note says this. The graders did not see the note.</small>' : '', li = x => `<li><b>${sentence(esc(x[2]))}</b><span>${esc(x[0])}${told(x[0])}</span></li>`, L = t.left, M_ = L[1], X = t.fix?.[1], again = M_[0] >= r[6] * 60 - .5, job_ = x => `<li><b>${minutes(x[1])}</b><span>${esc(x[0])}${told(x[0])}</span></li>`;
  openPanel(`${head}<h2>${esc(TI[i])}</h2><p class="desc">${esc(t.sum)}</p><p class="stmt">O*NET task: ${esc(text)}</p><p class="made">The workplace, the people and their records are invented. Any resemblance to real ones is a coincidence.</p>
  ${jury() ? `${opinion(id, said, t.msg)}<h3>What our own judges say</h3>` : ''}<div class="verdict" style="--c:var(--g${WAY.t.of(rest)}t)"><p class="big">${rest ? again ? '<b>Quicker to start again</b>' : `<b>${sentence(minutes(rest))}</b> of a person’s time still needed` : '<b>No human effort needed</b>'}</p><p>${X ? `Our judges would use the work as it is. But the testers confirmed ${big.length > 1 ? `${COUNT[big.length] || big.length} mistakes that matter, and those have` : 'a mistake that matters, and that has'} to be put right first.` : esc(M_[1])}</p></div>
  ${clock(r[6], t.secs, rest, r[10])}${both ? `<div class="avs"><p class="quiet">A person’s hours for this task, both ways</p>${hourBars(['e', 'h'].map(l => averages([id], l)))}</div>` : ''}<p class="made luck">This is one try, and luck plays a part${lev === 'e' && RES.twice ? `: when ${RES.twice.n} such tasks were done again, the answer to whether anything was left was the same for ${RES.twice.again}%` : ''}.</p>${crewLine(crew)}
  ${(X || M_[2]).length ? `<h3>What a person still has to do</h3><ul class="faults todo">${(X ? X[1].filter(x => x[1]) : M_[2]).map(job_).join('')}</ul>` : ''}${jury() ? '' : opinion(id, said, t.msg)}
  <h3>What the AI handed in</h3>${t.audio ? `<figure class="snd"><audio controls preload="none" src="audio/${lev}${id}.mp3"></audio><figcaption>${t.audio[0] === 'score' ? 'The AI’s score, played by a software synthesizer' : `From ${raw(t.audio[1])}`}</figcaption></figure>` : ''}<div class="tabs" id="ft">${got.map((x, k) => `<button type="button" data-f="${k}" aria-pressed="${k === 0}">${raw(x.n)}</button>`).join('')}</div><div id="fv"></div>
  ${PROS ? `<h3>Against professionals</h3><div class="stand"><p><b>${b ? `About ${b} of 100` : 'None of 100'}</b> experienced professionals would hand in something better.</p>${hundred(b)}<dl>${[[1, 'Better than they usually do'], [0, 'About the same'], [-1, 'Worse']].filter(([s]) => of(s)).map(([s, w]) => `<div><dt>${w}</dt><dd>${of(s)}</dd></div>`).join('')}</dl></div>` : ''}
  <h3>What the testers found wrong</h3>${t.mistakes.length ? `<p>${big.length ? `${sentence(mist(big.length))}${small.length ? `, and ${plural(small.length, 'slip')} that would do no harm` : ''}.` : `Only ${small.length === 1 ? 'a slip' : 'slips'} that would do no harm.`}</p>${big.length ? `<ul class="faults">${big.map(li).join('')}</ul>` : ''}${small.length ? `<details><summary>${plural(small.length, 'slip')} that would do no harm</summary><ul class="faults">${small.map(li).join('')}</ul></details>` : ''}` : '<p>Nothing.</p>'}
  ${crewBox(r, crew)}
  <h3>What was best about it</h3><p>${esc(mid.strength)}</p>
  <h3>The request</h3><div class="prose request">${md(t.brief)}</div>
  ${t.inputs.length ? `<details><summary>The files that came with it</summary><div><div class="tabs" id="it">${t.inputs.map((x, k) => `<button type="button" data-f="${k}" aria-pressed="${k === 0}">${raw(x.n)}</button>`).join('')}</div><div id="iv"></div></div></details>` : ''}
  ${t.comp?.length ? `<details><summary>What made it hard</summary><div class="prose"><ul>${t.comp.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div></details>` : ''}
  ${t.note && !t.msg ? `<details><summary>The AI’s covering note</summary><div class="prose"><p class="quiet">The graders did not see this note.</p>${md(t.note)}${stray}</div></details>` : ''}
  <details><summary>How it was graded</summary><div><p>Two inspectors tested the work, each alone, and ${t.reports ? `reported ${plural(t.reports, 'problem')} between them. A checker went back to the files${t.upheld === t.reports ? ' and confirmed them all' : `, confirmed ${t.upheld} and dropped ${t.reports - t.upheld}`}.` : 'found nothing to report.'}${t.right?.length ? ` ${t.reports ? 'It also' : 'A checker'} compared the work with ${plural(t.right.length, 'answer')} worked out before anyone did the task: ${agree === t.right.length ? 'all of them agree' : `${agree} ${agree === 1 ? 'agrees' : 'agree'}${wrong ? `, and in ${wrong} the work is wrong` : ''}`}.` : ''} Three judges, each alone, then said what a person would still have to do, and three others ${PROS ? 'set the work beside what professionals usually hand in' : 'what was best about it'}.${X ? ` The first three left nothing to do. Because ${big.length > 1 ? 'mistakes that matter were' : 'a mistake that matters was'} confirmed, three more said how long it takes to put ${big.length > 1 ? 'them' : 'it'} right, and that counts here.` : ''} Nobody was told who had done it.</p>
  <h4>What is left to do, according to three judges</h4><ul class="crit">${L.map(v => `<li><span class="p">${v[0] ? mins(v[0]) : 'Nothing'}</span><span>${esc(v[1])}${v !== M_ && v[2].length ? `<small>${v[2].map(x => `${esc(x[0])} (${mins(x[1]).replace(' ', '&nbsp;')})`).join(' ')}</small>` : ''}</span></li>`).join('')}</ul>
  ${X ? `<h4>Putting the confirmed ${big.length > 1 ? 'mistakes' : 'mistake'} right, according to three more judges</h4><ul class="crit">${t.fix.map(v => `<li><span class="p">${mins(v[0])}</span><span>${v[1].map(x => esc(x[0]) + (v[1].length > 1 ? ` (${mins(x[1]).replace(' ', '&nbsp;')})` : '')).join(' ')}</span></li>`).join('')}</ul>` : ''}
  <p class="quiet">Three others, who saw only the request, put a person’s time at ${listed(t.hrs.map(h => dec(h)))} hours. The middle answers count.${t.hby ? ' The AI declined to give these estimates, so another AI model stepped in for them.' : ''}</p>
  ${PROS ? `<h4>Against professionals, according to three judges</h4><ul class="crit">${V.map(v => `<li><span class="p">${v.better} of 100</span><span><b>${GRADE[v.grade]}.</b> ${esc(v.why)}${v.weakness ? `<small>Weakest point: ${esc(v.weakness)}</small>` : ''}</span></li>`).join('')}</ul>` : ''}
  ${t.tests?.length ? `<h4>Some of what was tested</h4><ul class="plainlist">${t.tests.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}${t.dropped?.length ? `<h4>Reports that did not hold up</h4><ul class="plainlist">${t.dropped.map(x => `<li>${esc(x[0])}<small>${esc(x[1])}</small></li>`).join('')}</ul>` : ''}</div></details>
  ${otherTask(i)}
  ${more(i, j)}`);
  const tabs = (bar, view, list) => { const b = $(bar); if (!b) return; const put = k => { $(view).replaceChildren(...fileView(list[k])); b.querySelectorAll('button').forEach((x, n) => x.setAttribute('aria-pressed', n === k)); }; b.onclick = e => { const x = e.target.closest('button'); if (x) put(+x.dataset.f); }; if (list.length) put(0); };
  tabs('#ft', '#fv', got); tabs('#it', '#iv', t.inputs);
}
/* a hundred professionals as a hundred strokes; the colored ones would do better */
const hundred = b => `<div class="hundred" role="img" aria-label="${b} of 100 would do better"><i style="width:${b}%"></i></div>`;
/* a person from scratch, against the AI and then a person */
function clock(h, secs, rest, read) {
  const person = h * 60, ai = secs / 60, top = Math.max(person, ai + rest), w = m => Math.max(m ? .6 : 0, 100 * m / top).toFixed(2) + '%', gain = person - rest;
  return `<div class="hours"><div><span>A person, from scratch</span><i style="width:${w(person)};--c:var(--ink-3)"></i><b>about ${span(h)}</b></div><div><span>The AI, then a person</span><span class="two"><i style="width:${w(ai)};--c:var(--ink)"></i>${rest ? `<i style="width:${w(rest)};--c:var(--g${WAY.t.of(rest)})"></i>` : ''}</span><b>${ai >= 1.5 ? mins(ai) : Math.round(secs) + ' s'}${rest ? ' + ' + mins(rest) : ''}</b></div></div><p class="gain">${gain > 0 ? `Saves a person about <b>${hm(gain)}</b>${rest ? `, or ${saved(gain / person)} of the time` : ''}.` : 'Saves a person nothing.'} Reading the work, about ${minutes(read)}, is not counted.</p>`;
}
/* a person's hours for one task as a bar for each kind of assignment: what the AI leaves to do, the time to read its work, and the rest, which is saved. Averages if there are more tasks */
const averages = (ids, l) => { const R = ids.map(id => row(id, l)).filter(Boolean); return R.length ? { l, n: R.length, h: mean(R.map(r => r[6])), left: mean(R.map(r => r[8])), read: mean(R.map(r => r[10])) } : null; };
function hourBars(list) {
  const L = list.filter(Boolean), top = Math.max(...L.map(a => a.h)), w = (m, h) => `${(100 * m / 60 / h).toFixed(2)}%`;
  return `<div class="tbs">${L.map(a => `<div><p><b>${KIND[a.l]}</b> ${hrs(a.h)}<span>${a.left < .05 ? 'nothing' : mins(a.left)} left, ${mins(a.read)} to read</span></p><div class="tb" style="width:${(100 * a.h / top).toFixed(1)}%" role="img" aria-label="${KIND[a.l]}: ${hours(a.h)} from scratch, ${minutes(a.left)} left for a person, ${minutes(a.read)} to read the work">${a.left < .05 ? '' : `<i class="tl" style="flex-basis:${w(a.left, a.h)}"></i>`}<i class="tr" style="flex-basis:${w(a.read, a.h)}"></i><i class="ts"></i></div></div>`).join('')}</div><p class="tkey"><span><i class="tl"></i>left to do</span><span><i class="tr"></i>reading the work</span><span><i class="ts"></i>saved</span></p>`;
}
/* the same for a job or a family: the tasks that were tried both ways, or else those of one kind */
function hoursBox(cells) {
  if (jury()) return ''; const ids = cells.map(i => M.id[i]), two = ids.filter(id => row(id, 'e') && row(id, 'h')), k = two.length ? ['e', 'h'] : [LEVEL], n = two.length || averages(ids, LEVEL).n;
  return `<h3>A person’s hours for ${n > 1 ? 'the average task' : 'one task'}</h3><div class="avs"><p class="quiet">${two.length ? n > 1 ? `Of the ${fmt(n)} tasks that were tried both ways, by AI estimates.` : 'The one task that was tried both ways, by AI estimates.' : n > 1 ? `Of the ${fmt(n)} tasks tried, by AI estimates.` : 'By AI estimates.'}</p>${hourBars(k.map(l => averages(two.length ? two : ids, l)))}</div>`;
}
/* claude.ai has its own way to save a file; on any other address the browser's will do */
async function saver() {
  if (window.claude?.use) return window.claude.use('downloads').catch(() => null); if (window.top !== window) return null;
  return { save: async ({ filename, data }) => { const a = document.createElement('a'), u = URL.createObjectURL(data instanceof Blob ? data : new Blob([data], { type: 'text/csv' })); a.href = u; a.download = filename; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 2e4); } };
}
/* the tables behind the map, offered only where the page is allowed to save a file */
async function wireData() {
  const files = await saver(), box = $('#take'); if (!files || !box) return; box.hidden = false; const say = $('#took'), all = [...box.querySelectorAll('[data-save]')];
  all.forEach(b => b.onclick = async () => { all.forEach(x => x.disabled = true); say.textContent = ''; try { const n = b.dataset.save, parts = await Promise.all(Array.from({ length: RES.parts?.[n] || 1 }, (_, k) => getText(`data/${n}${k ? '.' + (k + 1) : ''}.csv`))); await files.save({ filename: `ai-results-${n}.csv`, data: new Blob(['\ufeff', ...parts.map(t => t.replace(/^\ufeff/, ''))], { type: 'text/csv' }) }); say.textContent = 'Saved.'; } catch (e) { say.textContent = e?.code === 'declined' ? '' : 'The file could not be saved. Please try again.'; } all.forEach(x => x.disabled = false); });
}
/* where to go next: the job's other graded tasks, or its neighbors' */
function more(i, j) {
  const mine = j.cells.filter(k => LV[k] && k !== i).sort((a, b) => (SC[a] - SC[b]) * sign()), line = (k, sub) => `<li><button type="button" data-go="${taskAt(k)}"><i class="hex" style="--c:var(--${hue(LV[k])})"></i><span>${esc(TI[k])}<small>${esc(sub || SEARCH?.tasks[M.id[k]] || '')}</small></span><span class="s">${tag(SC[k])}</span></button></li>`;
  if (mine.length) return `<h3>Also tried in this job</h3><ul class="rows">${mine.slice(0, 8).map(k => line(k)).join('')}</ul>`;
  const near = JOB.filter(o => o !== j && o.f === j.f && o.g).sort((a, b) => Math.hypot(a.x - j.x, a.y - j.y) - Math.hypot(b.x - j.x, b.y - j.y)).slice(0, 4).map(o => o.cells.find(k => LV[k])); return near.length ? `<h3>Nearby on the map</h3><ul class="rows">${near.map(k => line(k, JOB[M.j[k]].t)).join('')}</ul>` : '';
}
function fileView(f) {
  if (f.text) f = { ...f, text: noText(f) ? '' : legible(f.text, f.n) }; const out = [], el = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h !== undefined) e.innerHTML = h; return e; };
  if (f.sheets) f.sheets.forEach((s, k) => { if (f.sheets.length > 1 || s.n) out.push(el('p', 'quiet', `Sheet: ${raw(s.n)}${s.more ? `, first ${s.rows.length} rows` : ''}`)); const g = el('div', 'grid'); g.innerHTML = cells(s.rows); g.style.marginBottom = '12px'; out.push(g); });
  if (f.pages) for (const p of f.pages) { const b = el('button', 'page'); b.type = 'button'; b.setAttribute('aria-label', 'Enlarge this page of ' + f.n); const c = el('canvas'); c.width = p[2]; c.height = p[3]; const im = sprite(p[4]), draw = () => c.getContext('2d').drawImage(im, p[0], p[1], p[2], p[3], 0, 0, p[2], p[3]); im.complete && im.naturalWidth ? draw() : im.addEventListener('load', draw, { once: true }); b.append(c); b.onclick = () => big(c); out.push(b); }
  if (f.text && f.pages && (f.md || f.np)) { const d = el('details', '', `<summary>Read it as text</summary>`); d.append(f.md ? el('div', 'prose', md(f.text)) : el('pre', 'text', raw(f.text))); out.push(d); } else if (f.text) out.push(f.md ? el('div', 'prose', md(f.text) + (f.after || '')) : el('pre', 'text', raw(f.text)));
  if (f.morep > 0) out.push(el('p', 'quiet', `${f.morep} more ${f.morep === 1 ? 'page' : 'pages'}, not pictured.`)); if (f.ms) out.push(el('p', 'quiet', `${plural(f.ms, 'more sheet')}, not shown.`)); if (!out.length) out.push(el('p', 'quiet', esc(f.note || 'No preview for this kind of file.'))); return out;
}
/* a spreadsheet page: as in a real one, a title or note runs on over the empty cells beside it and does not widen its column */
function cells(rows) {
  const val = v => Array.isArray(v) ? v[0] : v, none = v => v == null || v === '', w = Math.max(1, ...rows.map(r => r.findLastIndex(c => !none(val(c))) + 1)), W = Array(w).fill(0), free = (r, m) => { let n = m + 1; while (n < w && none(val(r[n]))) n++; return n - m; };
  const loose = [], wide = new Map(); rows.forEach((r, n) => r.forEach((c, m) => { const v = val(c); if (none(v)) return; const l = String(v).length, k = typeof v === 'number' ? 1 : free(r, m); if (k > 1) loose.push([l, n, m, k]); else W[m] = Math.max(W[m], Math.min(34, l)); }));
  const room = (m, k) => { let s = 0; for (let i = m; i < m + k; i++) s += W[i] + 2; return s * Math.max(1, 50 / W.reduce((a, b) => a + b + 2, 0)); };
  for (const [l, n, m, k] of loose.sort((a, b) => a[0] - b[0])) if (l > W[m] + 1) { if (room(m, k) >= Math.min(34, l)) wide.set(n + ',' + m, k); else W[m] = Math.min(34, l); }
  const row = (r, n) => { let s = ''; for (let m = 0; m < w; m++) { const v = val(r[m]), num = typeof v === 'number', k = wide.get(n + ',' + m) || 1, c = [num && 'r', Array.isArray(r[m]) && 'b', k > 1 && 'o'].filter(Boolean).join(' '); s += none(v) ? '<td></td>' : `<td${c ? ` class="${c}"` : ''}${k > 1 ? ` colspan="${k}"` : ''}>${num ? fmtCell(v) : raw(v)}</td>`; m += k - 1; } return `<tr><th>${n + 1}</th>${s}</tr>`; };
  return `<table><thead><tr><th></th>${W.map((_, n) => `<th>${String.fromCharCode(65 + n)}</th>`).join('')}</tr></thead><tbody>${rows.map(row).join('')}</tbody></table>`;
}
const fmtCell = v => Number.isInteger(v) ? String(v) : String(Math.round(v * 1e4) / 1e4);
/* the four-minute film about the map and the results. On claude.ai the film itself is one of the map's assets (PICS.film), everywhere else it lies beside the page */
const filmSrc = () => (PICS?.['video/film.mp4'] ? '/_blob/' + PICS['video/film.mp4'] : 'video/film.mp4');
function film() {
  if (document.querySelector('dialog.filmbox')) return;
  const d = document.createElement('dialog'); d.className = 'filmbox'; d.setAttribute('aria-label', 'The film about this map');
  const v = document.createElement('video'); v.controls = true; v.playsInline = true; v.preload = 'auto'; v.poster = 'video/film.webp'; v.src = filmSrc();
  const t = document.createElement('track'); t.kind = 'captions'; t.label = 'English'; t.srclang = 'en'; t.src = 'video/film.vtt'; t.default = true; v.append(t);
  const x = document.createElement('button'); x.type = 'button'; x.className = 'filmx'; x.setAttribute('aria-label', 'Close'); x.innerHTML = '&times;'; x.onclick = () => d.close();
  v.onerror = () => { const u = typeof PUB === 'string' && PUB ? PUB + 'video/film.mp4' : ''; const p = document.createElement('p'); p.className = 'filmbad'; p.innerHTML = `The film did not load.${u ? ` <a href="${u}" target="_blank" rel="noopener">Watch it on the public copy</a>.` : ''}`; v.replaceWith(p); };
  d.append(v, x); d.onclick = e => { if (e.target === d) d.close(); };  // a click beside the film closes it, as Escape does
  d.onclose = () => { v.pause(); v.removeAttribute('src'); v.load(); d.remove(); };
  document.body.append(d); d.showModal(); v.play().catch(() => {});  // a browser that does not play by itself shows the cover and its own play button
}
function big(c) { const d = document.createElement('dialog'), k = document.createElement('canvas'); k.width = c.width; k.height = c.height; k.getContext('2d').drawImage(c, 0, 0); d.append(k); d.onclick = () => d.close(); d.onclose = () => d.remove(); document.body.append(d); d.showModal(); }
/* just enough Markdown for emails, notes and the text of Word files. A sign after a backslash stands for itself, so it waits under another number until the markup is done */
const hold = c => String.fromCharCode(0xE000 + c.charCodeAt(0)), held = t => t.replace(/(`[^`]+`)|\\([!-\/:-@\[-`{-~])/g, (_, code, c) => code ? code.replace(/[<*_[]/g, hold) : hold(c));
function md(s) {
  const inl = t => raw(held(t).replace(/\\$/gm, '')).replace(/`([^`]+)`/g, '<code>$1</code>').replace(/\*\*((?:[^*]|\*[^*]+\*)+?)\*\*(?!\*)/g, '<strong>$1</strong>').replace(/(^|[\s(>])\*([^*\s][^*\n]*)\*/g, '$1<em>$2</em>').replace(/(^|[\s(>])_([^_\s][^_\n]*)_(?=[\s).,;:<]|$)/g, '$1<em>$2</em>').replace(/\[([^\]]+)\]\((?:[^)]+)\)/g, '$1')
    .replace(/&lt;br\s*\/?&gt;/g, '<br>').replace(/&lt;li&gt;/g, '<br>• ').replace(/&lt;(\/?)(u|sub|sup|strong|em|b|i)&gt;/g, '<$1$2>').replace(/&lt;(?:img\b|\/?(?:span|ul|ol|li)\b).*?&gt;/g, '').replace(/&lt;(https?:[^\s&]+)&gt;/g, '$1').replace(/[-]/g, c => raw(String.fromCharCode(c.charCodeAt(0) - 0xE000)));
  const lines = b => inl(b.join('\n')).replace(/\n/g, '<br>'), L = String(s || '').replace(/\r/g, '').split('\n'), o = [], row = (r, t) => `<tr>${r.map(x => `<${t}>${x}</${t}>`).join('')}</tr>`; let i = 0;
  while (i < L.length) {
    const l = L[i]; let m;
    if (!l.trim()) { i++; continue; } if (/^```/.test(l)) { const b = []; i++; while (i < L.length && !/^```/.test(L[i])) b.push(L[i++]); i++; o.push(`<pre class="text">${raw(b.join('\n'))}</pre>`); continue; }
    if (/^\s*<table\b/.test(l)) { const b = []; let deep = 0; do { deep += (L[i].match(/<table\b/g) || []).length - (L[i].match(/<\/table>/g) || []).length; b.push(L[i++]); } while (i < L.length && deep > 0); const t = b.join('\n'), end = t.search(/… \(the rest is not shown here\)\s*$/); o.push(htmlTable(end < 0 ? t : t.slice(0, end)) + (end < 0 ? '' : `<p>${raw(t.slice(end))}</p>`)); continue; }
    if ((m = /^(#{1,5})\s+(.*)/.exec(l))) { o.push(`<h4>${inl(m[2])}</h4>`); i++; continue; } if (/^\s*([-*_])(\s*\1){2,}\s*$/.test(l)) { o.push('<hr>'); i++; continue; }
    if (/^\s*\|.*\|/.test(l) && /^\s*\|?[\s:|-]+\|/.test(L[i + 1] || '')) { const cell = r => held(r).trim().replace(/^\||\|$/g, '').split('|').map(x => inl(x.trim())), top = cell(l); let h = `<table>${top.some(x => x) ? row(top, 'th') : ''}`; i += 2; while (i < L.length && /^\s*\|/.test(L[i])) h += row(cell(L[i++]), 'td'); o.push(h + '</table>'); continue; }
    if (/^\s*([-*+]|\d+[.)])\s+/.test(l)) { const ord = /^\s*\d/.test(l), b = []; while (i < L.length && (/^\s*([-*+]|\d+[.)])\s+/.test(L[i]) || (/^\s{2,}\S/.test(L[i]) && b.length))) { if (/^\s*([-*+]|\d+[.)])\s+/.test(L[i])) b.push(inl(L[i].replace(/^\s*([-*+]|\d+[.)])\s+/, ''))); else b[b.length - 1] += ' ' + inl(L[i].trim()); i++; } o.push(`<${ord ? 'ol' : 'ul'}>${b.map(x => `<li>${x}</li>`).join('')}</${ord ? 'ol' : 'ul'}>`); continue; }
    if (/^>/.test(l)) { const b = []; while (i < L.length && /^>/.test(L[i])) b.push(L[i++].replace(/^>\s?/, '')); o.push(`<blockquote>${lines(b)}</blockquote>`); continue; }
    const b = []; while (i < L.length && L[i].trim() && !/^(#{1,5}\s|```|>|\s*<table\b|\s*([-*+]|\d+[.)])\s+|\s*\|.*\|)/.test(L[i])) b.push(L[i++]); if (!b.length) b.push(L[i++]); o.push(`<p>${lines(b)}</p>`);
  } return o.join('');
}
/* a Word table that Markdown cannot hold comes as HTML, perhaps cut off at the end: only its words, its bold and its merged cells are kept */
function htmlTable(src) {
  const T = new DOMParser().parseFromString(src, 'text/html').querySelector('table'); if (!T) return '';
  const say = n => [...n.childNodes].map(c => c.nodeType === 3 ? raw(c.nodeValue.replace(/\s+/g, ' ')) : c.nodeType !== 1 ? '' : /^BR$/.test(c.tagName) ? '<br>' : /^(STRONG|EM|SUB|SUP|U)$/.test(c.tagName) ? `<${c.tagName.toLowerCase()}>${say(c)}</${c.tagName.toLowerCase()}>` : /^(P|DIV|LI|TR|BLOCKQUOTE|H\d|TABLE|UL|OL)$/.test(c.tagName) ? `${c.tagName === 'LI' ? '• ' : ''}${say(c)}<br>` : say(c) + (/^T[DH]$/.test(c.tagName) ? ' ' : '')).join('');
  const rows = [...T.rows].map(r => [...r.cells].map(c => [c, say(c).replace(/(\s|<br>)+$/, '').replace(/^(\s|<br>)+/, '').replace(/(\s*<br>\s*)+/g, '<br>')])).filter((r, k) => k || r.some(([, t]) => t));
  return `<table>${rows.map(r => `<tr>${r.map(([c, t]) => { const g = c.tagName.toLowerCase(); return `<${g}${c.colSpan > 1 ? ` colspan="${c.colSpan}"` : ''}${c.rowSpan > 1 ? ` rowspan="${c.rowSpan}"` : ''}>${t}</${g}>`; }).join('')}</tr>`).join('')}</table>`;
}

/* ---------- table of jobs, and how it was done ---------- */
let sortBy = 'left', sortDir = 1, sortFor = 't', famPick = '', word = ''; const OWNCOL = { t: 'left', s: 'gain', m: 'm', b: 'b' };
function sheet(v, back) {
  if (v && JB !== 'us') { JB = 'us'; recolor(); }
  const el = $('#sheet'), on = el.hidden ? '' : el.dataset.v, same = el.dataset.v === v; if (on) PLACE[on] = el.scrollTop; document.body.classList.toggle('sheeted', !!v); el.hidden = !v; $('#views').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.view === (v || ARR))); if (!v) return; $('#panel').hidden = true; document.body.classList.remove('paneled'); pads(); const at = on === v || back ? PLACE[v] || 0 : 0; el.dataset.v = v; /* drawn again after a new choice, it stays where it was */
  if (v === 'findings') { findings(el, at, same); return; }
  if (v === 'about') { el.innerHTML = `<div class="read">${RES.about}</div>`; const o = $('#other-judges'); if (o && SECOND?.sum.about) o.innerHTML = SECOND.sum.about; wireData(); el.scrollTop = at; return; }
  if (BY !== sortFor) { sortFor = BY; if (Object.values(OWNCOL).includes(sortBy)) { sortBy = OWNCOL[BY]; sortDir = sign(); } } /* another measure: its own column leads */
  el.innerHTML = `<div class="wrap"><div class="jobshead"><h2>Every job</h2><button type="button" id="dl" class="plain" hidden>Download<span> every result</span> (CSV)</button></div><div class="tools">${levels()}${pick('by', WAYS, BY)}<label class="vh" for="tf">Filter by job name</label><input id="tf" type="search" placeholder="Filter by job name" value="${raw(word)}"><label class="vh" for="ts">Job family</label><select id="ts"><option value="">All families</option>${FAM.map(f => `<option value="${f.i}"${String(f.i) === famPick ? ' selected' : ''}>${esc(f.s)}</option>`).join('')}</select><span class="quiet" id="tn"></span></div>${barkeys()}<div class="scroll"><table class="jobs${BY === 's' ? ' hrs' : ''}"><thead><tr>${COLS.map(([k, n, s]) => `<th scope="col" data-k="${k}"><button type="button">${s ? `<span>${n}</span><span>${s}</span>` : n}</button></th>`).join('')}</tr></thead><tbody></tbody></table></div></div>`;
  $('#tf').oninput = e => { word = e.target.value; rows(); }; $('#ts').onchange = e => { famPick = e.target.value; rows(); }; offerCSV(); $('.jobs thead').onclick = e => { const k = e.target.closest('th')?.dataset.k; if (!k || k === 'bar') return; sortDir = k === sortBy ? -sortDir : ['t', 'left', 'm', 'b'].includes(k) ? 1 : -1; sortBy = k; rows(); }; rows(); el.scrollTop = at;
}
/* every task with its grade, as a spreadsheet file; only where the viewer allows downloads */
async function offerCSV() {
  const d = await saver(), b = $('#dl'); if (!d || !b) return; b.hidden = false;
  b.onclick = async () => {
    const was = b.innerHTML; b.disabled = true; b.textContent = 'Preparing the file…'; await loadSearch(); const q = v => v == null ? '' : /[",\n]/.test(v) ? '"' + String(v).replace(/"/g, '""') + '"' : v;
    const cols = ['assignment', 'hours_for_a_person_from_scratch', 'minutes_left_for_a_person', 'time_saved_percent', 'judges_of_3_who_say_nothing_is_left', ...(PROS ? ['professionals_better_of_100'] : []), 'mistakes_that_matter', 'harmless_slips', 'ai_minutes', 'minutes_to_read_the_work'], of = (i, l) => { const r = row(M.id[i], l); return r ? [r[2], r[6], r[8], Math.round(1000 * (1 - r[8] / 60 / r[6])) / 10, r[9], ...(PROS ? [r[1]] : []), r[0], r[7], r[5], Math.round(r[10])] : Array(cols.length).fill(''); }, L = [['onet_task_id', 'onet_soc_code', 'job', 'job_family', 'onet_task', 'computer_work', 'computer_percent_of_time_if_partly', ...cols.map(c => 'everyday_' + c), ...cols.map(c => 'demanding_' + c), ...(SECOND ? ['other_company_judge_1', 'other_company_judge_1_minutes_left', 'other_company_judge_2', 'other_company_judge_2_minutes_left'] : [])].join(',')];
    for (let i = 0; i < N; i++) { const j = JOB[M.j[i]]; L.push([M.id[i], j.c, M.jobs[M.j[i]].t, FAM[j.f].l, SEARCH.tasks[M.id[i]], ['yes', 'partly', 'no'][M.k[i]], PART[i] || '', ...of(i, 'e'), ...of(i, 'h'), ...(SECOND ? drawn(M.id[i])?.flatMap(v => [SECOND.j[v[0]][0], v[1]]) || Array(4).fill('') : [])].map(q).join(',')); }
    try { await d.save({ filename: 'onet-ai-task-results.csv', data: '\ufeff' + L.join('\n') }); b.innerHTML = was; } catch (e) { b.innerHTML = /declin|cancel|abort/i.test(e?.code + e?.message) ? was : 'The file could not be saved here'; } b.disabled = false;
  };
}
/* the third word of an entry is for phones */
const COLS = [['t', 'Job'], ['share', 'Computer work'], ['g', 'Tasks tried'], ['bar', 'Results'], ['left', 'Left for a person, per task', 'Left per task'], ['gain', 'Time saved, per task', 'Saved per task'], ['m', 'Mistakes that matter, per task', 'Mistakes per task'], ...(PROS ? [['b', 'Of 100 professionals, would do better', 'Better, of 100']] : []), ['w', 'Median pay'], ['e', 'People employed']];
function rows() {
  const w = norm(word), l = JOB.filter(j => (!famPick || j.f === +famPick) && (!w || norm(j.t).includes(w))).sort((a, b) => { const x = a[sortBy], y = b[sortBy]; if (sortBy === 't') return x < y ? -sortDir : sortDir; return (x == null) - (y == null) || (x - y) * sortDir || b.g - a.g || even(a, b); });
  $('#tn').textContent = plural(l.length, 'job'); document.querySelectorAll('.jobs th').forEach(h => h.setAttribute('aria-sort', h.dataset.k === sortBy ? (sortDir > 0 ? 'ascending' : 'descending') : 'none'));
  $('.jobs tbody').innerHTML = l.map(j => `<tr><td><button type="button" data-go="job-${slug(j)}">${esc(j.t)}</button><small>${esc(FAM[j.f].s)}</small></td><td>${Math.round(100 * j.share)}%</td><td>${j.g === j.n[0] ? j.g || '' : `${j.g}&nbsp;of&nbsp;${j.n[0]}`}</td><td>${j.g ? bar(j.lv) : ''}</td><td>${j.left == null ? '' : mins(j.left)}</td><td>${j.gain == null ? '' : `${hrs(j.gain)} <small>${saved(j.saved).replace('over ', '&gt;')}</small>`}</td><td>${dec(j.m)}</td>${PROS ? `<td>${j.b == null ? '' : Math.round(j.b)}</td>` : ''}<td>${j.w ? '$' + fmt(j.w) : ''}</td><td>${j.e ? fmt(j.e) : ''}</td></tr>`).join('');
}
boot().catch(e => { console.error(e); $('#lede').textContent = 'The map data did not load. Reload the page to try again.'; });
