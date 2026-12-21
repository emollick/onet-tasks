// the names in the fold of the method page: does each link open the page of that task in the team's view, and does that page say why there is no result? usage: node foldclick.js <port>
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 900 } }); let bad = 0; p.on('pageerror', e => { bad++; console.log('PAGEERROR', e.message.slice(0, 200)); });
  await p.goto(`http://127.0.0.1:${process.argv[2]}/index.html#about`); await p.waitForFunction(() => document.querySelector('#sheet .read'), null, { timeout: 20000 }); await p.waitForTimeout(800);
  const L = await p.$$eval('#sheet details button[data-go^="task-"]', a => a.map(x => [x.dataset.go, x.textContent])); console.log(L.length, 'links');
  for (const [go, name] of L) {
    await p.evaluate(() => { location.hash = 'about'; }); await p.waitForFunction(() => document.querySelector('#sheet .read details'), null, { timeout: 20000 }); await p.evaluate(() => document.querySelectorAll('#sheet details').forEach(d => { d.open = true; }));
    await p.click(`#sheet details button[data-go="${go}"]`); await p.waitForFunction(() => /One try” shows what the AI did/.test(document.querySelector('#panel')?.innerText || ''), null, { timeout: 9000 }).catch(() => { bad++; console.log('NO WORD ABOUT IT', go, name); });
    const h = await p.evaluate(() => location.hash); if (h !== '#' + go) { bad++; console.log('ADDRESS', go, h); }
  }
  console.log(bad ? `${bad} problems` : 'no problems'); await b.close();
})();
