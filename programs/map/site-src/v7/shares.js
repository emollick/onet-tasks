'use strict';
/* The second arrangement: the same hexagons leave the map and line up. All tasks in one block, or one row for each family or job: the width is always 0 to 100% of the tasks, so shares can be read off.
   Also what the hexagons can be colored by: our own test, and two other studies of the same tasks. Shares its variables with app.js. */
let ARR = 'map', ROWS = 'all', SRC = 'us', WHO = 'h', USE = 'n', OTH = null;
let LAY = null; /* the chart on show: rows, size, first view. null on the map */
let SPOT, MX, MY, ZX, ZY, DL, GRP, LISTED, GOOD, PART, PARTS = null; /* SPOT is for the graphics card: where each hexagon comes from, where it goes, its size there, and when it leaves */
let GO = 1, goT = 0, goMs = 1, FREE = 0, SHOWN = 'us', WAS = 'us', TODO = 0; /* SHOWN: the colors on show, one of the sets below; WAS: those before the last change. TODO: computer tasks not tried yet */
const SWITCH = [['us', 'Our test'], ['pred', 'Predicted'], ['used', 'In use']];

/* ---------- what to color by ---------- */
/* k: color number in the shader. c: the same color in the page's styles. big: the main group it belongs to */
const PAL = {
  us: [['land', 'land-part', 'todo', 'g1', 'g2', 'g3', 'g4', 'g5'], ['n0', 'n1', 'n2', 'g1', 'g2', 'g3', 'g4', 'g5']],
  hrs: [['land', 'land-part', 'todo', 'h1', 'h2', 'h3', 'h4', 'h5'], ['n0', 'n1', 'n2', 'h1', 'h2', 'h3', 'h4', 'h5']], /* our test again, by the hours saved */
  pred: [['land', 'todo', 'todo', 'todo', 'todo', 'todo', 'todo', 'p1'], ['n0', 'n1', 'n2', 'n2', 'n2', 'n2', 'n2', 'p1']],
  used: [['land', 'todo', 'todo', 'todo', 'u4', 'u3', 'u2', 'u1'], ['n0', 'n1', 'n2', 'n2', 'u4', 'u3', 'u2', 'u1']] };
const groups = () => SRC === 'pred' ? [{ k: 7, c: 'p1', big: 0, n: 'Expected' }, { k: 0, c: 'n0', big: 1, n: 'Not expected' }, { k: 1, c: 'n1', big: 2, n: 'No label' }]
  : SRC === 'used' ? [...(USE === 'n' ? [{ k: 7, c: 'u1', n: '1,000 conversations or more' }, { k: 6, c: 'u2', n: '100 to 999' }, { k: 5, c: 'u3', n: '15 to 99' }] : [{ k: 7, c: 'u1', n: '90% or more' }, { k: 6, c: 'u2', n: '75 to 89%' }, { k: 5, c: 'u3', n: '50 to 74%' }, { k: 4, c: 'u4', n: 'Under half' }, { k: 1, c: 'n1', n: 'Too few to say' }]).map(g => ({ ...g, big: 0 })), { k: 0, c: 'n0', big: 1, n: 'Not listed' }]
  : [...BANDS.map(l => ({ k: l + 2, c: hue(l), big: 0, n: BAND(l) })), { k: 2, c: 'n2', big: 0, n: jury() ? 'Not judged by them' : sentence(noneYet()) }, { k: 1, c: 'n1', big: 1, n: 'Partly computer work' }, { k: 0, c: 'n0', big: 2, n: 'Not computer work' }];
const BIG = () => ({ us: [{ n: 'Computer work', s: 'Computer', c: TODO === N ? 'n2' : hue(5), c2: TODO ? 'n2' : 0 }, { n: 'Partly computer work', s: 'Partly', c: 'n1' }, { n: 'Not computer work', s: 'Not', c: 'n0' }],
  pred: [{ n: 'Expected', s: 'Expected', c: 'p1' }, { n: 'Not expected', s: 'Not', c: 'n0' }], used: [{ n: 'Seen in use', s: 'In use', c: 'u2' }, { n: 'Not listed', s: 'Not', c: 'n0' }] })[SRC];
function readOther() {
  PART = new Uint8Array(N); if (OTH?.s) for (let i = 0; i < N; i++) PART[i] = Math.max(0, OTH.s.charCodeAt(i) - 96) * 5; /* for a task that is partly computer work: the share of its time that is, in percent */
  LISTED = new Int32Array(N); GOOD = new Int16Array(N).fill(-1); if (OTH) OTH.u[0].forEach((i, k) => { LISTED[i] = OTH.u[1][k]; GOOD[i] = OTH.u[2][k]; });
}
/* which group a task is in; called after the results are counted */
function sortOut() {
  const n = LISTED; TODO = 0; for (let i = 0; i < N; i++) if (!LV[i] && !M.k[i]) TODO++;
  for (let i = 0; i < N; i++) {
    if (SRC === 'us') { GRP[i] = LV[i] ? 5 - LV[i] : 5 + M.k[i]; if (GRP[i] === 6 && PART[i]) TINT[i] = clamp(Math.round(PART[i] * .07), 1, 7); continue; }
    if (SRC === 'pred') GRP[i] = hoped(WHO, i) ? 0 : OTH[WHO][i] === '0' ? 1 : 2; else GRP[i] = USE === 'n' ? (n[i] >= 1000 ? 0 : n[i] >= 100 ? 1 : n[i] ? 2 : 3) : !n[i] ? 5 : GOOD[i] < 0 ? 4 : GOOD[i] >= 90 ? 0 : GOOD[i] >= 75 ? 1 : GOOD[i] >= 50 ? 2 : 3;
  }
  if (SRC !== 'us') { const G = groups(); for (let i = 0; i < N; i++) { CODE[i] = G[GRP[i]].k; TINT[i] = 0; } }
}
const colors = (src, rows) => PAL[src][rows].flatMap(n => hex3(C[n]));
const both = () => { const at = s => { const a = colors(s, 0), b = colors(s, 1); return a.map((v, k) => v + (b[k] - v) * FREE); }; return new Float32Array([...at(WAS), ...at(SHOWN)]); };
/* what is known about one task from the source on show, in a few words */
/* the study of 2024 has two kinds of yes: 1, with a language model alone, and 2, only with software built on one. A language model that can use tools covers both, so they are one group here */
const hoped = (who, i) => OTH[who][i] === '1' || OTH[who][i] === '2';
const PREDICTED = { 1: 'Expected to take half the time or less with a language model', 2: 'Expected to take half the time or less with a language model', 0: 'Not expected to go much faster with a language model' };
const known = i => SRC === 'pred' ? PREDICTED[OTH[WHO][i]] || 'No label' : SRC === 'used' ? (LISTED[i] ? `Seen in ${fmt(LISTED[i])} sampled conversations with Claude${GOOD[i] >= 0 ? `, ${GOOD[i]}% of them successful` : ''}` : 'Not listed among the uses of Claude') : LV[i] ? says(i) : [jury() ? 'Computer work, not judged by the other AIs' : why(i) ? 'Computer work, no result' : 'Computer work, not tried' + yet(), PART[i] ? `Partly computer work, about ${PART[i]}% of the time. Not tried` : 'Partly computer work, not tried', 'Not computer work, not tried'][M.k[i]];

