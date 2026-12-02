// V310.162 · parkings du parc (places, voitures 3D, lampadaires) + volcan plus gros et plus loin · captures de jour
// node tests/parc_parking.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/pp_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  await p.evaluate(() => { const W = window.__W(); if (W.P) { W.P.nightStart = 0; } });
  // le joueur à l'entrée du parc
  await p.evaluate(() => { const X = window.__PPX(), G = window.__W().G, g = X.JUNGLE.gate, [ux, uz] = X.ALLEE.u || [0, 1], x = g[0] - ux * 30, z = g[1] - uz * 30, h = Math.atan2(ux, uz); for (const o of [G.me, G.car]) { o.x = x; o.z = z; o.h = h; } G.car.v = 0; G.snapCam = true; });
  for (let k = 0; k < 90; k++) { await p.waitForTimeout(2000); if (await p.evaluate(() => !!window.__zonesPretes && !!window.__parcParking)) break; }
  await p.waitForTimeout(6000);
  const info = await p.evaluate(() => { const X = window.__PPX(), P3 = X.PARK3D.G.parc; return { parking: window.__parcParking, built: !!(P3 && P3.box), spots: P3 ? P3.spots.length : 0, vraies: P3 && P3.sets ? P3.sets.reduce((a, s) => a + (s.n || s.count || 0), 0) : null, volc: X.SAVANE.volc && { x: Math.round(X.SAVANE.volc.x), z: Math.round(X.SAVANE.volc.z), d: Math.round(Math.hypot(X.SAVANE.volc.x - X.JW.hub[0], X.SAVANE.volc.z - X.JW.hub[1])), VS: X.SAVANE.volc.VS, top: Math.round(X.SAVANE.volc.top) } }; });
  console.log('INFO', JSON.stringify(info));
  await p.screenshot({ path: out + 'entree.png' });
  // vue en drone au-dessus d'un parking (caméra libre si disponible, sinon joueur au bord)
  const sp = await p.evaluate(() => { const X = window.__PPX(), P3 = X.PARK3D.G.parc; if (!P3) return null; const s = P3.spots[Math.floor(P3.spots.length / 2)]; return [s.x, s.z]; });
  if (sp) { await p.evaluate(([x, z]) => { const X = window.__PPX(), G = window.__W().G, [ox, oz] = X.ALLEE.o; for (const o of [G.me, G.car]) { o.x = x - ox * 22; o.z = z - oz * 22; o.h = Math.atan2(ox, oz); } G.car.v = 0; G.snapCam = true; }, sp); await p.waitForTimeout(7000); await p.screenshot({ path: out + 'parking.png' }); }
  // le volcan depuis la place
  await p.evaluate(() => { const X = window.__PPX(), G = window.__W().G, v = X.SAVANE.volc, [hx, hz] = X.JW.hub; if (!v) return; const h = Math.atan2(v.x - hx, v.z - hz); for (const o of [G.me, G.car]) { o.x = hx + Math.sin(h) * 70; o.z = hz + Math.cos(h) * 70; o.h = h; } G.car.v = 0; G.snapCam = true; });
  await p.waitForTimeout(7000); await p.screenshot({ path: out + 'volcan.png' });
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
