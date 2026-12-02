// V310.166 · trafic bloqué 2 min près du joueur (sa voiture arrêtée sur la chaussée au départ) : combien de voitures en passent une autre « en fantôme » sous ses yeux ?
// node tests/trafic_fantome.js page_test.html
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 640, height: 360 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  // le joueur reste dans sa voiture, arrêté au milieu de la chaussée la plus fréquentée près du départ
  await p.evaluate(() => { const T = window.__T(), G = T.G; let best = null, bn = -1; for (const a of T.traffic) { if (a.gone || a.frozen || a.racer) continue; let n = 0; for (const b of T.traffic) if (b !== a && Math.hypot(b.x - a.x, b.z - a.z) < 80) n++; if (n > bn) { bn = n; best = a; } } if (best) { const fx = Math.sin(best.h), fz = Math.cos(best.h); G.car.x = best.x + fx * 9; G.car.z = best.z + fz * 9; G.car.h = best.h; G.car.v = 0; G.snapCam = true; window.__trafStart = { n: bn }; } });
  let ghostNear = 0, overlaps = 0, maxQ = 0; const seen = new Set();
  for (let k = 0; k < 120; k++) { await p.waitForTimeout(500); const r = await p.evaluate(() => { const T = window.__T(), cam = T.cam.position; /* rendu cloud à 1 i/s : on avance l'horloge d'attente des voitures arrêtées près du joueur */ T.traffic.forEach(a => { if (!a.gone && a.speed < 0.4 && a.yieldTo && Math.hypot(a.x - cam.x, a.z - cam.z) < 90) a.waitT = Math.max(a.waitT || 0, 5.2); }); const L = T.traffic.filter(a => !a.gone && Math.hypot(a.x - cam.x, a.z - cam.z) < 90); let gh = [], ov = 0, q = 0; L.forEach((a, i) => { if (a.ghost > 0) gh.push(i); if (a.speed < 0.4) q++; for (let j = i + 1; j < L.length; j++) if (Math.hypot(a.x - L[j].x, a.z - L[j].z) < 2.2) ov++; }); return { gh: L.filter(a => a.ghost > 0).map(a => T.traffic.indexOf(a)), ov, q }; });
    r.gh.forEach(i => { if (!seen.has(i + ':' + Math.floor(k / 4))) { seen.add(i + ':' + Math.floor(k / 4)); ghostNear++; } }); overlaps += r.ov; maxQ = Math.max(maxQ, r.q); }
  console.log('TRAFIC', JSON.stringify({ depart: await p.evaluate(() => window.__trafStart), fantomesPres: ghostNear, chevauchements: overlaps, fileMax: maxQ, attentes: await p.evaluate(() => window.__trafAttente || 0) }));
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