/* ---------- the view, as it stands in the address: #shares-families-predicted, #map-used, #map-demanding-hours. What is not named is as at first: everyday work, by the time left. Only letters, digits and hyphens, because claude.ai drops a link’s ending that has anything else. Older links have a + between the words ---------- */
const SAY = { families: { rows: 'fam' }, jobs: { rows: 'jobs' }, results: { rows: 'us' }, predicted: { src: 'pred' }, gpt4: { src: 'pred', who: 'g' }, used: { src: 'used' }, success: { src: 'used', use: 'y' }, others: { jury: 'them' }, demanding: { level: 'h' }, hours: { by: 's' }, mistakes: { by: 'm' }, professionals: { by: 'b' } };
/* an address in two parts: the place, and the words that say how it looks */
function parts(a = location.hash.slice(1)) { const at = /^(?:shares-)?(?:(?:family|job)-[\d-]*\d|task-\d+(?:-demanding(?![^+-]))?)|^[a-z]+/.exec(a)?.[0] || ''; return [at, a.slice(at.length).split(/[-+]/).filter(Boolean)]; }
const bare = () => parts()[0].replace(/^(shares-?|map$)/, '');
function address(h, arr = ARR, src = SRC) {
  const view = (LEVEL === 'h' && !/^task/.test(h) ? '-demanding' : '') + ({ s: '-hours', m: '-mistakes', b: '-professionals' }[BY] || '') + (arr === 'shares' && !/^family/.test(h) ? { fam: '-families', jobs: '-jobs', us: '-results' }[ROWS] || '' : '') + (src === 'pred' ? WHO === 'g' ? '-gpt4' : '-predicted' : src === 'used' ? USE === 'y' ? '-success' : '-used' : jury() ? '-others' : '');
  return (arr === 'shares' ? h ? 'shares-' + h : 'shares' : h || (view ? 'map' : '')) + view;
}
/* the table of jobs has the kind of assignment and the measure in its address: #jobs-demanding-hours */
const tableAt = () => address('jobs', 'map', 'us').replace('-others', '');
/* write the view into the address; an open task has an address of its own for each kind of assignment. The findings and the method page are not part of the view */
function readdress() { if (document.body.classList.contains('sheeted')) { if (bare() === 'jobs') history.replaceState(null, '', '#' + tableAt()); return; } const i = cellOf.get(+/^task-(\d+)/.exec(bare())?.[1]); history.replaceState(null, '', '#' + address(i === undefined ? bare() : taskAt(i))); }
/* take the view from an address. 2: the colors change, 1: only the arrangement, 0: nothing */
function setView(full, list) {
  const arr = /^shares(-|$)/.test(full) ? 'shares' : 'map', w = { rows: 'all', src: 'us', who: 'h', use: 'n', jury: 'us', by: 't', level: /^(shares-)?task-\d+-demanding$/.test(full) ? 'h' : 'e' }; for (const v of list) if (PROS || v !== 'professionals') Object.assign(w, SAY[v]); if (!OTH) w.src = 'us'; if (!SECOND || w.src !== 'us') w.jury = 'us'; if (w.jury === 'them' && /^(shares-)?task-\d+-demanding$/.test(full)) w.jury = 'us'; if (w.jury === 'them') { w.level = 'e'; w.by = 't'; } if (!has('h')) w.level = 'e'; else if (!has('e')) w.level = 'h'; if (/^shares-family/.test(full) || (w.src === 'us' && w.rows === 'us')) w.rows = 'fam';
  const color = w.src !== SRC || (w.src === 'pred' && w.who !== WHO) || (w.src === 'used' && w.use !== USE) || w.jury !== JB || w.level !== LEVEL || w.by !== BY, other = arr !== ARR || (arr === 'shares' && w.rows !== ROWS);
  ARR = arr; SRC = w.src; if (w.level !== LEVEL) faces.clear(); JB = w.jury; LEVEL = w.level; BY = w.by; if (SRC === 'pred') WHO = w.who; if (SRC === 'used') USE = w.use; if (arr === 'shares') ROWS = w.rows; return color ? 2 : other ? 1 : 0;
}

/* the table takes these from its address and leaves the map behind it as it is. true: the colors change */
function setTable(list) { const was = [ARR, SRC], v = setView('map', list.filter(v => !SAY[v]?.src && !SAY[v]?.rows && !SAY[v]?.jury)); [ARR, SRC] = was; return v === 2; }

/* ---------- counting ---------- */
/* shares of a set of tasks: of the tasks, of the jobs that have at least one, of the jobs where it is half or more, and of the tasks when a job counts as often as people work in it */
const crowd = j => j.e ? j.e / (crowd.n ||= JOB.reduce((m, x) => m.set(x.c.slice(0, 7), (m.get(x.c.slice(0, 7)) || 0) + 1), new Map())).get(j.c.slice(0, 7)) : 0; /* jobs that share one published number share its people */
function counts(cells) { const G = groups(), n = new Array(BIG().length + 1).fill(0), g = new Array(G.length).fill(0); for (const i of cells) { g[GRP[i]]++; n[G[GRP[i]].big]++; } return { n, g, all: cells.length }; }
function scope(jobs) {
  const B = BIG().length, t = new Array(B).fill(0), any = new Array(B).fill(0), w = new Array(B).fill(0), half = new Array(B).fill(0), g = new Array(groups().length).fill(0); let all = 0, W_ = 0;
  for (const j of jobs) { const c = counts(j.cells), e = crowd(j); all += c.all; W_ += e; c.g.forEach((v, k) => g[k] += v); for (let k = 0; k < B; k++) { t[k] += c.n[k]; half[k] += c.n[k] * 2 >= c.all; any[k] += c.n[k] > 0; w[k] += e * c.n[k] / c.all; } }
  return { all, jobs: jobs.length, t: t.map(v => v / all), any: any.map(v => v / jobs.length), half: half.map(v => v / jobs.length), w: w.map(v => W_ ? v / W_ : null), n: t, g };
}
const pc = v => v == null ? '' : v > 0 && v < .005 ? '<1%' : v < 1 && v > .995 ? '>99%' : Math.round(100 * v) + '%';
const small = v => v > 0 && v < .01 ? Math.max(.1, 100 * v).toFixed(1) + '%' : pc(v); /* as in the key of the map */

