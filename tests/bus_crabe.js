// Bug 17 (gameplay de Thomas, 7/12 18:20) · « Bus : on peut se déplacer de côté comme en crabe »
// Prend un bus de la circulation, roule en tournant, et compare : sens du déplacement, cap du jeu (G.car.h) et axe long du modèle 3D.
// node tests/bus_crabe.js page_test.html out_prefix   (page : tools/mk_test_page.py + crochet __T de tests/mkt.sh)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/bus_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 });
  await p.waitForTimeout(4000);
  const r = await p.evaluate(async () => { const T = window.__T(), W = window.__W(), G = T.G, wait = ms => new Promise(ok => setTimeout(ok, ms));
    try { const g = document.getElementById('guide'); if (g) g.remove(); } catch (e) {}
    let bus = null; for (let k = 0; k < 60 && !bus; k++) { bus = T.traffic.find(a => a.bus && a.mesh); if (!bus) await wait(1000); }
    if (!bus) return { err: 'pas de bus', n: T.traffic.length };
    if (!G.onFoot) { G.car.v = 0; T.toggleCar(); for (let i = 0; i < 20 && !G.onFoot; i++) await wait(250); }
    G.me.x = bus.x + 3; G.me.z = bus.z; T.finishEnter({ traffic: true, r: bus, kind: 'voiture' }); await wait(500);
    const m = T.carMesh, key = (() => { let k = ''; m.traverse(o => { if (!k && o.userData && o.userData.key) k = o.userData.key; }); return k; })();
    // axe long du modèle dans le repère de carMesh
    m.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(m.matrixWorld).invert(), bb = new THREE.Box3(), v = new THREE.Vector3();
    m.traverse(o => { if (o.isMesh && o.geometry && o.geometry.attributes.position) { const pa = o.geometry.attributes.position, mm = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld); for (let i = 0; i < pa.count; i += 7) { v.fromBufferAttribute(pa, i).applyMatrix4(mm); bb.expandByPoint(v); } } });
    const sz = bb.getSize(new THREE.Vector3()), ctr = bb.getCenter(new THREE.Vector3());
    const samples = []; const run = async (fwd, side, ms) => { window.__auto = () => ({ fwd, side, brake: false }); const t0 = performance.now(); let lx = G.car.x, lz = G.car.z; while (performance.now() - t0 < ms) { await wait(250); const dx = G.car.x - lx, dz = G.car.z - lz, d = Math.hypot(dx, dz); if (d > 0.3) { const mv = Math.atan2(dx, dz); let e = mv - G.car.h; e = Math.atan2(Math.sin(e), Math.cos(e)); let em = mv - m.rotation.y; em = Math.atan2(Math.sin(em), Math.cos(em)); samples.push({ fwd, side, v: +G.car.v.toFixed(1), d: +d.toFixed(2), ecartCap: +(e * 57.3).toFixed(1), ecartModele: +(em * 57.3).toFixed(1) }); } lx = G.car.x; lz = G.car.z; } };
    await run(1, 0, 3000); await run(1, 1, 3000); await run(1, -1, 3000); await run(0, 1, 2000); await run(-1, 1, 2500); await run(1, 0.25, 25000); await run(1, -0.25, 15000);
    window.__auto = () => ({ fwd: 0, side: 0, brake: true });
    const worst = samples.reduce((a, s) => Math.max(a, Math.abs(s.ecartCap) > 90 ? 180 - Math.abs(s.ecartCap) : Math.abs(s.ecartCap)), 0);
    return { key, ride: G.ride.kind, big: (() => { try { return W.bigRide ? W.bigRide() : null; } catch (e) { return null; } })(), taille: [+sz.x.toFixed(2), +sz.y.toFixed(2), +sz.z.toFixed(2)], centre: [+ctr.x.toFixed(2), +ctr.z.toFixed(2)], worst, n: samples.length, crabe: samples.filter(s => Math.abs(s.ecartCap) > 15 && Math.abs(s.ecartCap) < 165).slice(0, 30), vmax: Math.max(...samples.map(s => s.v)) };
  });
  await p.screenshot({ path: out + 'fin.png' });
  console.log(JSON.stringify(r, null, 0)); console.log('erreurs', errs.length, errs.slice(0, 3).join(' | '));
  await b.close(); })();
