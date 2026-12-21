// the download of all results with the team's columns. usage: node csv2.js <port> <hash>
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const [, , port, hash = '#jobs'] = process.argv, b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 1440, height: 900 }, acceptDownloads: true }); p.on('pageerror', e => console.log('PAGEERROR', e.message));
  await p.goto(`http://127.0.0.1:${port}/index.html${hash}`); await p.waitForTimeout(2500); const [d] = await Promise.all([p.waitForEvent('download', { timeout: 20000 }), p.click('#dl')]); fs.copyFileSync(await d.path(), process.argv[4] || '/tmp/out.csv'); console.log(d.suggestedFilename()); await b.close();
})();