/* ---------- where the hexagons go ---------- */
/* the part of the window a chart may use */
function region() {
  const open = !$('#panel').hidden, deep = selFam >= 0 || selJob >= 0;
  if (LOW() && !open) { const t = deep ? 104 : 66; return { l: 268, t, w: W - 344, h: H - t - 66 }; }
  if (W < 821) { const t = open ? 62 : deep ? 112 : Math.round($('#title').getBoundingClientRect().bottom) + 10, b = open ? H * .38 - 6 : Math.round(Math.min(keyTop(), $('#zoom').getBoundingClientRect().top)) - 8; return { l: 14, t, w: W - 28, h: Math.max(120, b - t) }; }
  const t = W < 1201 ? 128 : 84, l = open && W < 1201 ? 24 : 350; return { l, t, w: W - l - (open ? 560 : 96), h: H - t - 20 }; /* a narrow window hides the key while a panel is open */
}
const wide = (t, f) => { cx2.font = f; return cx2.measureText(t).width; };
/* as much of a name as fits on one line */
function cut(t, f, w) { if (wide(t, f) <= w) return t; let a = 1, b = t.length; while (a < b) { const m = (a + b + 1) >> 1; if (wide(t.slice(0, m) + '…', f) <= w) a = m; else b = m - 1; } return t.slice(0, a).replace(/[\s,.-]+$/, '') + '…'; }
/* how high a block of h hexagons is, in hexagon widths */
const high = h => ROT ? (h > 1 ? h + .5 : 1) : (h - 1) * R3 + 2 / Math.sqrt(3);
/* fill one row, h hexagons deep, column by column: a share of its width is a share of its tasks. s: a hexagon's width if it is regular; S: the same for the whole chart */
function fill(cells, x, y, w, h, s, S = s) {
  const cols = Math.ceil(cells.length / h), line = h === 1, half = !ROT && !line ? .5 : 0, p = w / (cols + half), ux = ROT ? (line ? 2 / Math.sqrt(3) : R3) : 1;
  cells.forEach((i, k) => { const c = Math.floor(k / h), r = k % h; X[i] = x + (c + .5 + (half && r % 2 ? .5 : 0)) * p; Y[i] = y + (ROT ? r + .5 + (!line && c % 2 ? .5 : 0) : r * R3 + 1 / Math.sqrt(3)) * s; ZX[i] = p / ux / S; ZY[i] = s / S; });
}
const NUM = 54; /* width of a column of numbers */
/* all tasks in one block */
function layBlock(R, list) {
  const r = list[0], n = r.cells.length, above = R.w < 600, head = above ? 84 : 104, t = Math.max(120, R.h - head), s0 = Math.sqrt(R.w * t / (n * R3)), h = Math.max(1, Math.round(ROT ? t / s0 : t / s0 / R3)), s = t / high(h);
  fill(r.cells, 0, head, R.w, h, s); Object.assign(r, { x0: 0, x1: R.w, y0: head, y1: head + t, ya: head, yb: head + t }); return { rows: list, s, w: R.w, h: head + t, above, head, kind: 'block' };
}
/* rows as deep as they have tasks: the families, or the groups of our own test */
function layStrips(R, list) {
  const above = R.w < 600, fs = above ? 14.5 : 16, lab = above ? 0 : Math.ceil(Math.max(...list.map(r => wide(r.n, `700 ${fs}px ${C.body}`)))) + 14, nums = above ? 0 : NUM * BIG().length + 8, head = above ? 42 : 50, bar = R.w - lab - nums, gap = above ? 9 : 7, lead = above ? 20 : 0;
  const deep = (n, u) => { const a = Math.max(1, Math.floor(n / u)), b = a + 1, off = h => Math.abs(Math.log(u * h / n)); return off(a) <= off(b) || u * a / n > .98 ? a : b; };
  const tall = u => list.reduce((y, r) => y + lead + gap + Math.max(high(deep(r.cells.length, u)) * bar / u, above ? 0 : fs * 1.15), head);
  let u = above ? 118 : 70; if (!above) while (tall(u) > R.h && u < 460) u += 2; const s = bar / u; let y = head;
  for (const r of list) { const h = deep(r.cells.length, u), t = high(h) * s, box = Math.max(t, above ? 0 : fs * 1.15), y0 = y + lead + (box - t) / 2; fill(r.cells, lab, y0, bar, h, s); Object.assign(r, { x0: lab, x1: lab + bar, y0, y1: y0 + t, ya: y, yb: y + lead + box + gap }); y += lead + gap + box; }
  return { rows: list, s, w: R.w, h: y, above, fs, head, kind: 'strips' };
}
/* the jobs of one family: rows of equal height, each as many lines deep as keeps its hexagons in shape */
function layList(R, list) {
  const above = R.w < 470, head = above ? 42 : 50, min = above ? 39 : 19.5; let L = 1; if (!above) while (L < 3 && Math.ceil(list.length / L) * min > R.h - head && R.w / (L + 1) > 320) L++;
  const per = Math.ceil(list.length / L), rowH = clamp((R.h - head) / per, min, above ? 44 : 42), gapX = 30, colW = (R.w - (L - 1) * gapX) / L, fs = above ? 14.5 : clamp(rowH * .66, 13.5, 16.5), nums = above ? 0 : L === 1 && colW > 560 ? NUM * BIG().length + 8 : 46;
  const lab = above ? 0 : Math.min(Math.ceil(Math.max(...list.map(r => wide(r.n, `700 ${fs}px ${C.body}`)))) + 14, Math.max(colW * .44, 170)), bar = colW - lab - nums, tall = above ? 17 : Math.min(rowH * .8, 34), s = tall / high(1);
  const shape = (n, h) => Math.abs(Math.log(bar / (Math.ceil(n / h) + (!ROT && h > 1 ? .5 : 0)) / (ROT ? h > 1 ? R3 : 2 / Math.sqrt(3) : 1) / (tall / high(h))));
  list.forEach((r, k) => { const c = Math.floor(k / per), y = head + (k % per) * rowH, x = c * (colW + gapX) + lab, y0 = above ? y + 20 : y + (rowH - tall) / 2, n = r.cells.length, h = [1, 2, 3, 4].reduce((a, b) => shape(n, b) < shape(n, a) - .05 ? b : a); fill(r.cells, x, y0, bar, h, tall / high(h), s); Object.assign(r, { x0: x, x1: x + bar, y0, y1: y0 + tall, ya: y, yb: y + rowH, lab, col: c }); });
  return { rows: list, s, w: R.w, h: head + per * rowH, above, fs, head, kind: 'list', L, nums };
}
/* every job, sorted, in columns that hold a tenth (or a fifth) of them each */
function layAll(R, list) {
  const L = R.w > 700 ? 10 : 5, n = list.length, per = Math.ceil(n / L), head = 58, gapX = clamp(R.w / L * .13, 7, 16), colW = (R.w + gapX) / L, bar = colW - gapX, rowH = Math.max((R.h - head) / per, 4.4), s = rowH * .97 / high(1);
  let c = 0, k0 = 0; list.forEach((r, k) => { const q = Math.floor(k * L / n); if (q !== c) { c = q; k0 = k; } const y0 = head + (k - k0) * rowH, x = c * colW; fill(r.cells, x, y0, bar, 1, s); Object.assign(r, { x0: x, x1: x + bar, y0, y1: y0 + high(1) * s, ya: y0, yb: y0 + rowH, col: c }); });
  return { rows: list, s, w: R.w, h: head + per * rowH, head, kind: 'all', L };
}
/* the two groups of tasks we tried, and the three we did not */
const OURS = () => [{ t: 'No human effort needed', s: 'Over 40 hours saved', m: 'No mistake that matters', b: 'Fewer than 10 of 100 do better' }[BY], { t: 'Some human effort left', s: 'Up to 40 hours saved', m: 'Mistakes that matter', b: '10 or more of 100 do better' }[BY], `Computer work, ${noneYet()}`, 'Partly computer work', 'Not computer work'];
function rowsNow() {
  const order = (a, b) => GRP[a] - GRP[b] || (SRC === 'us' ? (SC[a] - SC[b]) * sign() || PART[b] - PART[a] : LISTED && SRC === 'used' ? LISTED[b] - LISTED[a] : 0) || a - b, make = (n, cells, more) => { cells = [...cells].sort(order); return { n, cells, c: counts(cells), ...more }; };
  const most = (a, b) => b.c.n[0] / b.c.all - a.c.n[0] / a.c.all || (b.c.n[1] - b.c.n[2]) / b.c.all - (a.c.n[1] - a.c.n[2]) / a.c.all || a.i - b.i;
  if (ROWS === 'all') return [make('All work', M.j.map((_, i) => i), { is: 'all', i: 0 })];
  if (ROWS === 'us' && SRC !== 'us') { const P = [[], [], [], [], []]; for (let i = 0; i < N; i++) P[LV[i] === 5 ? 0 : LV[i] ? 1 : 2 + M.k[i]].push(i); return OURS().map((n, k) => make(n, P[k], { is: 'us', i: k })).filter(r => r.cells.length); }
  if (ROWS === 'jobs') return JOB.map(j => make(j.t, j.cells, { is: 'job', i: j.i })).sort(most);
  if (selFam >= 0) return FAM[selFam].jobs.map(j => make(j.t, j.cells, { is: 'job', i: j.i })).sort(most);
  return FAM.map(f => make(f.s, f.jobs.flatMap(j => j.cells), { is: 'fam', i: f.i })).sort(most);
}
const layKey = R => [ROWS, ROWS === 'fam' ? selFam : '', SRC, WHO, USE, LEVEL, BY, jury(), ROT, R.l, R.t, Math.round(R.w), Math.round(R.h)].join('|');
/* send every hexagon from where it is now to its place in the current arrangement */
const eased = (go, h) => { const e = clamp(go * 1.8 - h * .8, 0, 1); return e * e * (3 - 2 * e); };
function arrange(ms) {
  const from = !SPOT.ready ? null : new Float32Array(N * 4); if (from) for (let i = 0; i < N; i++) { const o = i * 9, e = GO < 1 ? eased(GO, SPOT[o + 8]) : 1; for (let k = 0; k < 4; k++) from[i * 4 + k] = SPOT[o + k] + (SPOT[o + 4 + k] - SPOT[o + k]) * e; }
  const rnd = i => { const v = Math.sin(i * 12.9898) * 43758.5453; return v - Math.floor(v); };
  if (ARR === 'map') { LAY = null; for (let i = 0; i < N; i++) { X[i] = MX[i]; Y[i] = MY[i]; ZX[i] = ZY[i] = 1; DL[i] = .78 * clamp((PX[i] + 100) / 200, 0, 1) + .22 * rnd(i); } }
  else {
    const R = region(), list = rowsNow(); ZX.fill(0); ZY.fill(0); const L = ({ all: layBlock, jobs: layAll, us: layStrips }[ROWS] || (selFam >= 0 ? layList : layStrips))(R, list), s = L.s, cx = L.w / 2, cy = L.h / 2;
    list.forEach((r, k) => { r.cells.forEach((i, n) => { X[i] = (X[i] - cx) / s; Y[i] = (Y[i] - cy) / s; DL[i] = (L.kind === 'block' ? .76 * n / r.cells.length : L.kind === 'all' ? .62 * r.col / L.L + .16 * (k % 93) / 93 : .62 * k / list.length + .16 * n / r.cells.length) + .22 * rnd(i); }); for (const a of ['x0', 'x1']) r[a] = (r[a] - cx) / s; for (const a of ['y0', 'y1', 'ya', 'yb']) r[a] = (r[a] - cy) / s; });
    if (from) for (let i = 0; i < N; i++) if (!ZX[i]) { X[i] = from[i * 4]; Y[i] = from[i * 4 + 1]; DL[i] = .3 * rnd(i); } /* not in this chart: it shrinks away where it is */
    LAY = { ...L, R, key: layKey(R), box: [-cx / s, -cy / s, cx / s, cy / s] };
  }
  homing(); for (let i = 0; i < N; i++) { const o = i * 9, f = from ? i * 4 : -1; SPOT[o] = from ? from[f] : X[i]; SPOT[o + 1] = from ? from[f + 1] : Y[i]; SPOT[o + 2] = from ? from[f + 2] : ZX[i]; SPOT[o + 3] = from ? from[f + 3] : ZY[i]; SPOT[o + 4] = X[i]; SPOT[o + 5] = Y[i]; SPOT[o + 6] = ZX[i]; SPOT[o + 7] = ZY[i]; SPOT[o + 8] = DL[i]; }
  SPOT.ready = true; GO = still || !ms ? 1 : 0; goT = performance.now(); goMs = ms || 1; FREE = GO === 1 ? (LAY ? 1 : 0) : FREE; hover = -1; tip(); sendSpots(); dirty = true;
}
/* the first view of a chart, from the place it was laid out for */
function homing() { if (!LAY) return; const R = LAY.R, px = R.l + R.w / 2 - (W - padR + padL) / 2, py = R.t + LAY.h / 2 - (H - padB + padT) / 2; LAY.home = { x: -px / LAY.s, y: -py / LAY.s, s: LAY.s }; }
const homeView = () => LAY ? LAY.home : home, base = () => LAY ? LAY.s : fit, least = () => LAY ? Math.min(LAY.s, LAY.s * LAY.R.h / LAY.h) * .85 : fit * .8;
/* lay the chart out again if anything it depends on has changed */
function settle(ms) { if (ARR === 'map') { if (LAY || !SPOT.ready) { arrange(ms); return true; } return false; } if (LAY?.key === layKey(region())) { homing(); return false; } arrange(ms); return true; }
function moving(t) {
  if (GO >= 1) return false; GO = clamp((t - goT) / goMs, 0, 1); FREE = LAY ? Math.max(FREE, clamp(GO / .12, 0, 1)) : Math.min(FREE, 1 - clamp((GO - .86) / .14, 0, 1)); if (GO === 1) FREE = LAY ? 1 : 0; return true;
}
const veil = () => LAY ? clamp((GO - .5) / .35, 0, 1) : 1 - FREE; /* words come in when the hexagons have nearly landed */

