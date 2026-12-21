// signs that nobody can read: what the pages show instead. usage: node legible.js <port> [all]     all: every task whose texts hold such signs (list from ctrl_list.json), and no sign may be left in what the page shows
const { chromium } = require('playwright'), fs = require('fs'); const port = process.argv[2], all = process.argv[3];
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' }); let bad = 0; p.on('pageerror', e => { bad++; console.log('PAGEERROR', e.message.slice(0, 300)); });
  await p.goto(`http://127.0.0.1:${port}/index.html`, { waitUntil: 'load' }); await p.waitForFunction(() => typeof RES !== 'undefined' && RES, null, { timeout: 20000 });
  const list = all ? JSON.parse(fs.readFileSync(__dirname + '/ctrl_list.json')) : ['task-1013', 'task-19755', 'task-1700', 'task-22567', 'task-3468', 'task-22568-demanding+team', 'task-22554-demanding+team', 'task-22562-demanding+team', 'task-3226-demanding']; let files = 0, kept = 0;
  for (const h of list) {
    await p.evaluate(h => { location.hash = h; }, h); const [, id, d] = /^task-(\d+)(-demanding)?/.exec(h); try { await p.waitForFunction(([id, k]) => M.id[selCell] === +id && LEVEL === k && document.querySelector('#panel #ft, #panel #fv'), [id, d ? 'h' : 'e'], { timeout: 9000 }); } catch { bad++; console.log('no page', h); continue; } await p.waitForTimeout(150);
    const r = await p.evaluate(async () => { const o = [], see = w => o.push([w, document.querySelector('#panel-body').textContent]); see('page'); for (const bar of ['#ft', '#it']) for (const x of document.querySelectorAll(`${bar} button`)) { x.click(); await new Promise(r => setTimeout(r, 30)); o.push([bar + ' ' + x.textContent, document.querySelector(bar === '#ft' ? '#fv' : '#iv').textContent]); } o.push(['empty', [...document.querySelectorAll('#panel .diff li p')].filter(e => !e.textContent.trim()).length]); return o; });
    for (const [w, t] of r) { if (w === 'empty') { if (t) { bad++; console.log(h, 'empty passages', t); } continue; } files++; const m = /[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f-]/.exec(t); if (m) { bad++; console.log(h, w, 'still there', JSON.stringify(t.slice(Math.max(0, m.index - 40), m.index + 40))); } if (!all && w !== 'page') console.log(h, w, '::', JSON.stringify(t.slice(0, 260))); }
  }
  console.log(bad ? bad + ' problems' : `no problems, ${list.length} tasks, ${files} texts`); await b.close();
})();
