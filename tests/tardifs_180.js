// V310.180 : les 6 modèles passés après l'entrée en jeu arrivent bien (hélico dans le ciel, avions de ligne à l'aéroport, chars et avions de chasse remplacés sur place, postes de maîtres-nageurs, food truck)
// node tests/tardifs_180.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/td_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  const S = () => p.evaluate(() => { const W = window.__W(), T = window.__T(), M = W.MODELS, R = T.rentals; const k = n => R.filter(r => r.kind === n);
    const real = n => k(n).filter(r => { let box = false, c = 0; r.mesh.traverse(o => { if (o.isMesh) { c++; const g = o.geometry; if (g && g.type === 'BoxGeometry' && g.parameters && ((g.parameters.width === 3.6 && g.parameters.depth === 8) || (g.parameters.width === 2 && g.parameters.depth === 15))) box = true; } }); return c > 0 && !box; }).length;
    return { mode: W.G.mode, modeles: ['dog', 'shark', 'dolphin', 'tank', 'jet', 'heli', 'plane_liner', 'lifeguard', 'taco3'].filter(x => M[x]).join(','), heli: !!W.life.heli, dogs: (W.life.dogs || []).length, sharks: (W.life.sharks || []).length, airbus: k('airbus').length, tank: k('tank').length + '/' + real('tank'), chasse: k('chasse').length + '/' + real('chasse') }; });
  let s0 = null; for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') { s0 = await S(); break; } }
  console.log('ENTRÉE EN JEU', JSON.stringify(s0));
  let s = s0; for (let k = 0; k < 80; k++) { await p.waitForTimeout(3000); s = await S(); if (s.heli && s.airbus >= 4 && /taco3/.test(s.modeles) && s.dogs > 0 && s.sharks > 0) break; }
  console.log('APRÈS', JSON.stringify(s));
  const lf = await p.evaluate(() => { const W = window.__W(); let n = 0; W.scene ? 0 : 0; try { window.__T().scene.traverse(o => { if (o.userData && o.userData.mk === 'lifeguard') n++; }); } catch (e) {} return n; });
  const ok = s.heli && s.airbus >= 4 && /dog.*shark.*dolphin.*tank.*jet.*heli.*plane_liner.*lifeguard.*taco3/.test(s.modeles) && s.dogs > 0 && s.sharks > 0 && s.tank.split('/')[0] === s.tank.split('/')[1] && s.chasse.split('/')[0] === s.chasse.split('/')[1];
  console.log(ok ? 'OK   les 6 modèles arrivés et posés' : 'ÉCHEC modèles tardifs');
  await p.evaluate(() => { const W = window.__W(), G = W.G, h = W.life.heli; if (h) { G.car.x = h.mesh.position.x + 40; G.car.z = h.mesh.position.z + 60; G.snapCam = true; } }); await p.waitForTimeout(5000); await p.screenshot({ path: out + 'heli.png' });
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); process.exit(ok && !errs.length ? 0 : 1); })();
