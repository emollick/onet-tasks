// the panel of a task, whole, with everything unfolded. usage: node taskpage.js <port> <out without .png> <w> <hash>
const { chromium } = require('playwright');
(async () => { const [port, out, w, h] = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage({ viewport: { width: +w, height: 2600 }, reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', e.message));
  await p.goto(`http://127.0.0.1:${port}/index.html#${h}`); await p.waitForFunction(() => /How it was graded/.test(document.querySelector('#panel')?.textContent || ''), null, { timeout: 60000 }); await p.evaluate(() => document.querySelectorAll('#panel details').forEach(d => { if (/graded|said/i.test(d.querySelector('summary').textContent)) d.open = true; })); await p.waitForTimeout(900);
  console.log((await p.locator('#panel').innerText()).slice(0, 6000)); await p.locator('#panel').screenshot({ path: out + '.png' }); await b.close(); })();
