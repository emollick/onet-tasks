// node tourshot.js <port> <out prefix> <width> <height> <stop number from 1> [more stops]  : pictures of tour stops
const { chromium } = require('playwright'); const [port, out, w, h, ...ks] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: +w, height: +h }, colorScheme: 'light', hasTouch: +w < 821, isMobile: +w < 821 }); p.on('pageerror', e => console.log('ERROR', e.message));
  await p.goto(`http://127.0.0.1:${port}/`);
  await p.waitForFunction(() => { try { return typeof reveal !== 'undefined' && reveal >= 1 && GO >= 1 && !flight } catch (e) { return false } }, null, { timeout: 60000 }).catch(() => console.log('not ready'));
  await p.evaluate(() => startTour()); await p.waitForTimeout(1500);
  const n = await p.evaluate(() => FD.tour.length); console.log('stops', n);
  for (const k of ks) { await p.evaluate(k => stop(k - 1), +k); await p.waitForTimeout(600); await p.waitForFunction(() => !flight, null, { timeout: 30000 }).catch(() => {}); await p.waitForTimeout(1800); await p.screenshot({ path: `${out}_${w}_${k}.png` }); console.log(k, await p.evaluate(() => document.querySelector('#tour').innerText.replace(/\n+/g, ' | ').slice(0, 500) + ' LEVEL ' + LEVEL + ' BY ' + BY + ' JB ' + JB)); }
  await b.close(); })();
