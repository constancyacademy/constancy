// V310.161 · foule du parc des dinos : place du centre des visiteurs et grande allée (captures)
// node tests/familles.js page_test.html sortie_   (page construite par mkt.sh depuis une copie avec window.__FAM, jamais publiée · départ de jour, sans rêve)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/fam_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); const g = document.getElementById('guide'); return W && W.G.mode; }); if (st === 'play') break; }
  await p.evaluate(() => { const W = window.__W(); if (W.P) { W.P.nightStart = 0; } }); // départ de nuit (21 h) → matin
  await p.waitForTimeout(8000); console.log('HEURE', await p.evaluate(() => { const W = window.__W(); return { dayT: W.P && W.P.dayT, nk: 0 }; }));
  await p.evaluate(() => { const W = window.__W(), G = W.G, [hx, hz] = window.__PKX().hub, px = hx - 12, pz = hz + 40, h = Math.atan2(hx - px, hz - pz); G.me.x = px; G.me.z = pz; G.me.h = h; G.car.x = px; G.car.z = pz; G.car.h = h; G.car.v = 0; G.snapCam = true; });
  for (let k = 0; k < 40; k++) { await p.waitForTimeout(1500); if (await p.evaluate(() => window.__parcFoule != null)) break; }
  await p.waitForTimeout(8000); await p.screenshot({ path: out + 'place.png' });
  await p.evaluate(() => { const W = window.__W(), G = W.G, X = window.__PKX(), g = X.gate, E = X.e, ux = (E[0] - g[0]) / Math.hypot(E[0] - g[0], E[1] - g[1]), uz = (E[1] - g[1]) / Math.hypot(E[0] - g[0], E[1] - g[1]), px = g[0] + ux * 25, pz = g[1] + uz * 25; G.me.x = px; G.me.z = pz; G.car.x = px; G.car.z = pz; const h = Math.atan2(ux, uz); G.me.h = h; G.car.h = h; G.snapCam = true; });
  await p.waitForTimeout(9000); await p.screenshot({ path: out + 'allee.png' });
  console.log('FOULE', await p.evaluate(() => window.__parcFoule), 'groupes', await p.evaluate(() => window.__PKX().groupes));
  console.log('ERREURS', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
