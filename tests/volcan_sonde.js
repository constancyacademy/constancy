// Sonde : le volcan est-il construit ? (modèle tardif volcano3, emplacement trouvé, taille) · node tests/volcan_sonde.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/vs_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  await p.evaluate(() => { const W = window.__W(); if (W.P) W.P.nightStart = 0; });
  let r; for (let k = 0; k < 75; k++) { await p.waitForTimeout(4000); r = await p.evaluate(() => { const X = window.__PPX(); const v = X.SAVANE.volc; return { model: !!X.MODELS.volcano3, done: !!X.TRIPON.done.volcan, volc: v ? { x: Math.round(v.x), z: Math.round(v.z), d: Math.round(Math.hypot(v.x - X.JW.hub[0], v.z - X.JW.hub[1])), VS: v.VS, top: v.top && Math.round(v.top) } : null }; }); if (r.done) break; }
  console.log('VOLCAN', JSON.stringify(r));
  if (r.volc) { await p.evaluate(() => { const X = window.__PPX(), G = window.__W().G, v = X.SAVANE.volc, [hx, hz] = X.JW.hub; const h = Math.atan2(v.x - hx, v.z - hz); for (const o of [G.me, G.car]) { o.x = hx + Math.sin(h) * 70; o.z = hz + Math.cos(h) * 70; o.h = h; } G.car.v = 0; G.snapCam = true; });
    await p.waitForTimeout(8000); await p.screenshot({ path: out + 'volcan.png' });
    for (const D of [520, 800]) { const at = await p.evaluate((D) => { const X = window.__PPX(), G = window.__W().G, v = X.SAVANE.volc, [hx, hz] = X.JW.hub, L = Math.hypot(hx - v.x, hz - v.z), ux = (hx - v.x) / L, uz = (hz - v.z) / L; let x = v.x + ux * D, z = v.z + uz * D; const h = Math.atan2(v.x - x, v.z - z); G.onFoot = false; for (const o of [G.me, G.car]) { o.x = x; o.z = z; o.h = h; } G.car.v = 0; G.snapCam = true; return [Math.round(x), Math.round(z)]; }, D); await p.waitForTimeout(9000); await p.screenshot({ path: out + 'volcan_' + D + '.png' }); console.log('VUE', D, JSON.stringify(at)); } }
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
