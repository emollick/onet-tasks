// usage: node shot.js <page.html> <out.png> <width> <max height> [from y]
const { chromium } = require('playwright');
(async () => { const [src, out, w, mh, y0] = process.argv.slice(2); const b = await chromium.launch(); const g = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: +(process.env.SCALE || 1) }); await g.goto('file://' + src); await g.waitForTimeout(500);
  const h = await g.evaluate(() => document.documentElement.scrollHeight); const y = +(y0 || 0); await g.screenshot({ path: out, fullPage: true, clip: { x: 0, y, width: +w, height: Math.min(+mh, h - y) } }); console.log(out, w, h); await b.close(); })();
