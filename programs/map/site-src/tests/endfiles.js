// the files of the last version on the team's page. usage: node endfiles.js <port> <out prefix> <w> <h> <hash> [dark]
const { chromium } = require('playwright');
(async () => {
  const [port, out, w, h, hash, dark] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +w, height: +h }, reducedMotion: 'reduce', colorScheme: dark ? 'dark' : 'light' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html#${hash}`, { waitUntil: 'load' }); await p.waitForSelector('#panel #ft', { timeout: 15000 }); await p.waitForTimeout(900);
  console.log(JSON.stringify(await p.evaluate(() => ({ heads: [...document.querySelectorAll('#panel h3')].map(x => x.textContent), ft: [...document.querySelectorAll('#ft button')].map(x => x.textContent), ot: [...document.querySelectorAll('#ot button')].map(x => x.textContent), fv: document.querySelector('#fv').childElementCount, ov: document.querySelector('#ov')?.childElementCount }))));
  await p.evaluate(() => { const h = document.querySelector('#ft').previousElementSibling; h.scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(800); await (await p.$('#panel')).screenshot({ path: out + '_a.png' });
  if (await p.$('#ot')) { await p.evaluate(() => { const d = document.querySelector('#ot').closest('details'); d.open = true; d.scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(800); await p.click('#ot button:last-child'); await p.waitForTimeout(400); await (await p.$('#panel')).screenshot({ path: out + '_b.png' }); await p.click('#ft button:last-child'); await p.waitForTimeout(300); console.log('last tab of the team:', (await p.evaluate(() => document.querySelector('#fv').textContent)).slice(0, 90)); }
  await b.close();
})();
