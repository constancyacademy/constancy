// V310.183 : voitures de luxe après l'entrée en jeu · la Concession remplace les versions simples sur place, vignettes refaites · page de test avec window.__SH (jamais publiée)
// node tests/luxe_183.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/lx_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  const S = () => p.evaluate(() => { const X = window.__SH(), M = window.__W().MODELS; return { modeles: ['car_or', 'car_minuit', 'car_gt', 'car_hyper'].filter(k => M[k]).join(','), late: X.LATEL.keys.filter(k => /^car_/.test(k)).join(','), show: X.SHOWROOM.map(c => (c.userData.carId || '?') + ':' + c.uuid.slice(0, 4)), snap: Object.keys(X.snapCache).filter(k => /^car-/.test(k)) }; });
  let s0 = null; for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') { s0 = await S(); break; } }
  console.log('ENTRÉE EN JEU', JSON.stringify(s0));
  /* une vignette du téléphone demandée avant l'arrivée : elle doit être refaite ensuite */ await p.evaluate(() => { const X = window.__SH(); try { X.snapshot('car-gt', () => X.makeCar(X.CARS.find(c => c.id === 'gt')), 220, 140, 0.75); } catch (e) {} });
  const snap0 = await p.evaluate(() => window.__SH().snapCache['car-gt'] || '');
  let s = s0; for (let k = 0; k < 80; k++) { await p.waitForTimeout(3000); s = await S(); if (s.modeles.split(',').length === 4) break; } await p.waitForTimeout(3000); s = await S();
  console.log('APRÈS', JSON.stringify(s));
  const changed = s.show.filter((x, i) => x !== s0.show[i]).map(x => x.split(':')[0]);
  const ok1 = /car_or/.test(s0.late) && /car_minuit/.test(s0.late) && /car_gt/.test(s0.late) && /car_hyper/.test(s0.late) && !s0.modeles;
  const ok2 = s.modeles.split(',').length === 4 && ['or', 'minuit', 'gt', 'hyper'].every(id => changed.includes(id)) && changed.length === 4;
  const ok3 = !s.snap.includes('car-gt') || (await p.evaluate(() => window.__SH().snapCache['car-gt'] || '')) !== snap0;
  console.log(ok1 ? 'OK   les 4 voitures de luxe ne sont pas chargées avant l\'entrée en jeu' : 'ÉCHEC chargées avant');
  console.log(ok2 ? 'OK   les 4 voitures de la Concession remplacées sur place (' + changed.join(', ') + ')' : 'ÉCHEC remplacement ' + JSON.stringify(changed));
  console.log(ok3 ? 'OK   vignette du téléphone refaite' : 'ÉCHEC vignette gardée en version simple');
  await p.evaluate(() => { const X = window.__SH(), G = window.__W().G, c = X.SHOWROOM.find(c => c.userData.carId === 'gt'); if (c) { G.car.x = c.position.x + 9; G.car.z = c.position.z + 9; G.snapCam = true; } }); await p.waitForTimeout(5000); await p.screenshot({ path: out + 'concession.png' });
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); process.exit(ok1 && ok2 && ok3 && !errs.length ? 0 : 1); })();
