/* save.js: does every table that the method page offers arrive whole? Presses each button, catches the file and counts its rows against the tables in /home/study/results2 (csv rows, not lines: some texts hold line breaks).
   usage: node save.js <port> [site folder behind the port] [folder of the full tables] */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const port = process.argv[2] || 8130, site = process.argv[3] || '/home/study/v', full = process.argv[4] || '/home/study/results2', out = fs.mkdtempSync('/tmp/save-');
const rows = f => Number(execFileSync('python3', ['-I', '-c', 'import csv,sys; csv.field_size_limit(10**9); print(sum(1 for _ in csv.reader(open(sys.argv[1], newline="", encoding="utf-8-sig"))))', f]).toString());
(async () => {
  const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 1280, height: 800 }, acceptDownloads: true })).newPage(); let bad = 0; const err = []; p.on('pageerror', e => err.push(String(e)));
  await p.goto(`http://127.0.0.1:${port}/#about`); await p.waitForSelector('#take:not([hidden]) [data-save]', { timeout: 60000 });
  const names = await p.$$eval('#take [data-save]', L => L.map(x => x.dataset.save)); if (names.length < 4) { bad++; console.log('only', names.length, 'tables offered'); }
  for (const n of names) {
    const [d] = await Promise.all([p.waitForEvent('download', { timeout: 60000 }), p.click(`#take [data-save="${n}"]`)]), f = path.join(out, d.suggestedFilename()); await d.saveAs(f); await p.waitForFunction(() => document.querySelector('#took').textContent, null, { timeout: 60000 });
    const ref = [...(n === 'team' ? [] : [path.join(full, n + '.csv')]), path.join(site, 'data', n + '.csv')].find(x => fs.existsSync(x)), a = rows(f), z = rows(ref), ok = a === z; if (!ok) bad++;
    console.log(`${ok ? 'ok ' : 'BAD'} ${n}: ${a} rows saved, ${z} in ${ref}, ${(fs.statSync(f).size / 1e6).toFixed(1)} MB, "${await p.textContent('#took')}"`);
  }
  fs.rmSync(out, { recursive: true }); err.forEach(e => { bad++; console.log('page error', e); }); console.log(bad ? `${bad} problems` : 'no problems'); await b.close(); process.exit(bad ? 1 : 0);
})();
