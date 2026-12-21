// as in an older browser: no roundRect of its own
const { chromium } = require('playwright'); const [port, out] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const [k, old] of [[1, false], [2, true]]) { const p = await b.newPage({ viewport: { width: 1200, height: 760 }, reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', e.message)); if (old) await p.addInitScript(() => { delete CanvasRenderingContext2D.prototype.roundRect; });
    await p.goto(`http://127.0.0.1:${port}/#job-11-3121-00`); await p.waitForTimeout(6500); console.log(await p.evaluate(() => CanvasRenderingContext2D.prototype.roundRect.toString().slice(0, 40))); await p.screenshot({ path: `${out}${k}.png` }); await p.close(); } await b.close(); })();