/* ---------- pointing ---------- */
const rowAt = (px, py) => { const x = wx(px), y = wy(py), m = 3 / cam.s, tight = LAY.above || LAY.kind === 'all' || LAY.kind === 'block'; return LAY.rows.find(r => y >= r.ya && y < r.yb && x <= r.x1 + (tight ? m : 190 / LAY.s) && x >= r.x0 - (tight ? m : (r.lab || 170) / LAY.s)); };
function cellIn(px, py) {
  const r = rowAt(px, py); if (!r) return -1; const x = wx(px), y = wy(py), m = 4 / cam.s; if (x < r.x0 - m || x > r.x1 + m || y < r.y0 - m || y > r.y1 + m) return -1;
  let best = -1, d = 1e9; for (const i of r.cells) { const a = (X[i] - x) / ZX[i], b = (Y[i] - y) / ZY[i], q = a * a + b * b; if (q < d) { d = q; best = i; } } return best;
}
const size = i => cam.s * Math.min(ZX[i], ZY[i]);
function clickRow(px, py) {
  const r = rowAt(px, py), i = cellIn(px, py); if (!r) { if (selJob >= 0 || selFam >= 0) go(selJob >= 0 && ROWS === 'fam' ? 'family-' + FAM[JOB[selJob].f].c : ''); return; }
  if (i >= 0 && (size(i) >= 42 || (r.is === 'job' && selJob === r.i))) return go(taskAt(i)); if (r.is === 'job') return go('job-' + slug(JOB[r.i])); if (r.is === 'fam') return go('family-' + FAM[r.i].c);
  if (i >= 0) { const s = Math.min(cam.s * 3.2, 46 / Math.min(ZX[i], ZY[i])); fly({ x: X[i], y: Y[i], s: Math.max(s, cam.s) }); }
}
/* of the time that the partly tasks among these take, how much is computer work */
const partOf = cells => { let t = 0, n = 0; for (const i of cells) if (PART[i]) { t += PART[i]; n++; } return n ? Math.round(t / n) : 0; };
/* the main shares in a sentence */
const shareText = c => { const p = k => pc(c.n[k] / c.all), n = fmt(c.all); return { us: () => `${p(0)} of ${n} tasks are computer work, ${p(1)} partly, ${p(2)} not.`, pred: () => `${p(0)} of ${n} tasks were expected to take half the time or less with a language model.`, used: () => `${p(0)} of ${n} tasks are listed among the uses of Claude.` }[SRC](); };
function tipRow(px, py) {
  const r = rowAt(px, py), i = hover; if (!r) return ''; const t = i >= 0 ? TI[i] || SEARCH?.tasks[M.id[i]] || '' : '', j = i >= 0 ? JOB[M.j[i]] : null;
  return `<b>${esc(r.n)}</b><span>${shareText(r.c)}</span>${i >= 0 ? `<br><span class="here">${r.is === 'job' ? '' : esc(j.t) + ': '}${esc(t)}</span><span>${esc(known(i))}.</span>` : ''}`;
}

