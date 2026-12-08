// V310.226a · Camions Tripo : camion de pompiers de la ville (firetruck4) et citerne de l'incendie (assets/3d/citerne.glb) · vues et tailles
// node tests/camions.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/cam_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(3000);
  for (let i = 0; i < 60; i++) { if (await p.evaluate(() => !!window.__FIRE().MODELS.firetruck4)) break; await p.waitForTimeout(2000); }
  const tr = await p.evaluate(() => { const { makeCar, MODELS } = window.__FIRE(), G = window.__CAP().G, T = window.__T(); window.__auto = () => ({ fwd: 0, side: 0, brake: true }); window.__W().creatorSetHour(13); const m = makeCar({ id: 'trafic', color: 0xd8202a }, { model: 'firetruck', keepPaint: true }); const x = G.car.x + 14, z = G.car.z; m.position.set(x, G.car.y || 0, z); T.scene.add(m); window.__trk = m; m.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(m), sz = bb.getSize(new THREE.Vector3()); return { charge: !!MODELS.firetruck4, cle: m.userData.key, taille: [sz.x, sz.y, sz.z].map(v => +v.toFixed(1)) }; });
  console.log('POMPIERS', JSON.stringify(tr));
  const shot = async (obj, d, h, a, tag) => { const url = await p.evaluate(([d, h, a, obj]) => { const T = window.__T(), o = obj === 'trk' ? window.__trk : window.__FIRE().FIRE.tank, cam = T.cam, c = new THREE.Box3().setFromObject(o).getCenter(new THREE.Vector3()); cam.position.set(c.x + Math.sin(a) * d, c.y + h, c.z + Math.cos(a) * d); cam.lookAt(c.x, c.y, c.z); cam.updateMatrixWorld(); T.renderer.render(T.scene, cam); return T.renderer.domElement.toDataURL('image/jpeg', 0.85); }, [d, h, a, obj]); fs.writeFileSync(out + tag + '.jpg', Buffer.from(url.split(',')[1], 'base64')); };
  await shot('trk', 16, 4, 0.6, 'pompiers_a'); await shot('trk', 16, 4, 2.6, 'pompiers_b');
  const f = await p.evaluate(() => { const { FIRE, fireStart } = window.__FIRE(); let ok = false; try { ok = fireStart(true); } catch (e) { return 'erreur ' + e.message; } return { ok, tank: !!FIRE.tank }; }); console.log('FEU', JSON.stringify(f));
  for (let i = 0; i < 20; i++) { if (await p.evaluate(() => { const g = window.__FIRE().FIRE.tank; return !!(g && g.userData.cit3); })) break; await p.waitForTimeout(2000); }
  const ci = await p.evaluate(() => { const F = window.__FIRE().FIRE, g = F.tank; if (!g) return null; g.updateMatrixWorld(true); const w = g.userData.cit3; const bb = new THREE.Box3().setFromObject(w || g), sz = bb.getSize(new THREE.Vector3()); return { tripo: !!w, taille: [sz.x, sz.y, sz.z].map(v => +v.toFixed(1)), sol: +(bb.min.y - g.position.y).toFixed(2), boitesVisibles: g.children.filter(o => !o.userData.cit3 && o.visible).length }; });
  console.log('CITERNE', JSON.stringify(ci)); if (ci) { await shot('tank', 14, 4, 0.5, 'citerne_a'); await shot('tank', 14, 4, 2.5, 'citerne_b'); }
  console.log('STATS', JSON.stringify((await p.evaluate(() => window.__stats || [])).filter(s => /citerne|feu-/.test(s))));
  console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
