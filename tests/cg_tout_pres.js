// V310.163 · le 1er client tout près dès le départ (plateformes) : distance voiture → client à l'annonce, sur un zip de porte lancé tel quel
// node tests/cg_tout_pres.js dossier_du_zip sortie_ [tel]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const dir = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/tp_', tel = process.argv[4] === 'tel';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true } : { viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + dir + '/index.html?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 });
  await p.waitForFunction(() => { const W = window.__W && window.__W(); return W && W.G.mission && W.G.mission.r3; }, null, { timeout: 300000 });
  const r = await p.evaluate(() => { const G = window.__W().G, M = G.mission, c = G.onFoot ? G.me : G.car; return { d: Math.round(Math.hypot(M.dx - c.x, M.dz - c.z)), stats: (window.__stats || []).filter(s => /r3-client/.test(s)) }; });
  console.log('CLIENT', JSON.stringify(r)); await p.waitForTimeout(4000); await p.screenshot({ path: out + 'depart.png', timeout: 120000 }).catch(() => {});
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
