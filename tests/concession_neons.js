// V310.167 · néons de la Concession : l'éclat tourne autour des socles et les anneaux pulsent · 2 captures à 1 s d'écart, devant la vitrine
// node tests/concession_neons.js page_test.html sortie_   (page avec window.__SRC = () => SHOWROOM_C, jamais publiée)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/cn_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  const info = await p.evaluate(() => { const S = window.__SRC(), G = window.__W().G; if (!S.chase) return { chase: 0 }; const c = S.chase[0]; G.onFoot = true; G.me.x = c.position.x; G.me.z = S.fz + 3; G.me.h = Math.PI; G.car.v = 0; G.snapCam = true; return { chase: S.chase.length, ring: !!S.ringM }; });
  console.log('NEONS', JSON.stringify(info)); await p.waitForTimeout(6000);
  const r1 = await p.evaluate(() => { const S = window.__SRC(); return { rz: +S.chase[0].rotation.z.toFixed(2), col: S.ringM.color.getHexString() }; }); await p.screenshot({ path: out + '1.png' });
  await p.waitForTimeout(1500); const r2 = await p.evaluate(() => { const S = window.__SRC(); return { rz: +S.chase[0].rotation.z.toFixed(2), col: S.ringM.color.getHexString() }; }); await p.screenshot({ path: out + '2.png' });
  console.log('ANIM', JSON.stringify([r1, r2])); console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
