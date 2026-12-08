// Bug 7 (gameplay de Thomas 7/12, 11:07 « Prototype Éclipse : intérieur éclaté au sol ») : la voiture « or » (et « minuit ») vue de près sous 6 angles + vue conducteur
// node tests/eclipse.js page_test.html out_prefix [ids]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/ecl_', ids = (process.argv[4] || 'or,minuit').split(',');
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(4000);
  for (const id of ids) {
    const info = await p.evaluate(async id => { const W = window.__W(), C = window.__CAP(), G = W.G, wait = ms => new Promise(ok => setTimeout(ok, ms)); W.P.car = id; C.setCar(id); for (let i = 0; i < 90; i++) { let tx = 0; C.carMesh.traverse(o => { if (o.isMesh && o.material && /tripo/.test(o.material.name || "")) tx = 1; }); if (tx) break; await wait(1000); C.setCar(id); } await wait(1500); const m = C.carMesh; if (!m) return { err: 'pas de voiture' };
      G.car.v = 0; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); W.creatorSetHour(13);
      // morceaux posés trop bas ou trop loin de la carrosserie
      m.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(m), sz = bb.getSize(new THREE.Vector3()); const parts = []; m.traverse(o => { if (o.isMesh) { const b2 = new THREE.Box3().setFromObject(o), c2 = b2.getCenter(new THREE.Vector3()); parts.push({ n: (o.material && o.material.name || o.name || '').slice(0, 18), y0: +(b2.min.y - m.position.y).toFixed(2), y1: +(b2.max.y - m.position.y).toFixed(2), dx: +(c2.x - m.position.x).toFixed(2), dz: +(c2.z - m.position.z).toFixed(2), v: o.visible }); } });
      return { taille: [sz.x, sz.y, sz.z].map(v => +v.toFixed(2)), n: parts.length, parts: parts.slice(0, 30) }; }, id);
    console.log(id, JSON.stringify(info));
    for (let k = 0; k < 6; k++) { const url = await p.evaluate(k => { const C = window.__CAP(), T = window.__T(), G = C.G, m = C.carMesh, a = G.car.h + k * Math.PI / 3, r = 6.5, cam = T.cam; cam.position.set(m.position.x + Math.sin(a) * r, m.position.y + 2.0, m.position.z + Math.cos(a) * r); cam.lookAt(m.position.x, m.position.y + 0.6, m.position.z); cam.updateMatrixWorld(); m.visible = true; T.renderer.render(T.scene, cam); return T.renderer.domElement.toDataURL('image/jpeg', 0.85); }, k);
      require('fs').writeFileSync(out + id + '_' + k + '.jpg', Buffer.from(url.split(',')[1], 'base64')); }
    await p.evaluate(() => { const G = window.__CAP().G; G.fpv = true; G.camView = 2; G.snapCam = true; window.__camHold = null; }); await p.waitForTimeout(4000); await p.evaluate(() => { document.querySelectorAll('#tutPad,.tut,#guide,[id^=j1]').forEach(e => e.style.display = 'none'); }); await p.screenshot({ path: out + id + '_fpv.png' }); console.log(id, 'stats volant', JSON.stringify((await p.evaluate(() => (window.__stats || []).filter(s => /volant/.test(s))))));
    await p.evaluate(() => { const G = window.__CAP().G; G.fpv = false; G.camView = 0; G.snapCam = true; });
  }
  console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
