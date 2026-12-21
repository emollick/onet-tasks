// the findings' section on the team as one long picture. usage: node teamsec.js <port> <width> <out.png> [part of the heading]
const { chromium } = require('playwright');
(async () => {
  const [port, w, out, name = 'team'] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +w, height: 1000 }, deviceScaleFactor: 1, isMobile: +w < 821, hasTouch: +w < 821, reducedMotion: 'reduce' });
  p.on('console', m => m.type() === 'error' && console.log('error:', m.text().slice(0, 300))); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 400)));
  await p.goto(`http://127.0.0.1:${port}/index.html#findings`, { waitUntil: 'load' }); await p.waitForTimeout(2500);
  const heads = await p.evaluate(() => [...document.querySelectorAll('#sheet h2, #sheet h3')].map(h => h.tagName + ' ' + h.textContent.trim().slice(0, 90))); console.log(heads.join('\n'));
  const look = name => { const L = [...document.querySelectorAll('#sheet h2, #sheet h3')], i = L.findIndex(h => h.textContent.toLowerCase().includes(name)); if (i < 0) return null; const sh = document.querySelector('#sheet'), z = L.slice(i + 1).find(h => h.tagName <= L[i].tagName), y = e => e.getBoundingClientRect().top + sh.scrollTop; return [y(L[i]), z ? y(z) : sh.scrollHeight]; };
  let box = await p.evaluate(look, name.toLowerCase()); if (!box) { console.log('no such heading'); await b.close(); return; }
  await p.setViewportSize({ width: +w, height: Math.min(9000, Math.ceil(box[1] - box[0]) + 110) }); await p.waitForTimeout(900);
  box = await p.evaluate(look, name.toLowerCase()); await p.evaluate(y => { document.querySelector('#sheet').scrollTop = y - 90; }, box[0]); await p.waitForTimeout(900); await p.screenshot({ path: out }); await b.close();
})();
