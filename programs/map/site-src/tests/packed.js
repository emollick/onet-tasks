// usage: node packed.js <port> [site dir] — does the page read the packed texts and tables? compares with the plain files on disk
const { chromium } = require('playwright'), fs = require('fs');
const V = (process.argv[3] || '/home/study/v').replace(/\/$/, '') + '/';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage(); await p.goto(`http://127.0.0.1:${process.argv[2]}/index.html`); await p.waitForTimeout(2000); let bad = 0, n = 0;
  const same = async (f, v = V) => { const t = await p.evaluate(u => getText(u), f), w = fs.readFileSync(v + f, 'utf8').replace(/^﻿/, ''); n++; if (t !== w) { bad++; console.log('differs', f, t.length, w.length); } };
  for (const f of fs.readdirSync(V + 'data')) if (f !== 'pics.json') await same('data/' + f);
  console.log(n, 'files read by the page,', bad, 'different from the plain ones');
  await p.evaluate(() => { location.hash = 'about'; }); await p.waitForTimeout(1500);
  for (const k of await p.$$eval('#take [data-save]', l => l.map(x => x.dataset.save))) { const [d] = await Promise.all([p.waitForEvent('download', { timeout: 60000 }), p.click(`#take [data-save="${k}"]`)]); const x = fs.readFileSync(await d.path()), parts = [`data/${k}.csv`]; for (let q = 2; fs.existsSync(`${V}data/${k}.${q}.csv`); q++) parts.push(`data/${k}.${q}.csv`); const w = Buffer.concat(parts.map((f, q) => { const z = fs.readFileSync(V + f); return q && z[0] === 0xef ? z.subarray(3) : z; })); console.log(d.suggestedFilename(), x.length, Buffer.compare(x, w) === 0 ? 'the same as on disk' : 'DIFFERENT ' + w.length); await p.waitForTimeout(300); }
  await b.close();
})();
