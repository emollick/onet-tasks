// the part about judges from other companies in the findings, as a picture. usage: node outside.js <port> <out without .png> <w> <light|dark>
const { chromium } = require('playwright');
(async () => {
  const [port, out, w, mode] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +w, height: 1000 }, colorScheme: mode === 'dark' ? 'dark' : 'light', reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html#findings`, { waitUntil: 'load' }); await p.waitForSelector('#f-outside', { timeout: 60000 }); await p.waitForTimeout(1500);
  const e = p.locator('#f-outside'); const tag = await e.evaluate(x => x.tagName + ' ' + x.className + ' ' + x.getBoundingClientRect().height); console.log(tag);
  const sec = await p.evaluateHandle(() => { const x = document.querySelector('#f-outside'); return x.closest('section') || x.parentElement; }); await sec.asElement().screenshot({ path: out + '.png' });
  console.log('sideways', await p.evaluate(() => { const s = document.querySelector('#sheet') || document.documentElement; return [s.scrollWidth, s.clientWidth]; })); await b.close();
})();
