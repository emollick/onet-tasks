// the key and the headline with both switches at several window sizes: nothing may overlap or leave the window. usage: node two2.js <port> <prefix>
const { chromium } = require('playwright');
(async () => {
  const [, , port, pre] = process.argv, b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] }); let bad = 0;
  for (const [w, h] of [[1920, 1080], [1440, 900], [1366, 768], [1280, 720], [1280, 640], [1024, 768], [1024, 600], [834, 1112], [820, 1180], [390, 844], [360, 640], [844, 390]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, reducedMotion: 'reduce' }); p.on('pageerror', e => { bad++; console.log('PAGEERROR', e.message.slice(0, 400)); });
    for (const hash of ['', '#map+team', '#map+demanding', '#map+demanding+team', '#map+demanding+team+hours', '#map+team+mistakes', '#map+team+professionals', '#shares+team', '#shares+demanding+team', '#shares+families+team', '#shares+jobs+team']) {
      await p.goto('about:blank'); await p.goto(`http://127.0.0.1:${port}/index.html${hash}`, { waitUntil: 'load' }); await p.waitForFunction(() => typeof RES !== 'undefined' && RES && CREW && document.querySelector('#lede')?.textContent && document.querySelector('#legend')?.textContent, null, { timeout: 20000 }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(350);
      await p.waitForFunction(() => { const t = document.querySelector('#title'), l = document.querySelector('#legend'); return innerWidth <= 820 || t.getBoundingClientRect().bottom <= l.getBoundingClientRect().top || l.getBoundingClientRect().left > t.getBoundingClientRect().right; }, null, { timeout: 2500 }).catch(() => 0);
      const r = await p.evaluate(() => { const box = s => { const e = document.querySelector(s); if (!e || !e.offsetParent && getComputedStyle(e).position !== 'fixed' || getComputedStyle(e).display === 'none') return null; const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]; }; const l = document.querySelector('#legend'); return { title: box('#title'), start: box('#start'), key: box('#legend'), over: l.scrollHeight - l.clientHeight, wide: l.scrollWidth - l.clientWidth, cls: document.body.className, TEAM, LEVEL, hash: location.hash, text: (document.querySelector('#lede').innerText + ' ' + l.innerText).match(/.{0,30}\b(undefined|NaN|null|\[object)\b.{0,30}/)?.[0] }; });
      const low = r.start && r.start[3] > r.title?.[3] ? r.start : r.title, hit = r.key && low && low[3] > r.key[1] + 1 && low[2] > r.key[0] && low[0] < r.key[2]; const wrong = [hit && 'the headline touches the key', r.over > 1 && `key cut off by ${r.over}`, r.wide > 1 && `key too wide by ${r.wide}`, r.key && r.key[3] > h + 1 && 'key leaves the window', r.key && r.key[1] < 0 && 'key above the window', r.text].filter(Boolean);
      if (wrong.length) { bad++; console.log(`${w}x${h} ${hash || '(home)'} TEAM ${r.TEAM} ${r.LEVEL}: ${wrong.join('; ')} [${r.cls}] title ${r.title} start ${r.start} key ${r.key}`); }
      if (pre && ['#map+demanding+team', '#shares+families+team', ''].includes(hash)) await p.screenshot({ path: `${pre}-${w}x${h}-${hash.replace(/\W/g, '') || 'home'}.png` });
    }
    await p.close();
  }
  console.log(bad ? bad + ' problems' : 'no problems'); await b.close();
})();
