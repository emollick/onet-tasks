// a task that has a first try but no result of the team: what its page says, the words when the mouse is on it, the count in the key. usage: node noteam.js <port> <id> [out.png] [w] [h]
const { chromium } = require('playwright');
(async () => {
  const [port, id, out, w = 1280, h = 860] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: +w, height: +h }, reducedMotion: 'reduce' });
  p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html#task-${id}-demanding+team`, { waitUntil: 'load' }); await p.waitForFunction(() => typeof RES !== 'undefined' && RES && CREW && document.querySelector('#legend')?.textContent, null, { timeout: 20000 }); await p.waitForTimeout(2500);
  console.log(await p.evaluate(id => { const i = M.id.indexOf(+id); return JSON.stringify({ hash: location.hash, TEAM, LEVEL, selCell, want: i, panel: document.querySelector('#panel').hidden ? 'hidden' : document.querySelector('#panel-body').innerText.slice(0, 900), why: why(i), full: FULL, near: NEAR, none: noneYet(), key: document.querySelector('#legend').innerText.slice(0, 300), lede: document.querySelector('#lede').innerText.slice(0, 600) }, null, 1); }, id));
  if (out) await p.screenshot({ path: out }); await b.close();
})();
