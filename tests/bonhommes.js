// V310.223a · Bonshommes de neige Tripo autour du sapin : chargés près du sapin, taille, au sol, solides, vues à 3 m et 30 m, « pouf » au choc
// node tests/bonhommes.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/bh_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const PRE = 'const { SNW, XM, GH } = window.__SNW();'; const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1&noel=12');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(3000);
  await p.evaluate(() => { const { SNW, XM, GH } = window.__SNW(); const C = window.__CAP(), G = C.G, x = XM.X + 60, z = XM.Z; G.car.x = x; G.car.z = z; G.car.h = Math.atan2(XM.X - x, XM.Z - z); G.car.v = 0; G.snapCam = true; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); window.__W().creatorSetHour(13); });
  let n = 0; for (let i = 0; i < 120; i++) { n = await p.evaluate(() => window.__SNW().SNW.list.length); if (n === 5) break; await p.waitForTimeout(2000); }
  const info = await p.evaluate(() => { const { SNW, XM, GH } = window.__SNW(); return SNW.list.map(q => { q.g.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(q.g), sz = bb.getSize(new THREE.Vector3()); let tri = 0; q.g.traverse(o => { if (o.isMesh) tri += (o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position.count) / 3; }); return { n: q.g.name, taille: [sz.x, sz.y, sz.z].map(v => +v.toFixed(2)), sol: +(bb.min.y - GH(q.x, q.z)).toFixed(2), r: +q.r.toFixed(2), tri }; }); });
  console.log('CHARGES', n, JSON.stringify(info), );
  const shot = async (i, d, h, tag) => { const url = await p.evaluate(([i, d, h]) => { const { SNW, XM, GH } = window.__SNW(); const T = window.__T(), q = SNW.list[i], cam = T.cam, a = q.g.rotation.y; cam.position.set(q.x + Math.sin(a) * d, GH(q.x, q.z) + h, q.z + Math.cos(a) * d); cam.lookAt(q.x, GH(q.x, q.z) + 0.9, q.z); cam.updateMatrixWorld(); T.renderer.render(T.scene, cam); return T.renderer.domElement.toDataURL('image/jpeg', 0.85); }, [i, d, h]); fs.writeFileSync(out + tag + '.jpg', Buffer.from(url.split(',')[1], 'base64')); };
  for (let i = 0; i < n; i++) await shot(i, i >= 3 ? 9 : 3, i >= 3 ? 2.2 : 1.4, 'p3m_' + i); await shot(0, 30, 6, 'p30m');
  { const url = await p.evaluate(() => { const { SNW, XM, GH } = window.__SNW(); const T = window.__T(), cam = T.cam; cam.position.set(XM.X + 30, GH(XM.X, XM.Z) + 14, XM.Z + 30); cam.lookAt(XM.X, GH(XM.X, XM.Z) + 3, XM.Z); cam.updateMatrixWorld(); T.renderer.render(T.scene, cam); return T.renderer.domElement.toDataURL('image/jpeg', 0.85); }); fs.writeFileSync(out + 'sapin.jpg', Buffer.from(url.split(',')[1], 'base64')); }
  // solide : la voiture fonce sur le 1er bonhomme
  const r = await p.evaluate(async () => { const { SNW, XM, GH } = window.__SNW(); const G = window.__CAP().G, q = SNW.list[0], a = Math.atan2(q.x - XM.X, q.z - XM.Z), x = q.x + Math.sin(a) * 14, z = q.z + Math.cos(a) * 14; G.car.x = x; G.car.z = z; G.car.h = Math.atan2(q.x - x, q.z - z); G.car.v = 0; G.snapCam = true; window.__auto = () => ({ fwd: 1, side: 0, brake: false }); let dmin = 99; for (let k = 0; k < 60; k++) { await new Promise(r => setTimeout(r, 150)); dmin = Math.min(dmin, Math.hypot(G.car.x - q.x, G.car.z - q.z)); } window.__auto = () => ({ fwd: 0, side: 0, brake: true }); return { dmin: +dmin.toFixed(2), r: q.r }; });
  console.log('SOLIDE', JSON.stringify(r), r.dmin > r.r ? 'ok (la voiture ne traverse pas)' : 'ÉCHEC (traversé)');
  console.log('STATS', JSON.stringify((await p.evaluate(() => window.__stats || [])).filter(s => /bonhomme/.test(s))));
  console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
