// node text.js <port> <hash> [selector]  : the words of a page as a visitor reads them
const { chromium } = require('playwright'); const [port, hash, sel, js] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1440, height: 900 }, colorScheme: 'light' });
  await p.goto(`http://127.0.0.1:${port}/#${hash}`);
  await p.waitForFunction(() => { try { return typeof reveal !== 'undefined' && reveal >= 1 && GO >= 1 && !flight } catch (e) { return false } }, null, { timeout: 45000 }).catch(() => console.log('not ready'));
  if (js) { await p.evaluate(js); await p.waitForTimeout(800); }
  await p.waitForTimeout(700);
  console.log(await p.evaluate(s => document.querySelector(s || 'body').innerText, sel || ''));
  await b.close(); })();
