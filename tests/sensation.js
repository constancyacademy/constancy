// V310.233a · sensation de conduite : accélération (recul + angle), tremblement à haute vitesse, choc (secousse + roulis), mini-carte en 3D · 0 erreur · captures
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + path.resolve(process.argv[2]) + '?portail=cg&nostat=1&noprologue=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(2500);
  const fov0 = await p.evaluate(() => window.__T().cam.fov);
  await p.evaluate(() => { const G = window.__CAP().G; window.__auto = () => ({ fwd: 1, side: 0, brake: false }); G.__boost = setInterval(() => { G.car.v = Math.min(44, Math.max(G.car.v, 10) + 0.5); G.car.acc = 7; }, 16); });
  await p.waitForTimeout(6000);
  const a = await p.evaluate(() => { const S = window.__SENS().SENS; return { acc: +S.acc.toFixed(2), fov: +window.__T().cam.fov.toFixed(1), mm: (document.getElementById('minimap') || {}).style.transform, kmh: Math.round(window.__CAP().G.car.v * 3.6) }; });
  await p.screenshot({ path: '/tmp/sens_vite.jpg', quality: 70 });
  await p.evaluate(() => window.__SENS().sensBump(0.9)); await p.waitForTimeout(120); const w = await p.evaluate(() => +window.__SENS().SENS.wob.toFixed(2)); await p.screenshot({ path: '/tmp/sens_choc.jpg', quality: 70 });
  await p.evaluate(() => { const G = window.__CAP().G; clearInterval(G.__boost); G.car.v = 0; G.car.acc = 0; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); }); await p.waitForTimeout(4000);
  const z = await p.evaluate(() => { const S = window.__SENS().SENS; return { acc: +S.acc.toFixed(2), wob: +S.wob.toFixed(3), fov: +window.__T().cam.fov.toFixed(1), mm: (document.getElementById('minimap') || {}).style.transform }; });
  console.log('fov0', fov0, 'VITE', JSON.stringify(a), 'CHOC wob', w, 'ARRET', JSON.stringify(z), 'stats', JSON.stringify((await p.evaluate(() => window.__stats || [])).filter(s => /secousse|flou/.test(s))), 'erreurs', errs.length, errs.slice(0, 2).join(' | '));
  await b.close(); })();
