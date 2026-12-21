// what became of the mistakes and the section on changed files of one task, opened. usage: node chg.js <port> <out.png> <task id> <e|h> [w h dark]
const { chromium } = require('playwright');
(async () => {
  const [port, out, id, l, w = 1280, h = 900, dark] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +w, height: +h }, reducedMotion: 'reduce', colorScheme: dark ? 'dark' : 'light' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html#task-${id}${l === 'h' ? '-demanding' : ''}`, { waitUntil: 'load' }); await p.waitForSelector('#panel #crew', { timeout: 15000 }); await p.waitForTimeout(900);
  const heads = await p.evaluate(() => [...document.querySelectorAll('#panel h3, #panel h4')].map(x => x.tagName + ' ' + x.textContent)); console.log(heads.join(' / '));
  for (const [k, t] of [['a', 'What became of the mistakes'], ['b', 'What changed in the files']]) {
    const ok = await p.evaluate(t => { const h = [...document.querySelectorAll('#panel h4')].find(x => x.textContent === t); if (!h) return false; document.querySelectorAll('#panel .chg details, #panel details.chg').forEach(d => { d.open = true; }); h.scrollIntoView({ block: 'start' }); return true; }, t); if (!ok) { console.log('not there:', t); continue; }
    await p.waitForTimeout(300); await (await p.$('#panel')).screenshot({ path: out.replace('.png', `_${k}.png`) });
  }
  await b.close();
})();
