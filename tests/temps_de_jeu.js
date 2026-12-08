// V310.220b · « Toujours une commande » : 8 min de jeu simulé (livraison posée ~20 s après chaque commande), on mesure les trous sans commande, la série, la coupé
// node tests/temps_de_jeu.js page_test.html [portail] [minutes]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), por = process.argv[3] || 'y8', mins = +(process.argv[4] || 8);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=' + por + '&nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 200 }); const t0 = Date.now();
  const busyT = {}; let gap0 = null, maxGap = 0, gaps = [], last = null, mStart = 0, log = [];
  while (Date.now() - t0 < mins * 60000) {
    const st = await p.evaluate(() => { const C = window.__CAP(), G = C.G, W = window.__W(), P = W.P, M = G.mission; const busy = []; const TX = window.__CAP().TX, FIRE = window.__CAP().FIRE; if (typeof TX !== 'undefined' && TX.on) busy.push('taxi'); if (typeof FIRE !== 'undefined' && FIRE.on && FIRE.st !== 'done') busy.push('feu'); if (document.querySelector('#lookCard')) busy.push('look'); if (document.querySelector('.chestc')) busy.push('coffre'); if (document.querySelector('#screen:not(.hidden) .card')) busy.push('carte'); if (G.msgOn) busy.push('msg');
      return { m: M ? M.type + (M.chain ? '#' + M.chain : '') : null, dx: M ? M.dx : null, dz: M ? M.dz : null, cash: P.cash, del: P.deliveries || 0, coupe: (P.cars || []).includes('coupe'), busy, mode: G.mode, onFoot: G.onFoot }; });
    const t = (Date.now() - t0) / 1000;
    if (!st.m) { if (gap0 == null) gap0 = t; } else { if (gap0 != null) { const g = t - gap0; gaps.push([+gap0.toFixed(0), +g.toFixed(1), last]); maxGap = Math.max(maxGap, g); gap0 = null; } if (st.m !== last) { mStart = t; log.push([+t.toFixed(0), st.m, st.del, st.cash]); } }
    last = st.m || last;
    // livraison posée 20 s après la commande (temps de route simulé)
    if (st.m && /^livraison/.test(st.m) && t - mStart > 20) await p.evaluate(() => { const G = window.__CAP().G, M = G.mission; if (!M || M.dx == null) return; const o = G.onFoot ? G.me : G.car; o.x = M.dx + 3; o.z = M.dz + 1; o.v = 0; G.snapCam = true; });
    // cartes : on clique le 1er bouton (comme un joueur pressé)
    if (st.busy.some(x => /look|coffre|carte/.test(x))) await p.evaluate(() => { const bt = document.querySelector('#lookCard button, .chestc button, #screen:not(.hidden) .card button'); if (bt) bt.click(); });
    if (st.busy.includes('feu')) { busyT.feu = (busyT.feu || 0) + 1; if (busyT.feu > 20) { await p.evaluate(() => { const F = window.__CAP().FIRE; if (F) F.t = 999; }); log.push([+t.toFixed(0), 'feu-laisse', st.del, st.cash]); busyT.feu = -999; } }
    if (st.busy.includes('taxi')) { busyT.tx = (busyT.tx || 0) + 1; if (busyT.tx === 25) log.push([+t.toFixed(0), 'taxi-long', st.del, st.cash]); }
    if (st.coupe && !log.some(x => x[1] === 'COUPE')) log.push([+t.toFixed(0), 'COUPE', st.del, st.cash]);
    await p.waitForTimeout(1000);
  }
  if (gap0 != null) { const g = (Date.now() - t0) / 1000 - gap0; gaps.push([+gap0.toFixed(0), +g.toFixed(1), last + ' (jusqu\'à la fin)']); maxGap = Math.max(maxGap, g); }
  const stats = await p.evaluate(() => (window.__stats || []).filter(s => /^(serie|sans-but|commande-auto|coupe|livraison-|mission-enchainee|auto-avance|j1)/.test(s)));
  console.log('MISSIONS', JSON.stringify(log)); console.log('TROUS > 3 s', JSON.stringify(gaps.filter(g => g[1] > 3)), 'max', maxGap.toFixed(1)); console.log('STATS', JSON.stringify(stats)); console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
