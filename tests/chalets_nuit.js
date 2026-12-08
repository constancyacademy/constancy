// V310.230 · Chalets de Noël la nuit : lueur, vapeur du chocolat chaud, passant devant chaque chalet · vues de nuit et de jour
// node tests/chalets_nuit.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/cn_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1&noel=12'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(3000);
  await p.evaluate(() => { const { XM } = window.__SNW(), G = window.__CAP().G; G.car.x = XM.X + 40; G.car.z = XM.Z; G.car.v = 0; G.snapCam = true; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); window.__W().creatorSetHour(21); });
  for (let i = 0; i < 60; i++) { if (await p.evaluate(() => (window.__SNW().SNW.night || []).length === 2)) break; await p.waitForTimeout(2000); } await p.waitForTimeout(3000);
  const st = await p.evaluate(() => (window.__SNW().SNW.night || []).map(it => ({ k: it.k, on: it.on, items: it.items.length, passant: !!it.who, vapeur: it.steam.length })));
  console.log('NUIT', JSON.stringify(st));
  const shot = async (tag) => { const urls = await p.evaluate(() => { const { SNW, GH } = window.__SNW(), T = window.__T(), cam = T.cam, out = []; SNW.list.filter(q => /chalet/.test(q.g.name)).forEach(q => { const a = q.g.rotation.y, d = 8; cam.position.set(q.x + Math.sin(a) * d, GH(q.x, q.z) + 2.2, q.z + Math.cos(a) * d); cam.lookAt(q.x, GH(q.x, q.z) + 1.4, q.z); cam.updateMatrixWorld(); T.renderer.render(T.scene, cam); out.push(T.renderer.domElement.toDataURL('image/jpeg', 0.85)); }); return out; }); urls.forEach((u, i) => fs.writeFileSync(out + tag + '_' + i + '.jpg', Buffer.from(u.split(',')[1], 'base64'))); };
  await shot('nuit'); await p.evaluate(() => window.__W().creatorSetHour(13)); await p.waitForTimeout(2500);
  console.log('JOUR', JSON.stringify(await p.evaluate(() => (window.__SNW().SNW.night || []).map(it => it.on)))); await shot('jour');
  console.log('STATS', JSON.stringify((await p.evaluate(() => window.__stats || [])).filter(s => /chalets|bonhomme/.test(s)))); console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
