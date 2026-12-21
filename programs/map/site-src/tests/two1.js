// first look at the second set of results: pictures of the main views. usage: node two1.js <port> <prefix> [width height] [dark]
const { chromium } = require('playwright');
(async () => {
  const [, , port, pre, w = 1440, h = 900, dark] = process.argv, b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +w, height: +h }, colorScheme: dark ? 'dark' : 'light', reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 400))); p.on('console', m => m.type() === 'error' && console.log('CONSOLE', m.text().slice(0, 300)));
  const go = async (hash, name, sel, wait = 700) => { await p.goto(`http://127.0.0.1:${port}/index.html${hash}`, { waitUntil: 'load' }); await p.waitForFunction(() => typeof RES !== 'undefined' && RES && CREW, null, { timeout: 20000 }); if (sel) await p.waitForSelector(sel, { timeout: 12000 }).catch(() => console.log('missing', sel, hash)); await p.waitForTimeout(wait); await p.screenshot({ path: `${pre}-${name}.png` }); };
  await go('', 'home1', '#lede', 1500);
  await go('#demanding+team', 'home2', '#lede', 1500);
  await go('#task-16054-demanding+team', 'task', '#panel h2');
  await go('#shares-demanding+team', 'shares', null, 1800);
  const l = await p.evaluate(() => ({ lede: document.querySelector('#lede').innerText, key: document.querySelector('#legend, #key, .key')?.innerText, hash: location.hash, TEAM, LEVEL })); console.log(JSON.stringify(l, null, 1));
  await b.close();
})();
