// V310.161 (sprint 2/12, 60 i/s au départ) · appels de dessin, triangles et temps des images AU POINT DE DÉPART, avant/après sur la même machine
// Usage : flock /tmp/constancy-test.lock node tests/fps_depart.js <page mkt> <save.json> <préfixe des captures> [largeur hauteur]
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
  // temps des images sur les 20 premières secondes de jeu
  const fr = await p.evaluate(() => { const F = window.__fr, q = (a, k) => { const s = a.slice().sort((x, y) => x - y); return s.length ? +s[Math.min(s.length - 1, Math.floor(s.length * k))].toFixed(1) : 0; }, av = a => a.length ? +(a.reduce((s, x) => s + x, 0) / a.length).toFixed(1) : 0; return { images: F.t.length + 1, ips: +(F.t.length / Math.max(1, F.t.reduce((s, x) => s + x, 0)) * 1000).toFixed(2), msMoy: av(F.t), msMed: q(F.t, 0.5), ms95: q(F.t, 0.95), jsMoy: av(F.js), js95: q(F.js, 0.95) }; });
  console.log('IMAGES_20S', JSON.stringify(fr));
  // même instant pour les deux versions : 21 h, pas de pluie, voiture au point de départ, caméra recalée
  await p.evaluate(() => { const W = window.__W(), T = window.__T(), G = W.G; const g = document.getElementById('guide'); if (g) g.remove(); document.querySelectorAll('.tour,.coach,#coach').forEach(e => e.remove()); if (G.onFoot && G.parked) { G.inside = false; try { T.finishEnter({ own: true }); } catch (e) {} } try { W.creatorSetHour(21); } catch (e) {} G.wxForce = 0; try { if (W.WX) { W.WX.rain = 0; W.WX.wet = 0; } } catch (e) {} const Hm = W.LM.home; G.car.x = Hm.x; G.car.z = Hm.z; G.car.h = Math.PI / 2; G.car.speed = 0; G.car.v = 0; G.snapCam = true; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); });
  await p.waitForTimeout(6000);
  const r = await p.evaluate(() => { const X = window.__X(), T = window.__T(), W = window.__W(), G = W.G, scene = X.scene, cam = T.cam, R = T.renderer; try { T.cullChunks(); } catch (e) {}
    const ar = R.info.autoReset; R.info.autoReset = false; R.info.reset(); R.render(scene, cam); const calls = R.info.render.calls, tri = R.info.render.triangles; R.info.autoReset = ar;
    return { appels: calls, ktri: Math.round(tri / 1000), lots: X.CHUNKS.length, cam: cam.position.toArray().map(Math.round), voiture: [Math.round(G.car.x), Math.round(G.car.z)], mem: performance.memory ? Math.round(performance.memory.usedJSHeapSize / 1048576) : 0, icul: window.__icul ? window.__icul() : null }; });
  console.log('DEPART', JSON.stringify(r));
  // appels comptés image par image pendant 10 s (ce que montre ?fps=1 : dernier rendu de l'image)
  const per = await p.evaluate(async () => { const R = window.__T().renderer, rr = R.render.bind(R), A = []; R.render = (s, c) => { rr(s, c); if (c === window.__T().cam) A.push([R.info.render.calls, R.info.render.triangles]); }; await new Promise(f => setTimeout(f, 10000)); R.render = rr; const av = k => A.length ? Math.round(A.reduce((s, x) => s + x[k], 0) / A.length) : 0; return { rendus: A.length, appelsMoy: av(0), appelsMax: A.reduce((m, x) => Math.max(m, x[0]), 0), ktriMoy: Math.round(av(1) / 1000) }; });
  console.log('PAR_IMAGE', JSON.stringify(per));
  await p.evaluate(() => { window.__W().G.snapCam = true; }); await p.waitForTimeout(2500);
  await p.screenshot({ path: out + W + 'x' + H + '.png', timeout: 240000 });
  // même vue de jour (13 h) : l'horizon et le brouillard de jour (plus proche) se voient mieux
  await p.evaluate(() => { const W = window.__W(); try { if (W.P) W.P.nightStart = 0; /* Jour 1 : la partie démarre de nuit et l'heure créateur reste la nuit, on lève ce verrou pour la capture de jour (test seulement) */ W.creatorSetHour(13); } catch (e) {} W.G.snapCam = true; }); await p.waitForTimeout(6000);
  const rj = await p.evaluate(() => { const X = window.__X(), T = window.__T(), R = T.renderer; try { T.cullChunks(); } catch (e) {} const ar = R.info.autoReset; R.info.autoReset = false; R.info.reset(); R.render(X.scene, T.cam); const o = { appels: R.info.render.calls, ktri: Math.round(R.info.render.triangles / 1000), brouillard: X.scene.fog ? Math.round(X.scene.fog.far) : 0 }; R.info.autoReset = ar; return o; });
  console.log('DEPART_JOUR', JSON.stringify(rj));
  await p.screenshot({ path: out + W + 'x' + H + '_jour.png', timeout: 240000 });
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none');
  await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
