// the links of the team's section in the findings: the examples, a page at random, a family. usage: node links8.js <port>
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' }); let bad = 0; p.on('pageerror', e => { bad++; console.log('PAGEERROR', e.message.slice(0, 300)); });
  const url = `http://127.0.0.1:${process.argv[2]}/index.html`; await p.goto(url + '#findings', { waitUntil: 'load' }); await p.waitForSelector('#f-team'); await p.waitForTimeout(1500);
  const n = await p.evaluate(() => document.querySelectorAll('#f-team [data-go]').length), list = await p.evaluate(() => [...document.querySelectorAll('#f-team [data-go]')].map(x => x.dataset.go)); console.log(n, 'links:', [...new Set(list)].slice(0, 12).join(' '), '...');
  for (const g of [...new Set(list)].filter((x, k) => !/^family/.test(x) || k % 7 === 0)) {
    await p.evaluate(() => { location.hash = 'findings'; }); await p.waitForSelector(`#f-team [data-go="${g}"]`, { timeout: 9000, state: 'attached' }); await p.evaluate(() => document.querySelectorAll('#f-team details').forEach(d => d.open = true)); await p.waitForSelector(`#f-team [data-go="${g}"]`, { timeout: 9000 }); await p.waitForTimeout(300); await p.evaluate(g => document.querySelector(`#f-team [data-go="${g}"]`).click(), g); await p.waitForTimeout(1600);
    const r = await p.evaluate(() => ({ hash: location.hash, team: typeof TEAM === 'undefined' ? null : TEAM, level: LEVEL, crew: !!document.querySelector('#crew'), h: document.querySelector('#panel:not([hidden]) h2')?.textContent || '', steps: document.querySelectorAll('.steps > li').length })); console.log(g, '->', JSON.stringify(r)); if (/^(task|revised)/.test(g) && !r.crew) { bad++; console.log('NO STEPS THERE'); }
  }
  console.log(bad ? bad + ' problems' : 'no problems'); await b.close();
})();