/* ---------- words on the chart ---------- */
function drawRows() {
  const c = cx2, s = cam.s, L = LAY, near = s < L.s * 1.3, haloCol = C.dark ? C.sea : C['sea']; c.setTransform(DPR, 0, 0, DPR, 0, 0); c.clearRect(0, 0, W, H); c.lineJoin = 'round'; c.textBaseline = 'middle'; c.globalAlpha = 1;
  const x0 = wx(-20), x1 = wx(W + 20), y0 = wy(-20), y1 = wy(H + 20), seen = L.rows.filter(r => r.yb > y0 && r.ya < y1 && r.x1 > x0 - 300 / s && r.x0 < x1 + 200 / s), B = BIG(), edge = W < 821 ? 12 : 336;
  const say = (t, x, y, font, color, align = 'left', h = 0) => { c.font = font; c.textAlign = align; c.fillStyle = color; if (h) { c.strokeStyle = haloCol; halo(t, x, y, h); } else c.fillText(t, x, y); };
  /* inside the hexagons */
  c.textAlign = 'center'; for (const r of seen) if (r.cells.length && s * Math.min(ZX[r.cells[0]], ZY[r.cells[0]]) >= 30) for (const i of r.cells) if (X[i] > x0 - 1 && X[i] < x1 + 1 && Y[i] > y0 - 1 && Y[i] < y1 + 1) inHex(i, size(i), selJob >= 0 && M.j[i] !== selJob);
  c.globalAlpha = 1;
  /* quarters */
  const cols = new Map(); for (const r of L.rows) { const k = r.col || 0, q = cols.get(k); if (q) { q.y1 = r.y1; q.last = r; } else cols.set(k, { x0: r.x0, x1: r.x1, y0: r.y0, y1: r.y1, first: r, last: r }); }
  if (L.kind !== 'block') for (const q of cols.values()) {
    const top = sy(q.y0), a = sx(q.x0), b = sx(q.x1); if (b < 0 || a > W) continue;
    for (const p of L.kind === 'all' ? [.5] : [0, .25, .5, .75, 1]) { const x = a + (b - a) * p; c.strokeStyle = C.ink; c.globalAlpha = p === .5 ? .32 : .16; c.lineWidth = 1; c.beginPath(); c.moveTo(Math.round(x) + .5, top - (L.kind === 'all' ? 2 : 5)); c.lineTo(Math.round(x) + .5, sy(q.y1) + 3); c.stroke(); c.globalAlpha = 1; if (L.kind !== 'all' && (b - a > 300 || p === 0 || p === 1 || (p === .5 && b - a > 130))) say(p * 100 + '%', x, top - 13 - (L.above ? 18 : 0), `400 13px ${C.body}`, C['ink-2'], p === 0 ? 'left' : p === 1 ? 'right' : 'center'); }
  }
  if (L.kind === 'block') {
    const r = L.rows[0], wd = (r.x1 - r.x0) * s, top = sy(r.y0), big = L.above ? 30 : 46, f = `700 ${L.above ? 14 : 17}px ${C.body}`, g = `400 ${L.above ? 13.5 : 15.5}px ${C.body}`, lh = L.above ? 15 : 18; let at = 0; c.globalAlpha = clamp((1.7 - s / L.s) / .4, 0, 1);
    if (c.globalAlpha) B.forEach((b, k) => {
      const v = r.c.n[k] / r.c.all, a = sx(r.x0) + wd * at, w = wd * v; at += v; if (w < 46) return; c.fillStyle = C.ink; c.fillRect(Math.round(a) + 1, top - 7, w - (k < B.length - 1 ? 5 : 2), 1.5);
      const t = [...wrap(w < 90 ? b.t || b.s : b.n, f, w - 4, 2)], one = `${fmt(r.c.n[k])} tasks`, more = SRC !== 'us' ? '' : k === 1 && partOf(r.cells) ? `${one}, computer part ${partOf(r.cells)}%` : k === 0 && freeIn(r) ? `${one}, ${freeIn(r)}` : '', sub = t.length > 1 ? '' : more && wide(more, g) < w - 4 ? more : wide(one, g) < w - 4 ? one : ''; let y = top - 18; if (sub) { say(sub, a, y, g, C['ink-2']); y -= lh; } for (const l of t.reverse()) { say(l, a, y, f, C.ink); y -= lh; } say(pc(v), a - 1, y - big * .3, `800 ${big}px ${C.display}`, C.ink);
    }); c.globalAlpha = 1;
  } else if (L.kind === 'all') {
    const z = L.L === 10 ? 14.5 : 13.5, last = [...cols.values()]; last.forEach(q => { const p = r => Math.round(100 * r.c.n[0] / r.c.all), a = p(q.first), b = p(q.last); say(a === b ? a + '%' : `${a}–${b}%`, sx(q.x0), sy(q.y0) - 14, `700 ${z}px ${C.body}`, C.ink); });
    if (near) { const f = `400 ${L.L === 10 ? 15 : 13.5}px ${C.body}`, t = `Each line is a job, each column a ${L.L === 10 ? 'tenth' : 'fifth'} of the ${fmt(L.rows.length)} jobs. ${{ us: 'Above it, how much of the job is computer work.', pred: 'Above it, the share of tasks a language model was expected to speed up.', used: 'Above it, the share of tasks seen in use.' }[SRC]}`, w = wrap(t, f, (L.box[2] - L.box[0]) * s, 2); w.forEach((l, k) => say(l, sx(L.box[0]), sy(L.box[1]) + 9 + k * 16 - (w.length > 1 ? 6 : 0), f, C['ink-2'])); }
    const rp = (L.rows[0].yb - L.rows[0].ya) * s; if (rp >= 12.5) for (const r of seen) { const z2 = clamp(rp * .74, 11.5, 16), f = `700 ${z2}px ${C.body}`, t = cut(r.n, f, Math.max(90, (r.x1 - r.x0) * s - 8)); c.globalAlpha = selJob >= 0 && r.i !== selJob ? .5 : 1; say(t, sx(r.x1) - 4, sy((r.y0 + r.y1) / 2) + .5, f, C.ink, 'right', 3.6); c.globalAlpha = 1; }
  } else {
    const T = L.total ||= counts(L.rows.flatMap(r => r.cells)), f = `700 ${L.fs}px ${C.body}`, g = `500 ${L.fs - .5}px ${C.body}`, b0 = sx(L.rows[0].x0), yh = sy(L.box[1]) + 11, numX = k => sx(L.rows[0].x1) + (NUM * (k + 1) + 8);
    if (near) { /* the main groups and their shares, above the first row */
      const big = L.above ? 14 : 16, gap = L.above ? 12 : 22, name = (b, k, short) => `${short ? b.s : b.n} ${pc(T.n[k] / T.all)}`, room = sx(L.box[2]) + 4 - b0, long = B.reduce((a, b, k) => a + wide(name(b, k, 0), `700 ${big}px ${C.body}`) + 19 + gap, -gap);
      let x = b0; B.forEach((b, k) => { const t = name(b, k, L.above || long > room), w = wide(t, `700 ${big}px ${C.body}`); swatch(c, x + 7, yh, C[b.c], C[b.c2]); say(t, x + 19, yh + .5, `700 ${big}px ${C.body}`, C.ink); x += w + 19 + gap; });
    }
    const all3 = !L.above && (L.kind === 'strips' || (L.L === 1 && L.nums > 60));
    if (near && all3) B.forEach((b, k) => say(b.s, numX(k), sy(L.rows[0].y0) - 13, `400 13px ${C.body}`, C['ink-2'], 'right'));
    for (const r of seen) {
      const dim = selJob >= 0 && !(r.is === 'job' && r.i === selJob), xl = sx(r.x0), xr = sx(r.x1), ym = sy((r.y0 + r.y1) / 2) + .5, hot = hover >= 0 && r.cells.includes(hover), col = r.is === 'job' && r.i === selJob ? C.mark : C.ink; c.globalAlpha = dim && !hot ? .55 : 1;
      if (L.above) { const x = Math.max(xl, edge), n = B.slice(0, 3).map((b, k) => pc(r.c.n[k] / r.c.all)).join('  '), yl = sy(r.y0) - 10; const w = wide(n, g); say(n, Math.max(xr, x + 60), yl, g, C['ink-2'], 'right'); say(cut(r.n, f, Math.max(60, Math.min(xr, W - 12) - x - w - 12)), x, yl, f, col); }
      else if (near) {
        const room = r.lab ? r.lab - 12 : 400, two = r.lab && (r.yb - r.ya) * s > L.fs * 2.2, t = !r.lab ? [r.n] : two ? wrap(r.n, f, room, 2) : [cut(r.n, f, room)]; t.forEach((l, k) => say(l, xl - 11, ym + (k - (t.length - 1) / 2) * L.fs * 1.05, f, col, 'right'));
        if (all3) B.forEach((b, k) => say(pc(r.c.n[k] / r.c.all), xr + NUM * (k + 1) + 8, ym, k ? g : f, k ? C['ink-2'] : C.ink, 'right')); else say(pc(r.c.n[0] / r.c.all), xr + 42, ym, f, C.ink, 'right');
      } else { c.font = f; const w = c.measureText(r.n).width, x = Math.max(xl, edge), y = clamp(sy(r.y0) - 18, 96, Math.max(96, sy(r.y1) - 18)); if (sy(r.y1) > 70) { c.fillStyle = C['plate-solid']; c.beginPath(); c.roundRect(x, y - 12, w + 20, 26, 6); c.fill(); say(r.n, x + 10, y + 1.5, f, col); } }
      c.globalAlpha = 1;
    }
  }
  /* what is pointed at or chosen */
  const ring = (i, col, w) => { const a = s / Math.sqrt(3); c.beginPath(); for (let k = 0; k < 6; k++) { const t = Math.PI * (1 / 6 + k / 3 + ROT / 2); c.lineTo(sx(X[i]) + a * ZX[i] * Math.cos(t), sy(Y[i]) + a * ZY[i] * Math.sin(t)); } c.closePath(); c.strokeStyle = col; c.lineWidth = w; c.stroke(); };
  const frame_ = (r, col, w) => { c.strokeStyle = col; c.lineWidth = w; c.beginPath(); c.roundRect(sx(r.x0) - 3, sy(r.y0) - 2, (r.x1 - r.x0) * s + 6, (r.y1 - r.y0) * s + 4, 4); c.stroke(); };
  if (hover >= 0) { const r = L.rows.find(r => r.cells.includes(hover)); if (r?.is === 'job') { if (r.i !== selJob) frame_(r, C.ink, 1.6); } else for (const i of JOB[M.j[hover]].cells) if (ZX[i]) ring(i, C.ink, 1.1); ring(hover, C.ink, 2.4); }
  if (selJob >= 0) { const r = L.rows.find(r => r.is === 'job' && r.i === selJob); if (r) frame_(r, C.mark, 2.4); else for (const i of JOB[selJob].cells) if (ZX[i]) ring(i, C.mark, 1.6); }
  if (selCell >= 0 && ZX[selCell]) ring(selCell, C.mark, 4);
}
function swatch(c, x, y, col, half) { c.fillStyle = C.ink; c.globalAlpha = .28; c.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI * (1 / 6 + k / 3); c.lineTo(x + 7.8 * Math.cos(a), y + 7.8 * Math.sin(a)); } c.fill(); c.globalAlpha = 1; c.fillStyle = col; c.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI * (1 / 6 + k / 3); c.lineTo(x + 6.8 * Math.cos(a), y + 6.8 * Math.sin(a)); } c.fill(); if (half) { c.save(); c.clip(); c.fillStyle = half; c.fillRect(x, y - 8, 8, 16); c.restore(); } }
/* the same without WebGL */
function flatRows() {
  const c = flat, s = cam.s, r = s / Math.sqrt(3), P = colors(SHOWN, 1), hexes = new Map(); c.setTransform(DPR, 0, 0, DPR, 0, 0); c.fillStyle = C.sea; c.fillRect(0, 0, W, H);
  for (let i = 0; i < N; i++) if (ZX[i]) { let k = CODE[i]; if (k > 2 && !show[k - 2]) k = 2; if (k === 1) k += 16 * TINT[i]; if (selJob >= 0 && M.j[i] !== selJob) k += 8; (hexes.get(k) || hexes.set(k, []).get(k)).push(i); }
  for (const [k, l] of hexes) { c.globalAlpha = k & 8 ? .35 : 1; const q = k % 8, n = k >> 4, at = v => n ? P[v] + (P[6 + v] - P[v]) * (.1 + .1 * n) : P[q * 3 + v]; c.fillStyle = `rgb(${[0, 1, 2].map(v => Math.round(at(v) * 255)).join(' ')})`; c.beginPath(); for (const i of l) { const x = sx(X[i]), y = sy(Y[i]); for (let n = 0; n < 6; n++) { const a = Math.PI * (1 / 6 + n / 3 + ROT / 2), px = x + r * .93 * ZX[i] * Math.cos(a), py = y + r * .93 * ZY[i] * Math.sin(a); n ? c.lineTo(px, py) : c.moveTo(px, py); } } c.fill(); } c.globalAlpha = 1;
}

