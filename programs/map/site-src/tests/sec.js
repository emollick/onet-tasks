// usage: node sec.js <port> <out.png> <hash> <selector of the first element to show> [width] [dark] [selector to open]   a picture of the panel from that element to its end
const { chromium } = require('playwright');
(async () => {
  const [port, out, hash, from, w = 1280, dark, open] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +w, height: 900 }, reducedMotion: 'reduce', colorScheme: dark === 'dark' ? 'dark' : 'light' }); p.on('pageerror', e => console.log('PAGEERROR', e.message.slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html#${hash}`, { waitUntil: 'load' }); await p.waitForSelector(from, { timeout: 20000 }); await p.waitForTimeout(700);
  if (open) await p.evaluate(s => document.querySelectorAll(s).forEach(d => d.open = true), open);
  const box = await p.evaluate(from => { const e = document.querySelector(from), P = e.parentElement; let n = e.previousElementSibling; while (n) { const q = n.previousElementSibling; n.style.display = 'none'; n = q; } let q = P; while (q && q !== document.body) { q.style.maxHeight = 'none'; q.style.height = 'auto'; q.style.overflow = 'visible'; q = q.parentElement; } P.dataset.shot = 1; P.style.flex = 'none'; document.querySelector('#panel').style.cssText += ';position:absolute;top:0;bottom:auto;height:auto;max-height:none;display:block'; return P.scrollHeight; }, from);
  console.log('height', Math.round(box)); await p.setViewportSize({ width: +w, height: Math.min(5200, Math.round(box) + 300) }); await p.waitForTimeout(300); await (await p.$('[data-shot]')).screenshot({ path: out }); await b.close();
})();
