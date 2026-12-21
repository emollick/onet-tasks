// the first look of a visitor. usage: node cold.js <port> <out prefix> <w> <h> <hash> [dark] [wait ms]
const { chromium } = require('playwright');
(async () => {
  const [port, out, w, h, hash, dark, ms = 4500] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +w, height: +h }, colorScheme: dark === 'dark' ? 'dark' : 'light', reducedMotion: 'reduce' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html${hash === '-' ? '' : '#' + hash}`, { waitUntil: 'load' }); await p.waitForTimeout(+ms); await p.screenshot({ path: out + '.png' }); await b.close();
})();