/* ---------- key ---------- */
const CREDIT = {
  pred: { h: 'Expected to take half the time?', p: () => `${WHO === 'h' ? 'People' : 'GPT-4'} read each task in 2023 and said whether a language model could at least halve the time it takes, alone or with software built on it. These were two answers in the study. They are one here, because today’s models can use tools. A prediction, not a test.`, a: ['Eloundou, Manning, Mishkin and Rock, 2024', 'https://arxiv.org/abs/2303.10130'] },
  used: { h: () => USE === 'n' ? 'How often people use Claude for it' : 'How often it worked, in Claude’s own view', p: () => USE === 'n' ? 'Two million sampled conversations from 5 to 12 February 2026, half of them through the API. Tasks with fewer than 15 are not listed. Use is no proof of good work.' : 'The share of those conversations in which Claude itself judged that the task was done.', a: ['Anthropic Economic Index, March 2026', 'https://www.anthropic.com/research/economic-index-march-2026-report'] } };
/* on a phone the key is folded: one line says what the colors show, a button opens the switches, a touch on the map folds them again */
const nowLine = t => `<p class="now"><span>${t}</span><button type="button" class="opts" aria-expanded="${$('#legend').classList.contains('open')}"><span class="o">Change</span><span class="c">Done</span></button></p>`;
const ownLine = () => jury() ? 'Everyday work, judged by AIs from other companies' : `${LEVEL === 'h' ? 'Demanding' : 'Everyday'} work, ${{ t: 'time left', s: 'time saved', m: 'mistakes', b: 'against professionals' }[BY]}`;
const fold = on => { $('#legend').classList.toggle('open', on); $('#legend .opts')?.setAttribute('aria-expanded', on); };
const keyTop = () => { const el = $('#legend'), on = el.classList.contains('open'); if (on) el.classList.remove('open'); const t = el.getBoundingClientRect().top; if (on) el.classList.add('open'); return t; };
document.addEventListener('pointerdown', e => { if (e.target.id === 'ink') fold(false); });
const brief_ = t => innerWidth < 560 ? t.replace(/minutes/g, 'min').replace('2 hours', '2 h').replace(' by them', '') : t;
const keyRow = (g, n, can, all) => can ? `<button type="button" data-l="${g.k - 2}" aria-pressed="${!!show[g.k - 2]}" style="--c:var(--${g.c})"><i class="hex"></i><span>${brief_(g.n)}</span><span class="n">${n}</span>${all ? `<span class="n all">${all}</span>` : ''}</button>` : `<div style="--c:var(--${g.c})"><i class="hex ring"></i><span>${brief_(g.n)}</span><span class="n">${n}</span></div>`;
/* the plate for the rows, and for the map when another study colors it */
function plate() {
  const shares = ARR === 'shares', F = selFam >= 0 ? FAM[selFam] : null, A = scope(F ? F.jobs : JOB), G = groups(), B = BIG(), cr = CREDIT[SRC], tried = SRC === 'us' ? A.g.slice(0, 5).reduce((a, b) => a + b, 0) : 0, head = typeof cr?.h === 'function' ? cr.h() : cr?.h;
  const hex = b => b.c2 ? `linear-gradient(90deg,var(--${b.c}) 50%,var(--${b.c2}) 50%)` : `var(--${b.c})`, ws = A.w.map(pc), split = [['all', 'All work'], ['fam', 'Families'], ['jobs', 'Jobs'], ...(SRC === 'us' ? [] : [['us', 'Our test']])];
  const table = `<table class="count"><thead><tr><th class="of">${F ? esc(F.s) : 'All work'}</th><th scope="col">of tasks</th><th scope="col">of jobs, at least one</th><th scope="col">of jobs, half or more</th></tr></thead><tbody>${B.map((b, k) => `<tr><th scope="row"><i class="hex" style="--c:${hex(b)}"></i>${b.t || b.n}</th><td><b>${pc(A.t[k])}</b></td><td>${pc(A.any[k])}</td><td>${pc(A.half[k])}</td></tr>`).join('')}</tbody></table>${A.w[0] == null ? '' : `<p class="ref by2 ppl">Weighted by workers: ${ws.length > 2 ? `${ws[0]}, ${ws[1]} and ${ws[2]}` : `${ws[0]} and ${ws[1]}`} of tasks.</p>`}`;
  const half = SRC === 'us' ? partOf(F ? F.jobs.flatMap(j => j.cells) : M.k.keys()) : 0, note = half ? `<p class="ref by2">About ${half}% of the time in the partly group is computer work, AI coders estimate. <span class="dk">Darker hexagons have more of it. </span>Counting that part too, computer work adds up to ${pc(A.t[0] + A.t[1] * half / 100)}.</p>` : '';
  /* of the tasks tried, and of all tasks if the rest of the computer tasks turn out like them */
  const two = shares && tried >= 10, of = k => jury() ? F ? F.lv[5 - k] / tried : SECOND.sum.lvl.bands[5 - k] / 100 : A.g[k] / tried, whole = jury() && !F, about = whole ? `judged by AIs from other companies, in the ${fmt(SECOND.sum.lvl.n)} tasks tried (estimated from ${fmt(tried)})` : jury() ? `in the ${plural(tried, 'task')} judged by AIs from other companies` : `in the ${fmt(tried)} tasks tried`; /* whole: an estimate for all the tasks tried */
  const keys = SRC === 'us' ? '' : G.map((g, k) => A.g[k] && !(shares && (SRC === 'pred' || g.big)) ? keyRow(g, pc(A.g[k] / A.all), g.k > 2) : '').join('');
  return `${nowLine(SRC === 'us' ? ownLine() : head.replace(' for it', ''))}${OTH ? `<div class="by1"><p class="lab">Color by</p>${pick('src', SWITCH, SRC)}</div>` : ''}${shares ? `<div class="by1"><p class="lab">Group by</p>${pick('rows', split, ROWS)}</div>` : ''}${SRC === 'us' ? '' : `<h2>${head}</h2>${SRC === 'pred' ? pick('who', [['h', 'People’s labels'], ['g', 'GPT-4’s labels']], WHO) : pick('use', [['n', 'How often'], ['y', 'How well']], USE)}`}
  ${shares ? table + note : ''}${SRC === 'us' ? `<div class="res">${levels()}${pick('by', WAYS, BY)}<h2>${WAY[BY].h}${two ? '' : `<small>${!tried ? 'nothing tried yet' : about}</small>`}</h2>${two ? `<p class="cols"><small>${about}, and in all${A.g[5] && !FULL && !whole ? ' if the rest turn out alike' : ''}</small><span>${jury() && !whole ? 'judged' : 'tried'}</span><span>all</span></p>` : ''}<div class="key${two ? ' two' : ''}">${G.slice(0, 5).map((g, k) => keyRow(g, tried ? small(of(k)) : '', 1, two ? pc(A.t[0] * of(k)) : '')).join('')}${A.g[5] ? keyRow(G[5], fmt(A.g[5])) : ''}</div>${secondLine()}</div>` : `${keys ? `<div class="key">${keys}</div>` : ''}<p class="ref">${cr.p()} <a href="${cr.a[1]}" target="_blank" rel="noopener">${cr.a[0]}</a></p>`}`;
}
/* the share of a row's computer tasks that need no human effort, or the hours saved, as far as they were tried */
function freeIn(r) {
  if (!/[ts]/.test(BY) || r.is !== 'all') return ''; const L = Object.values(RES[LEVEL] || {}), n = L.length; if (n < 200) return ''; const part = n > r.c.n[0] * .98 ? '' : going() ? ' so far' : ' of those tried';
  return BY === 's' ? `about ${hours(mean(L.map(VAL.s)))} saved on each${part}` : 'no human effort in ' + (jury() ? 'about ' + pc(SECOND.sum.lvl.none / 100) : pc(L.filter(x => !x[8]).length / n) + part);
}
/* what an AI can do with no human effort needed, as a share of all tasks, if the computer tasks not tried yet turn out like the others; or in how many jobs. Left out where there is no room for it */
function freeOfAll(computer) {
  const L = Object.values(RES[LEVEL] || {}), n = L.length, total = sum(FAM.map(f => f.n[0])), hard = LEVEL === 'h', done = n > total * .98; if (n < 200) return '';
  if (ROWS === 'jobs') {
    const J = hard && !done ? JOB.filter(j => j.g) : JOB, k = J.map(j => j.cells.filter(i => RES[LEVEL][M.id[i]]?.[8] === 0).length / j.cells.length), f = t => pc(k.filter(t).length / k.length);
    return `<span class="spare"> On invented ${hard ? 'demanding ' : ''}assignments, an AI has done at least one task with no human effort needed in <b>${f(v => v > 0)}</b> of ${hard && !done ? `the ${fmt(J.length)} jobs tried` : 'all jobs'}${done ? `, and half of the tasks or more in <b>${f(v => v >= .5)}</b>` : going() ? ' so far' : ''}, say copies of itself.</span>`;
  }
  const own = pc(computer * L.filter(r => !r[8]).length / n), theirs = hard ? SECOND?.sum.hard?.none : SECOND?.sum.lvl.none, them = theirs === undefined ? '' : pc(computer * theirs / 100), can = (v, did) => `${did ? 'On' : 'Judging by'} invented ${hard ? 'demanding ' : ''}assignments, an AI ${did ? 'did' : 'could do about'} <b>${v}</b> of all tasks with no human effort needed, say`;
  /* the judges from other companies saw only some of the tasks, so theirs stays an estimate for all of them */
  return `<span class="spare"> ${jury() ? `${can(them)} AIs from other companies.<span class="last"> Copies of itself say <b>${own}</b>.</span>` : `${can(own, done)} copies of itself.${them ? `<span class="last"> AIs from other companies${done && !hard ? `, judging ${fmt(SECOND.sum.n)} tasks,` : ''} say <b>${them}</b>.</span>` : ''}`}</span>`;
}
/* in a low window the key reaches up to the headline. In the rows the headline then leaves out its last sentence, or the last two. On the map the key leaves out its longer texts and the headline gets shorter, one step after the other, until both have room */
const STEPS = ['k1', 'k2', 'kh', 'k3', 'k4', 'k5'];
function squeeze() {
  const c = document.body.classList, hits = () => $('#title').getBoundingClientRect().bottom > $('#legend').getBoundingClientRect().top - 5; c.remove('tight', 'tighter', ...STEPS);
  if (W > 820) for (const k of ARR === 'shares' ? ['tight', 'tighter'] : SRC === 'us' ? STEPS : []) { if (!hits()) break; c.add(k); }
  fade();
}
/* a key with more below its edge fades out there */
const fade = () => { const l = $('#legend'); l.classList.toggle('cut', l.scrollHeight - l.clientHeight - l.scrollTop > 6); };
function sharesLede() {
  const A = scope(JOB), all = `the ${fmt(N)} tasks that make up American jobs`, n = LISTED ? OTH?.u[0].length : 0, p = (v, t) => `<b>${pc(v)}</b> ${t}`;
  if (SRC === 'pred') return `In 2023, ${WHO === 'h' ? 'people' : 'GPT-4'} expected a language model to at least halve the time for ${p(A.t[0], `of ${all}`)}, alone or with software built on it.`;
  if (SRC === 'used') return `${p(A.t[0], `of ${all} turned up in a sample of two million conversations with Claude`)}. ${p(A.any[0], 'of jobs have at least one such task')}.`;
  return ROWS === 'jobs' ? `In ${p(A.any[0], `of ${fmt(JOB.length)} jobs, at least one task needs only a computer`)}. In ${p(A.half[0], 'it is half of the tasks or more')}.${freeOfAll()}` : `${p(A.t[0], `of ${all} need only a computer`)}, ${p(A.t[1], 'are partly computer work')} and ${p(A.t[2], 'are not')}.${freeOfAll(A.t[0])}`;
}
/* the switches for color and arrangement */
function setSource(o) {
  const was = [SRC, WHO, USE, JB].join(), rows = ROWS; if (o.src) JB = 'us'; SRC = o.src ?? SRC; WHO = o.who ?? WHO; USE = o.use ?? USE; ROWS = o.rows ?? ROWS; if (SRC === 'us' && ROWS === 'us') ROWS = 'fam'; show = [0, 1, 1, 1, 1, 1];
  if (o.rows && (selFam >= 0 || selJob >= 0)) return go(''); /* another arrangement starts with all of it */
  if ([SRC, WHO, USE, JB].join() !== was) recolor(); else if (ROWS !== rows) { legend(); lede(); crumbKey = '?'; } else return; readdress(); if (ARR === 'shares' && settle(1300)) fly(LAY.home, 1100);
}
document.addEventListener('click', e => { const b = e.target.closest('#legend [data-src],#legend [data-rows],#legend [data-who],#legend [data-use]'); if (b) setSource(b.dataset); });

