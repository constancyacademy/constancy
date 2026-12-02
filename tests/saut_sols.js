// V310.155 · sauts en vue première personne (courbe de la caméra relevée image par image, sans cassure) + sons selon le sol (window.__surf sur des points connus)
// node tests/saut_sols.js http://127.0.0.1:PORT/index.html sortie_   (zip cg construit avec window.__J1X et window.__CAM, copie de test jamais publiée)
const { chromium } = require('playwright');
(async () => { const url = process.argv[2], out = process.argv[3] || '/tmp/ss_';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 960, height: 540 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(url + '?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000 }); await p.waitForTimeout(3000);
  // sols : points connus de la ville (chaussée, trottoir, parc), plage, campagne
  const sols = await p.evaluate(() => { const H = 400, R = 16, S = 56; const f = window.__surf; return { chaussee: f(-H + 8, -H + R + 20), trottoir: f(-H + R + 2, -H + R + 20), centreBloc: f(-H + R + 20, -H + R + 20), plage: f(0, H + 30), campagne: f(300, -900), ponton: f(0, 0, 3) }; });
  console.log('SOLS', JSON.stringify(sols));
  // saut en vue première personne à pied : hauteur de la caméra relevée à chaque image
  const r = await p.evaluate(async () => { const X = window.__J1X(), G = X.G; if (!G.onFoot) { try { window.__W().toggleCar(); } catch (e) {} } await new Promise(z => setTimeout(z, 800)); G.fpv = true; await new Promise(z => setTimeout(z, 600));
    const cam = window.__CAM(), ys = [], ts = []; let n = 0; const ev = (t, k) => window.dispatchEvent(new KeyboardEvent(t, { key: k, code: k === ' ' ? 'Space' : k, bubbles: true }));
    await new Promise(done => { const t0 = performance.now(); const f = () => { ys.push(cam.position.y); ts.push(performance.now()); n++; if (n === 10) { ev('keydown', ' '); setTimeout(() => ev('keyup', ' '), 120); } if (performance.now() - t0 < 4000) requestAnimationFrame(f); else done(); }; requestAnimationFrame(f); });
    return { ys, ts, sauts: (window.__stats || []).filter(s => s === 'saut').length, fpv: G.fpv, pied: G.onFoot, surf: G.surf || null }; });
  const ys = r.ys, d1 = ys.slice(1).map((y, i) => y - ys[i]), d2 = d1.slice(1).map((d, i) => d - d1[i]); const ymax = Math.max(...ys), y0 = ys[0], ymin = Math.min(...ys.slice(10));
  console.log('SAUT', JSON.stringify({ images: ys.length, sauts: r.sauts, fpv: r.fpv, pied: r.pied, montee: +(ymax - y0).toFixed(2), tassement: +(y0 - ymin).toFixed(3), pireCassure: +Math.max(...d2.map(Math.abs)).toFixed(3), pirePas: +Math.max(...d1.map(Math.abs)).toFixed(3) }));
  console.log('COURBE', ys.filter((_, i) => i % 3 === 0).map(y => (y - y0).toFixed(2)).join(' '));
  await p.screenshot({ path: out + 'fpv.png' }); console.log('ERR', errs.slice(0, 3).join(' | ') || 'none'); await b.close(); })();
