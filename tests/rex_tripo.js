// V310.218a · Rex Tripo animé dans son enclos : clé du modèle, taille, au sol, 4 vues à 2 instants (marche), rugissement à moins de 60 m
// node tests/rex_tripo.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/rex_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(3000);
  // voiture posée à 140 m du centre de l'enclos (approche du parc : les dinosaures se chargent)
  await p.evaluate(() => { const C = window.__CAP(), G = C.G, [cx, cz] = C.REX.c, x = cx + 140, z = cz; G.car.x = x; G.car.z = z; G.car.h = Math.atan2(cx - x, cz - z); G.car.v = 0; G.snapCam = true; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); window.__W().creatorSetHour(13); });
  let key = null; for (let i = 0; i < 200; i++) { key = await p.evaluate(() => { const R = window.__CAP().REX; return R.d ? R.d.key : null; }); if (key === 'trex4') break; await p.waitForTimeout(3000); }
  await p.waitForTimeout(4000);
  const info = await p.evaluate(() => { const R = window.__CAP().REX, d = R.d, g = d.g; g.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(d.mi), sz = bb.getSize(new THREE.Vector3()); const act = d.mi.userData.act; return { key: d.key, taille: [sz.x, sz.y, sz.z].map(v => +v.toFixed(1)), pied: +(bb.min.y - g.position.y).toFixed(2), clip: act ? act.getClip().name : null, enMarche: act ? act.isRunning() : null, pw: !!d.pw }; });
  console.log('REX', JSON.stringify(info), 'clé attendue trex4 :', key);
  const shot = async (k, tag) => { const url = await p.evaluate(k => { const C = window.__CAP(), T = window.__T(), d = C.REX.d, g = d.g, cam = T.cam, a = g.rotation.y + k * Math.PI / 2, r = 95; cam.position.set(g.position.x + Math.sin(a) * r, g.position.y + 30, g.position.z + Math.cos(a) * r); cam.lookAt(g.position.x, g.position.y + 14, g.position.z); cam.updateMatrixWorld(); g.visible = true; T.renderer.render(T.scene, cam); return T.renderer.domElement.toDataURL('image/jpeg', 0.85); }, k); fs.writeFileSync(out + tag + '_' + k + '.jpg', Buffer.from(url.split(',')[1], 'base64')); };
  for (let k = 0; k < 4; k++) await shot(k, 'a'); { const url = await p.evaluate(() => { const C = window.__CAP(), T = window.__T(), d = C.REX.d, g = d.g, cam = T.cam, a = g.rotation.y + Math.PI / 2; cam.position.set(g.position.x + Math.sin(a) * 80, g.position.y + 6, g.position.z + Math.cos(a) * 80); cam.lookAt(g.position.x, g.position.y + 12, g.position.z); cam.updateMatrixWorld(); const fz = []; C.REX.d.mi.userData.toes && C.REX.d.mi.userData.toes.forEach(b => fz.push(+(b.getWorldPosition(new THREE.Vector3()).y - g.position.y).toFixed(2))); window.__toes = fz; T.renderer.render(T.scene, cam); return T.renderer.domElement.toDataURL('image/jpeg', 0.85); }); fs.writeFileSync(out + 'cote.jpg', Buffer.from(url.split(',')[1], 'base64')); console.log('ORTEILS', JSON.stringify(await p.evaluate(() => window.__toes))); } await p.waitForTimeout(3000); for (let k = 0; k < 2; k++) await shot(k, 'b');
  // rugissement : voiture posée à 40 m du Rex
  await p.evaluate(() => { const C = window.__CAP(), G = C.G, d = C.REX.d, x = d.g.position.x + 40, z = d.g.position.z; G.car.x = x; G.car.z = z; G.snapCam = true; });
  await p.waitForTimeout(4000); const roar = await p.evaluate(() => { const d = window.__CAP().REX.d, act = d.mi.userData.act; return { clip: act ? act.getClip().name : null, stats: (window.__stats || []).filter(s => /rex-rugit/.test(s)) }; }); console.log('RUGIT', JSON.stringify(roar)); await shot(1, 'roar');
  await p.waitForTimeout(8000); console.log('APRES', await p.evaluate(() => { const act = window.__CAP().REX.d.mi.userData.act; return act ? act.getClip().name : null; }));
  console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
