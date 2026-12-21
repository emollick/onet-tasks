// accessibility of the main views with axe-core. usage: node a11y.js <port> <path of axe.min.js> [width] [scheme]
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const [port, axe, w = 1280, scheme = 'light'] = process.argv.slice(2), src = fs.readFileSync(axe, 'utf8');
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const c = await b.newContext({ viewport: { width: +w, height: +w < 821 ? 844 : 800 }, colorScheme: scheme, isMobile: +w < 821, hasTouch: +w < 821, reducedMotion: 'reduce', bypassCSP: true });
  const seen = {};
  for (const h of ['', 'family-29', 'job-29-1141-00', 'task-299', 'task-18005-demanding', 'shares', 'shares+jobs', 'jobs', 'findings', 'about']) {
    const p = await c.newPage(); await p.goto(`http://127.0.0.1:${port}/index.html${h ? '#' + h : ''}`, { waitUntil: 'load' }); await p.waitForTimeout(2600); await p.evaluate(src);
    const r = await p.evaluate(async () => { const r = await axe.run(document, { resultTypes: ['violations', 'incomplete'] }); const f = L => L.map(v => [v.id, v.impact, v.help, v.nodes.length, v.nodes.slice(0, 3).map(n => [n.target.join(' '), n.html.slice(0, 160), (n.any[0] || n.all[0] || n.none[0] || {}).message || ''])]); return { v: f(r.violations), i: f(r.incomplete) }; });
    console.log(`== ${h || 'map'}: ${r.v.length} rules broken, ${r.i.length} to look at by hand`);
    for (const [id, imp, help, n, ex] of r.v) { const k = id; if (seen[k]) { console.log(`   ${id} (${n}), as before`); continue; } seen[k] = 1; console.log(`   ${id} [${imp}] ${help} (${n})`); for (const e of ex) console.log('      ', e.join(' | ').slice(0, 420)); }
    for (const [id, imp, help, n, ex] of r.i) { const k = 'i' + id; if (seen[k]) continue; seen[k] = 1; console.log(`   by hand: ${id} (${n}) ${help}`); for (const e of ex.slice(0, 2)) console.log('      ', e.join(' | ').slice(0, 300)); }
    await p.close();
  }
  await b.close();
})();
