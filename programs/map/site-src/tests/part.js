// a picture of one section of the findings. usage: node part.js <port> <out without .png> <w> <light|dark> <section> [view words, e.g. demanding+hours]
const { chromium } = require('playwright');
(async () => {
  const [port, out, w, mode, id, view = ''] = process.argv.slice(2); const b = await chromium.launch(), c = await b.newContext({ viewport: { width: +w, height: 1700 }, deviceScaleFactor: 1, colorScheme: mode }), p = await c.newPage(), bad = [];
  p.on('pageerror', e => bad.push('PAGEERROR ' + e.message)); p.on('console', m => m.type() === 'error' && bad.push(m.text()));
  await p.goto(`http://localhost:${port}/#map${view ? '+' + view : ''}`); await p.waitForFunction(() => window.JOB === undefined ? document.querySelector('#legend .key') : true, null, { timeout: 60000 }); await p.waitForTimeout(800);
  await p.evaluate(() => { location.hash = '#findings'; }); const s = p.locator('#f-' + id); await s.waitFor({ timeout: 60000 }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await s.scrollIntoViewIfNeeded(); await p.waitForTimeout(400); await s.screenshot({ path: out + '.png' });
  const wide = await p.evaluate(() => [document.querySelector('#sheet')?.scrollWidth, document.querySelector('#sheet')?.clientWidth]); console.log(id, 'sheet', wide.join(' of '), bad.length ? bad.slice(0, 3).join(' | ') : 'no errors'); await b.close();
})();
