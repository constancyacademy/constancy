// V310.159 · « Le séisme » : lancement ?seisme=1, fissures, poussière, voitures qui tanguent, jauge, zone sûre → +2 000 $, 0 erreur
// node tests/seisme.js page_test.html sortie_   (page construite par mkt.sh depuis une copie avec window.__QKX)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/sq_', tel = process.argv[4] === 'tel';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true } : { viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1&seisme=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  await p.evaluate(() => { const W = window.__W(); if (W.P) W.P.nightStart = 0; });
  let on = false; for (let k = 0; k < 60 && !on; k++) { await p.waitForTimeout(1000); on = await p.evaluate(() => window.__QKX().QK.on); }
  console.log('SEISME LANCE', on);
  for (const w of [3, 8, 14]) { await p.waitForTimeout(w === 3 ? 3000 : (w === 8 ? 5000 : 6000)); await p.evaluate(w => { const Q = window.__QKX().QK; Q.t = Math.max(Q.t, w * 2); Q.nC = Math.min(Q.nC, Q.t); (Q.cracks || []).forEach(c => { c.t += 2; }); }, w); await p.waitForTimeout(2500); /* rendu cloud à ~1 i/s : on avance l'horloge du séisme */ await p.screenshot({ path: out + w + 's.png' });
    console.log('ETAT', w + 's', JSON.stringify(await p.evaluate(() => { const X = window.__QKX(), Q = X.QK; return { st: Q.st, fissures: (Q.cracks || []).length, particules: (Q.parts || []).filter(q => q.s.visible).length, voitures: Q.cars ? Q.cars.size : 0, jauge: (document.getElementById('qkGauge') || document.getElementById('sqGauge') || {}).innerText || '', cash: X.P.cash }; }))); }
  const cash0 = await p.evaluate(() => window.__QKX().P.cash);
  await p.evaluate(() => { const X = window.__QKX(), [zx, zz] = X.QK.zone, G = X.G, o = G.onFoot ? G.me : G.car; o.x = zx + 3; o.z = zz + 3; G.snapCam = true; if (G.car) G.car.v = 0; });
  await p.waitForTimeout(3000);
  const fin = await p.evaluate(() => { const X = window.__QKX(); return { st: X.QK.st, on: X.QK.on, cash: X.P.cash, badge: !!(X.P.badges && X.P.badges.seisme), stats: (window.__stats || []).filter(s => /seisme/.test(s)) }; });
  console.log('ZONE SURE', JSON.stringify(fin), 'gain', fin.cash - cash0); await p.screenshot({ path: out + 'fin.png' });
  await p.waitForTimeout(7000); console.log('NETTOYE', await p.evaluate(() => !window.__QKX().QK.on && !window.__QKX().QK.grp));
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
