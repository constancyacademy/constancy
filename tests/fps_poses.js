// V310.161 (sprint 2/12, 60 i/s au départ) · contrôle : appels de dessin et triangles AILLEURS qu'au départ (4 directions × 4 lieux), avant/après · aucune vue ne doit empirer
// Usage : flock /tmp/constancy-test.lock node tests/fps_poses.js <page mkt> <save.json> <préfixe des captures> [largeur hauteur]
//   page construite avec : sh /home/claude/work/mkt.sh <copie.html> <sortie.html>   ·   save.json : partie du Jour 1 juste après le rêve (tools/save.json)
// Sur la machine cloud (rendu logiciel, ~1 i/s) les images par seconde ne valent rien : on compare les appels de dessin, les triangles,
// et le temps des images (requestAnimationFrame) seulement avant/après sur la même machine
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const page = path.resolve(process.argv[2]), save = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')), out = process.argv[4] || '/tmp/fpsd_';
  const W = +(process.argv[5] || 390), H = +(process.argv[6] || 844), mob = W < 700, t0 = Date.now(), T = () => Math.round((Date.now() - t0) / 1000) + 's';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: W, height: H }, isMobile: mob, hasTouch: mob, deviceScaleFactor: 1 }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(s => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); try { if (!sessionStorage.getItem('lx')) { for (const k in s) localStorage.setItem(k, s[k]); sessionStorage.setItem('lx', '1'); } } catch (e) {}
    // temps des images : intervalle entre deux requestAnimationFrame et durée du code de l'image, enregistrés pendant les 20 premières secondes de jeu
    window.__fr = { on: false, t: [], js: [] }; const raf = window.requestAnimationFrame.bind(window);
    window.requestAnimationFrame = cb => raf(t => { const F = window.__fr; if (!F.on) return cb(t); const a = performance.now(); if (F.last) F.t.push(a - F.last); F.last = a; cb(t); F.js.push(performance.now() - a); }); }, save);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&autostart=1');
  let playT = 0, ready = false;
  for (let k = 0; k < 500; k++) { await p.waitForTimeout(1000); const st = await p.evaluate(() => { try { const G = window.__W().G; const c = document.getElementById('cont'); if (c && c.offsetParent && !window.__lxc) { window.__lxc = 1; setTimeout(() => c.click(), 10); } const w = document.getElementById('wgo'); if (w) w.click(); if (/^(play|guide)$/.test(G.mode) && !window.__fr.on && !window.__fr.done) { /* départ : sur la place de l'appartement (comme un nouveau joueur, et comme tests/dessins.js), guide fermé */ const g = document.getElementById('guide'); if (g) g.remove(); G.mode = 'play'; const H = window.__W().LM.home; G.car.x = H.x; G.car.z = H.z; G.car.h = Math.PI / 2; G.car.v = 0; G.snapCam = true; window.__fr.on = true; window.__fr.t0 = performance.now(); } if (window.__fr.on && performance.now() - window.__fr.t0 > 20000) { window.__fr.on = false; window.__fr.done = true; } return G.mode + '|' + !!window.__zonesPretes + '|' + !!window.__fr.done; } catch (e) { return 'x'; } });
    if (!playT && /^play/.test(st)) { playT = Date.now(); console.log('en jeu', T()); }
    if (/\|true\|/.test(st) && !ready) { ready = true; console.log('zones prêtes', T()); }
    if (/^(play|guide)\|true\|true/.test(st)) break; }
  await p.evaluate(() => { const W = window.__W(), G = W.G; const g = document.getElementById('guide'); if (g) g.remove(); G.mode = 'play'; try { W.creatorSetHour(21); } catch (e) {} G.wxForce = 0; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); });
  const LM = await p.evaluate(() => { const L = window.__W().LM; return { depart: [L.home.x, L.home.z], centre: [0, 0], depot: [L.depot.x, L.depot.z], salle: [L.gym.x, L.gym.z] }; });
  const tot = {};
  for (const [nm, [x, z]] of Object.entries(LM)) for (let q = 0; q < 4; q++) {
    await p.evaluate(([x, z, h]) => { const G = window.__W().G; G.car.x = x; G.car.z = z; G.car.h = h; G.car.v = 0; G.snapCam = true; }, [x, z, q * Math.PI / 2]); await p.waitForTimeout(3500);
    const r = await p.evaluate(() => { const X = window.__X(), T = window.__T(), R = T.renderer; try { T.cullChunks(); } catch (e) {} const ar = R.info.autoReset; R.info.autoReset = false; R.info.reset(); R.render(X.scene, T.cam); const o = [R.info.render.calls, Math.round(R.info.render.triangles / 1000)]; R.info.autoReset = ar; return o; });
    console.log('VUE', nm, q * 90 + '°', r[0], 'appels', r[1] + 'k tri'); const t = tot[nm] || (tot[nm] = [0, 0]); t[0] += r[0] / 4; t[1] += r[1] / 4; }
  console.log('MOYENNES', JSON.stringify(Object.fromEntries(Object.entries(tot).map(([k, v]) => [k, Math.round(v[0]) + ' appels / ' + Math.round(v[1]) + 'k tri']))));
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none');
  await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
