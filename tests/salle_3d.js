// Bug 16 · V310.211c : pendant la séance, le perso 3D fait l'exercice (curl, pompes, squat) et la jauge est en bas
// node tests/salle_3d.js page_test.html out_prefix
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/gym_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  for (const [w, h, mob] of [[1280, 720, 0], [390, 844, 1]]) {
    const ctx = await b.newContext(mob ? { viewport: { width: w, height: h }, isMobile: true, hasTouch: true } : { viewport: { width: w, height: h } }); await ctx.route(/^https?:/, r => r.abort());
    await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
    await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1');
    await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(3000);
    for (const mu of ['bras']) {
      console.log('start', mu); const r = await p.evaluate(async mu => { const W = window.__W(), G = W.G, wait = ms => new Promise(ok => setTimeout(ok, ms)); if (!G.onFoot) { G.car.v = 0; W.toggleCar(); for (let i = 0; i < 20 && !G.onFoot; i++) await wait(250); } await wait(800); W.P.muscle = mu; W.startGym(false); await wait(1200); return { mode: G.mode, g3: G.gym3d, cls: document.getElementById('screen').className }; }, mu);
      await p.screenshot({ path: out + w + '_' + mu + '_a.png' });
      const t0 = await p.evaluate(() => { const u = window.__W().meMesh ? window.__W().meMesh.userData : null; return u && u.act ? +u.act.time.toFixed(2) : null; });
      for (let k = 0; k < 14; k++) { await p.evaluate(() => { const b = document.getElementById('push'); if (b) b.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })); }); await p.waitForTimeout(120); }
      await p.waitForTimeout(600); const t1 = await p.evaluate(() => { const u = window.__W().meMesh ? window.__W().meMesh.userData : null; return u && u.act ? +u.act.time.toFixed(2) : null; });
      await p.screenshot({ path: out + w + '_' + mu + '_b.png' });
      const end = await p.evaluate(async () => { const W = window.__W(), G = W.G; for (let k = 0; k < 140 && G.mode === 'gym' && !document.getElementById('ok'); k++) { const b = document.getElementById('push'); if (b) b.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })); await new Promise(z => setTimeout(z, 60)); } const ok = document.getElementById('ok'); const res = { fin: !!ok, g3: G.gym3d, clip: W.meMesh && W.meMesh.userData.clip }; if (ok) ok.click(); await new Promise(z => setTimeout(z, 1500)); res.mode = G.mode; return res; });
      console.log(w, mu, JSON.stringify(r), 'temps du clip', t0, '→', t1, JSON.stringify(end));
    }
    console.log(w, 'erreurs', errs.length, errs.slice(0, 3).join(' | ')); await ctx.close();
  }
  await b.close(); })();
