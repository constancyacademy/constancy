// V310.160 · « Le météore » : lancement ?meteore=1, boule de feu, impact près du parc, cratère qui fume, aller au cratère → +1 000 $, 0 erreur
// node tests/seisme.js page_test.html sortie_   (page construite par mkt.sh depuis une copie avec window.__MTX)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/sq_', tel = process.argv[4] === 'tel';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true } : { viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1&meteore=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  await p.evaluate(() => { const W = window.__W(); if (W.P) W.P.nightStart = 0; });
  let on = false; for (let k = 0; k < 60 && !on; k++) { await p.waitForTimeout(1000); on = await p.evaluate(() => window.__MTX().MET.on); }
  console.log('METEORE LANCE', on);
  for (const w of [3, 8, 14]) { await p.waitForTimeout(w === 3 ? 3000 : (w === 8 ? 5000 : 6000)); await p.evaluate(w => { const M = window.__MTX().MET; if (w === 3) M.t = M.dur * 0.6; if (w === 8) M.t = M.dur + 0.1; if (w === 14) M.t2 = (M.t2 || 0) + 3; }, w); await p.waitForTimeout(2500); /* rendu cloud à ~1 i/s : on avance l'horloge du météore */ await p.screenshot({ path: out + w + 's.png' });
    console.log('ETAT', w + 's', JSON.stringify(await p.evaluate(() => { const X = window.__MTX(), M = X.MET; return { st: M.st, boule: M.ball && M.ball.visible ? M.ball.position.toArray().map(Math.round) : null, cratere: M.crater ? +M.crater.scale.x.toFixed(1) : 0, fumee: (M.smoke || []).filter(q => q.s.visible).length, balise: !!(X.G.gpsDest), cash: X.P.cash }; }))); }
  const cash0 = await p.evaluate(() => window.__MTX().P.cash);
  await p.evaluate(() => { const X = window.__MTX(), zx = X.MET.i[0], zz = X.MET.i[2], G = X.G, o = G.onFoot ? G.me : G.car; o.x = zx + 3; o.z = zz + 3; G.snapCam = true; if (G.car) G.car.v = 0; });
  await p.waitForTimeout(3000);
  const fin = await p.evaluate(() => { const X = window.__MTX(); return { st: X.MET.st, on: X.MET.on, cash: X.P.cash, badge: !!(X.P.badges && X.P.badges.meteore), stats: (window.__stats || []).filter(s => /meteore/.test(s)) }; });
  console.log('ZONE SURE', JSON.stringify(fin), 'gain', fin.cash - cash0); await p.screenshot({ path: out + 'fin.png' });
  await p.waitForTimeout(7000); console.log('APRES', await p.evaluate(() => window.__MTX().MET.st));
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