/* ---------- what the other studies say, for the panels ---------- */
function otherTask(i) {
  if (!OTH) return ''; const h = OTH.h[i], g = OTH.g[i], f = OTH.f[JOB[M.j[i]].f], say = { 1: 'yes', 2: 'yes', 0: 'no' };
  const pred = h === '-' && g === '-' ? '' : `<div><dt>Could AI halve the time?</dt><dd>${say[h] === say[g] ? `${sentence(say[h])}, said people and GPT-4 in 2023.` : `${sentence(say[h] || 'no label')}, said people in 2023. ${sentence(say[g] || 'no label')}, said GPT-4.`}</dd></div>`;
  return `<h3>What other studies say about this task</h3><dl class="other">${pred}<div><dt>Do people use Claude for it?</dt><dd>${LISTED[i] ? `Yes, in ${fmt(LISTED[i])} of two million sampled conversations in February 2026.${GOOD[i] >= 0 ? ` Claude judged ${GOOD[i]}% of them successful.` : ''}` : 'Too rarely to be listed, which takes 15 conversations in a sample of a million.'}</dd></div><div><dt>Do workers find AI’s answers usable?</dt><dd>${rated(f)}</dd></div></dl>${sources}`;
}
const rated = f => `In this job family, people with experience in the job rated ${Math.round(f[0])}% of the answers of 41 AI models to text tasks useful as they are.`;
const sources = '<p class="quiet src">Sources: <a href="https://arxiv.org/abs/2303.10130" target="_blank" rel="noopener">Eloundou and others, 2024</a>; <a href="https://www.anthropic.com/research/economic-index-march-2026-report" target="_blank" rel="noopener">Anthropic Economic Index, March 2026</a>; <a href="https://arxiv.org/abs/2604.01363" target="_blank" rel="noopener">Mertens and others, 2026</a>.</p>';
function otherJobs(cells, fam) {
  if (!OTH) return ''; let a = 0, u = 0; for (const i of cells) { a += hoped('h', i); u += LISTED[i] > 0; } const n = cells.length, f = OTH.f[fam], of = v => n > 60 ? pc(v / n) + ' of its tasks' : `${v} of its ${n} tasks`;
  return `<h3>What other studies say</h3><dl class="other"><div><dt>Could AI halve the time?</dt><dd>In 2023, people expected it for ${of(a)}, with a language model alone or with software built on one.</dd></div><div><dt>Do people use Claude for it?</dt><dd>${sentence(of(u))} turned up in two million sampled conversations in February 2026.</dd></div><div><dt>Do workers find AI’s answers usable?</dt><dd>${rated(f)}</dd></div></dl>${sources}`;
}

/* ---------- tasks that are partly computer work: what the computer part is ---------- */
/* data/parts.json: for these tasks, in the order of the map, the two parts in words */
const loadParts = () => PARTS ? Promise.resolve(PARTS) : (loadParts.p ||= getJSON('data/parts.json').then(d => { PARTS = new Map(); let k = 0; for (let i = 0; i < N; i++) if (M.k[i] === 1) PARTS.set(i, d[k++]); return PARTS; }).catch(() => { loadParts.p = null; return null; }));
const partRow = i => PART[i] && PARTS?.get(i) ? `About ${PART[i]}% at a computer: ${esc(PARTS.get(i)[0])}` : '';
function partBox(i) {
  const p = PARTS?.get(i); if (!PART[i] || !p) return '';
  return `<div class="part"><p class="big"><b>About ${PART[i]}%</b> of the time is computer work</p><div class="cutbar" aria-hidden="true"><i style="width:${PART[i]}%"></i></div><dl><div><dt>At a computer</dt><dd>${sentence(esc(p[0]))}</dd></div><div><dt>Not at a computer</dt><dd>${sentence(esc(p[1]))}</dd></div></dl><p class="quiet">Three AI coders split the task, each alone. The middle share counts.</p></div>`;
}
