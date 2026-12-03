// V310.157 · familles dans la rue (enfant qui suit son parent) + bébés à bouée dans les piscines
// node tests/familles.js page_test.html sortie_   (page construite par mkt.sh depuis une copie avec window.__FAM, jamais publiée · départ de jour, sans rêve)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/fam_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); const g = document.getElementById('guide'); return W && W.G.mode; }); if (st === 'play') break; }
  await p.evaluate(() => { const W = window.__W(); if (W.P) { W.P.nightStart = 0; W.P.day = Math.max(2, W.P.day || 1); window.__FAM().setH(11); } }); // 11 h du matin (heure de créateur) : les familles et les piscines de jour
  for (let k = 0; k < 45; k++) { await p.waitForTimeout(2000); if (await p.evaluate(() => { const F = window.__FAM(); if ((F.nk || 0) >= 0.15) { try { F.setH(11); } catch (e) {} } return (F.nk || 0) < 0.15; })) break; } /* attendre le jour : les piscines ne se remplissent que de jour */ console.log('HEURE', await p.evaluate(() => { const W = window.__W(); return { dayT: W.P && W.P.dayT, nk: window.__FAM().nk }; }));
  const rue = await p.evaluate(() => { const F = window.__FAM(), kids = F.peds.filter(q => q.kid), d = kids.map(k => +Math.hypot(k.mesh.position.x - k.lead.mesh.position.x, k.mesh.position.z - k.lead.mesh.position.z).toFixed(2));
    return { passants: F.peds.length, enfants: kids.length, ecarts: d, tailles: kids.map(k => +k.mesh.scale.y.toFixed(2)), vis: kids.filter(k => k.mesh.visible).length }; });
  console.log('RUE', JSON.stringify(rue));
  // devant une famille : le joueur se place à 6 m, face à elle
  await p.evaluate(() => { const F = window.__FAM(), G = F.G, k = F.peds.find(q => q.kid); if (!k) return; const L = k.lead; L.speed = 0.0001; const q0 = (() => { const W = window.__W(); return null; })(); const x = k.lead.mesh.position.x, z = k.lead.mesh.position.z; const px = x + 5, pz = z + 5, h = Math.atan2(x - px, z - pz); G.me.x = px; G.me.z = pz; G.me.h = h; G.car.x = px; G.car.z = pz; G.car.h = h; G.car.v = 0; G.snapCam = true; });
  await p.waitForTimeout(2500); await p.screenshot({ path: out + 'rue.png' });
  const rue2 = await p.evaluate(() => { const F = window.__FAM(), k = F.peds.find(q => q.kid); return { kidVis: k.mesh.visible, leadVis: k.lead.mesh.visible, ecart: +Math.hypot(k.mesh.position.x - k.lead.mesh.position.x, k.mesh.position.z - k.lead.mesh.position.z).toFixed(2) }; });
  console.log('FAMILLE', JSON.stringify(rue2));
  // piscine la plus proche : le joueur au bord
  const pis = await p.evaluate(async () => { const F = window.__FAM(), G = F.G; if (!F.POOLS.length) return { pools: 0 }; const q = F.POOLS.slice().sort((a, b) => Math.hypot(a[0] - G.me.x, a[1] - G.me.z) - Math.hypot(b[0] - G.me.x, b[1] - G.me.z))[0];
    const px = q[0] + 7, pz = q[1] + 7, h = Math.atan2(q[0] - px, q[1] - pz); G.me.x = px; G.me.z = pz; G.me.h = h; G.car.x = px; G.car.z = pz; G.car.h = h; G.car.v = 0; G.snapCam = true; await new Promise(z => setTimeout(z, 3000)); F.POOLF.t = 5; await new Promise(z => setTimeout(z, 6000)); /* rendu cloud à 1 i/s : on force le tirage des nageurs (toutes les 1,5 s de jeu) */
    const B = F.POOLF.folks.filter(f => f.baby); const nk = window.__W && window.__W().G ? 0 : 0; return { nightK: (window.__FAM().nk || 0), mode: G.mode, pools: F.POOLS.length, built: F.POOLF.built, bebes: B.length, bebesVus: B.filter(f => f.h.visible).length, nageurs: F.POOLF.folks.filter(f => !f.baby && f.h.visible).length,
      ecartBebe: B.filter(f => f.pool).map(f => +Math.hypot(f.h.position.x - f.pool[0], f.h.position.z - f.pool[1]).toFixed(2)), hauteur: B.filter(f => f.pool).map(f => +(f.h.position.y - f.pool[2]).toFixed(3)), taille: B.map(f => +f.h.scale.y.toFixed(2)) }; });
  console.log('PISCINE', JSON.stringify(pis));
  await p.screenshot({ path: out + 'piscine.png' });
  await p.evaluate(() => { const F = window.__FAM(), f = F.POOLF.folks.find(f => f.baby && f.pool); if (!f) return; const c = F.camera; window.__FAMcam = 1; });
  console.log('ERREURS', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
