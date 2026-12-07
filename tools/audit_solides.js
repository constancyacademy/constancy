// t06 · AUDIT DES SOLIDES (V310.206b) : charge le jeu, construit toutes les zones, puis pour chaque zone liste les objets de plus de 1,5 m
// (mesurés au pied par la machinerie SOLC) qui n'ont AUCUN solide sous leur pied, et vérifie qu'aucune route ne passe dans un solide posé.
// Usage : node tools/audit_solides.js page_de_test.html [sortie.json]
// La page de test = index.html + window.__CAP (hooks de capture) + zones construites sans attendre l'arrêt (voir tools/ba_jobs.py)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/audit_solides.json';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 640, height: 360 } }); await ctx.route(/^https?:/, r => r.abort());
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1', { timeout: 300000 });
  for (let k = 0; k < 900; k++) { await p.waitForTimeout(1000); const st = await p.evaluate(() => { try { return !!window.__zonesPretes && !!window.__SOLC; } catch (e) { return false; } }); if (st) break; if (k % 30 === 0) console.log('attente', k); }
  await p.waitForTimeout(3000);
  for (let k = 0; k < 300; k++) { const q = await p.evaluate(() => { const S = window.__SOLC; return S ? (S.q ? S.q.length - S.qi : 0) + (S.on ? 1 : 0) : 0; }); if (!q) break; if (k % 20 === 0) console.log('file des solides', q); await p.waitForTimeout(1000); } /* V310.206l : solides calculés en différé */
  const r = await p.evaluate(() => {
    const S = window.__SOLC, W = Object.assign({}, window.__W(), window.__SOLT()), res = { n: S.n, by: S.by, zones: {}, traverse: { pied: [0, 0], voiture: [0, 0], ex: [] } };
    const propAt = (x, z) => { const l = W.PROPC.get(Math.floor(x / 16) + ',' + Math.floor(z / 16)) || []; return l.some(e => Math.hypot(e[0] - x, e[1] - z) < e[2] + 0.05); };
    const covered = (x, z) => { if (propAt(x, z)) return true; const o = { x, z }; try { W.collide0Terrain(o); } catch (e) {} return Math.hypot(o.x - x, o.z - z) > 0.05; };
    for (const c of S.cand) { const z = res.zones[c.z] || (res.zones[c.z] = { objets: 0, solides: 0, suspendus_ou_grands: 0, sur_route: 0, sans_solide: 0, ex: [] }); z.objets++; if (c.ok === 1) { z.solides++; if (!covered(c.x, c.gz)) { z.sans_solide++; if (z.ex.length < 6) z.ex.push([Math.round(c.x), Math.round(c.gz), +c.w.toFixed(1), +c.d.toFixed(1), +c.h.toFixed(1)]); } } else if (c.ok === -1) z.sur_route++; else z.suspendus_ou_grands++; }
    // traversée : on fonce 3 s droit sur 30 solides tirés au hasard (pas de 1/60 s, collision du jeu à chaque pas), à pied (6 m/s) et en voiture (14 m/s = 50 km/h)
    const sol = S.cand.filter(c => c.ok === 1); let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    const run = (c, car, v) => { const a = rnd() * 6.283, d0 = Math.max(c.w, c.d) / 2 + 6, sx = c.x + Math.cos(a) * d0, sz = c.gz + Math.sin(a) * d0, ux = -Math.cos(a), uz = -Math.sin(a); const o = car ? W.G.car : { x: 0, z: 0 }, save = car ? [o.x, o.z, W.G.onFoot] : null; if (car) W.G.onFoot = false; o.x = sx; o.z = sz; let md = 1e9; for (let t = 0; t < 180; t++) { o.x += ux * v / 60; o.z += uz * v / 60; try { if (car && W.collideCar) W.collideCar(o, 2.2); else { const pr = W.PROPC.get(Math.floor(o.x / 16) + ',' + Math.floor(o.z / 16)) || []; for (const e of pr) { const dx = o.x - e[0], dz = o.z - e[1], d = Math.hypot(dx, dz), m = 0.55 + e[2]; if (d < m && d > 0.001) { o.x = e[0] + dx / d * m; o.z = e[1] + dz / d * m; } } W.collide0Terrain(o); } } catch (e) {} md = Math.min(md, Math.hypot(o.x - c.x, o.z - c.gz)); }
      const along = (o.x - c.x) * ux + (o.gz === undefined ? (o.z - c.gz) * uz : 0); const crossed = md < Math.min(c.w, c.d) * 0.25; /* traversé = le centre de l'objet a été atteint (glisser autour d'un poteau n'est pas traverser) */ if (car) { W.G.car.x = save[0]; W.G.car.z = save[1]; W.G.onFoot = save[2]; } return crossed; };
    for (let k = 0; k < 30 && sol.length; k++) { const c = sol[Math.floor(rnd() * sol.length)]; const f = run(c, false, 6), v = run(c, true, 14); res.traverse.pied[f ? 1 : 0]++; res.traverse.voiture[v ? 1 : 0]++; if ((f || v) && res.traverse.ex.length < 8) res.traverse.ex.push([c.z, Math.round(c.x), Math.round(c.gz), +c.w.toFixed(1), +c.d.toFixed(1), f ? 'pied' : '', v ? 'voiture' : '']); }
    return res;
  });
  r.pageErrors = errs.slice(0, 10);
  fs.writeFileSync(out, JSON.stringify(r, null, 1)); console.log(JSON.stringify(r, null, 1).slice(0, 4000));
  await b.close();
})();
