// V310.228 · Départ propre et 3e livraison rapide (Y8, téléphone 390 × 844, pilote automatique de l'Expert : cap vers le client + accélérateur)
// Réussite : aucune bulle « Info » avant la 1re livraison ET 60 s · livraison-3 avant 150 s · coupé gagnée entre 4 et 6 min
// node tests/depart_propre.js page_test.html [portail=y8]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const por = process.argv[3] || 'y8'; const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }); await ctx.route(/^https?:/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 140)));
  await p.goto('file://' + path.resolve(process.argv[2]) + '?portail=' + por + '&nostat=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 300 });
  await p.evaluate(() => { window.__notesSeen = []; const t0 = performance.now(); setInterval(() => { document.querySelectorAll('#notes .note-bar').forEach(e => { const k = e.innerText.slice(0, 50); if (!window.__notesSeen.some(n => n.k === k)) window.__notesSeen.push({ k, t: Math.round((performance.now() - t0) / 1000) }); }); }, 300);
    window.__auto = () => { try { const G = window.__CAP().G, M = G.mission; if (!M || M.dx == null || G.onFoot) return { fwd: 0, side: 0, brake: true }; const c = G.car, h = Math.atan2(M.dx - c.x, M.dz - c.z); let dh = h - c.h; while (dh > Math.PI) dh -= 2 * Math.PI; while (dh < -Math.PI) dh += 2 * Math.PI; c.h += Math.max(-0.08, Math.min(0.08, dh)); return { fwd: Math.abs(dh) > 1.2 ? 0.4 : 1, side: 0, brake: false }; } catch (e) { return { fwd: 0, side: 0, brake: true }; } }; });
  const t0 = Date.now(); let last = '';
  for (let k = 0; k < 480; k++) { await p.waitForTimeout(1000); await p.evaluate(() => { const bt = document.querySelector('#lookCard button, .chestc button, #coupeBtn'); if (bt && bt.offsetParent) bt.click(); });
    const st = await p.evaluate(() => (window.__stats || []).filter(s => /^livraison-|coupe-gagnee|pub-|demain-vu/.test(s))); const j = JSON.stringify(st); if (j !== last) { last = j; console.log(((Date.now() - t0) / 1000).toFixed(0) + ' s', j); } if (st.some(s => /coupe-gagnee/.test(s)) && k > 60) break; }
  console.log('BULLES', JSON.stringify(await p.evaluate(() => window.__notesSeen)));
  console.log('erreurs', errs.length, errs.slice(0, 2).join(' | ')); await b.close(); })();
