// the panels and the table for the team, whole length. usage: node two3.js <port> <prefix>
const { chromium } = require('playwright');
(async () => {
  const [, , port, pre] = process.argv, b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1300, height: 900 }, reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 400)));
  for (const [name, hash, sel] of [['task', '#task-16054-demanding+team', '#panel h2'], ['taske', '#task-5000+team', '#panel h2'], ['job', '#job-13-2051-00+team', '#panel h2'], ['jobh', '#job-13-2051-00+demanding+team', '#panel h2'], ['family', '#family-13+demanding+team', '#panel h2'], ['table', '#table+demanding+team', 'table'], ['one', '#task-16054-demanding', '#panel h2']]) {
    await p.setViewportSize({ width: 1300, height: 900 }); await p.goto('about:blank'); await p.goto(`http://127.0.0.1:${port}/index.html${hash}`, { waitUntil: 'load' }); await p.waitForSelector(sel, { timeout: 12000 }).catch(() => console.log('missing', sel, hash)); await p.waitForTimeout(900);
    const h = await p.evaluate(() => document.querySelector('#panel-body')?.scrollHeight || 900); await p.setViewportSize({ width: 1300, height: name === 'table' ? 900 : Math.min(5200, Math.max(900, h + 60)) }); await p.waitForTimeout(500);
    if (name === 'table') await p.screenshot({ path: `${pre}-${name}.png` }); else await (await p.$('#panel')).screenshot({ path: `${pre}-${name}.png` });
    console.log(name, h, await p.evaluate(() => [location.hash, TEAM, LEVEL].join(' ')));
  }
  await b.close();
})();
