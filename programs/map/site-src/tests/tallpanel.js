// the whole panel of a page, cut into pieces. usage: node tallpanel.js <port> <hash> <out prefix> [height of a piece] [js first]
const { chromium } = require('playwright');
(async () => {
  const [port, hash, out, piece = 1500, js = ''] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html#${hash}`, { waitUntil: 'load' }); await p.waitForTimeout(3500); if (js) { await p.evaluate(js); await p.waitForTimeout(800); }
  const h = await p.evaluate(() => document.querySelector('#panel-body').scrollHeight + 60), x = await p.evaluate(() => document.querySelector('#panel').getBoundingClientRect().left); await p.setViewportSize({ width: 1280, height: Math.min(h, 12000) }); await p.waitForTimeout(1200);
  let n = 0; for (let y = 0; y < Math.min(h, 12000); y += +piece) await p.screenshot({ path: `${out}_${n++}.png`, clip: { x, y, width: 1280 - x, height: Math.min(+piece, Math.min(h, 12000) - y) } }); console.log(h, 'high,', n, 'pieces'); await b.close();
})();
