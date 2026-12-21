// any view at any size. usage: node two4.js <port> <out.png> <hash> [w h dark] [css selector to click]
const { chromium } = require('playwright');
(async () => {
  const [, , port, out, hash, w = 1300, h = 900, dark, click] = process.argv, b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +w, height: +h }, colorScheme: dark === 'dark' ? 'dark' : 'light', reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 400)));
  await p.goto(`http://127.0.0.1:${port}/index.html${hash}`, { waitUntil: 'load' }); await p.waitForFunction(() => typeof RES !== 'undefined' && RES && CREW, null, { timeout: 20000 }); await p.waitForTimeout(1500);
  if (click) { await p.click(click); await p.waitForTimeout(1200); } await p.screenshot({ path: out }); console.log(await p.evaluate(() => [location.hash, TEAM, LEVEL, BY, document.body.className].join(' '))); await b.close();
})();
