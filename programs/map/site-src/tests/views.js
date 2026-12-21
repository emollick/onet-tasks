// node views.js <port> <w> <h> <out prefix> <hash> [hash ...]: one picture of each address
const { chromium } = require('playwright'); const [port, w, h, out, ...hs] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  let n = 0; for (const x of hs) { const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1, isMobile: +w < 821, hasTouch: +w < 821, reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', x, e.message));
    await p.goto(`http://127.0.0.1:${port}/${x}`); await p.waitForTimeout(7000); n++; await p.screenshot({ path: `${out}${n}.png` }); console.log(n, x, await p.evaluate(() => location.hash)); await p.close(); } await b.close(); })();
