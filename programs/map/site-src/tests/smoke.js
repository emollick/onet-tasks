// usage: node smoke.js <port> — walk through every view on a desktop and a phone size and report any page error or missing file
const { chromium } = require('playwright');
(async () => {
  const port = process.argv[2]; const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] }); let bad = 0;
  for (const [w, h] of [[1280, 800], [390, 844]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1, isMobile: w < 821, hasTouch: w < 821 });
    p.on('pageerror', e => { bad++; console.log(w, 'PAGEERROR', e.message.slice(0, 400)); }); p.on('requestfailed', r => { if (!/ERR_ABORTED/.test(r.failure()?.errorText)) { bad++; console.log(w, 'FAILED', r.url(), r.failure()?.errorText); } }); p.on('response', r => { if (r.status() >= 400 && !/favicon/.test(r.url())) { bad++; console.log(w, r.status(), r.url()); } });
    await p.goto(`http://127.0.0.1:${port}/index.html`, { waitUntil: 'load' }); await p.waitForTimeout(2500);
    const all = process.argv[3] === 'all' && w > 820; const ids = await p.evaluate(all => { const o = []; for (const [k, t] of [['e', ''], ['h', '-demanding']]) { const l = Object.keys(RES[k] || {}); if (l.length) o.push(...(all ? l : [l[0], l[Math.floor(l.length / 2)], l.at(-1)]).map(i => i + t)); } return o; }, all);
    for (const by of await p.evaluate(() => WAYS.map(w => w[0]))) { await p.evaluate(b => choose(LEVEL, b), by); for (const x of ['findings', 'jobs', 'about', ...(by === 't' ? ids.map(i => 'task-' + i) : ids.slice(0, 2).map(i => 'task-' + i)), 'job-17-2051-00', 'job-27-1024-00', 'family-29', 'task-1', '']) { await p.evaluate(h => { location.hash = h; }, x); await p.waitForTimeout(all && x.startsWith('task') ? 160 : 1200);
      const t = await p.evaluate(() => { const s = document.querySelector('#panel').hidden ? document.querySelector('#sheet').innerText : document.querySelector('#panel').innerText; return (s.match(/.{0,40}\b(undefined|NaN|null|\[object)\b.{0,40}/) || [])[0]; }); if (t && !/null (hypothesis|result|value|model)|undefined (slope|term)/.test(t)) { bad++; console.log(w, x, 'TEXT', t); } } }
    await p.evaluate(() => { location.hash = ''; }); await p.waitForTimeout(500); for (let k = 0; k < 14; k++) { await p.evaluate(k => { k ? document.querySelector('#tour .next')?.click() : startTour(); }, k); await p.waitForTimeout(700); }
    console.log(w, 'tasks', await p.evaluate(() => Object.keys(RES.e).length + '+' + Object.keys(RES.h || {}).length), 'views', await p.evaluate(() => [...document.querySelectorAll('#views button')].map(b => b.dataset.view).join(' '))); await p.close();
  }
  console.log(bad ? bad + ' problems' : 'no problems'); await b.close();
})();
