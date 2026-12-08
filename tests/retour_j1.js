// V310.221 · retour du lendemain sur chaque porte : 1re partie (1re livraison posée), fermeture, réouverture avec ?jour=+1 dans le même navigateur
// on vérifie : retour-j1, série de jours 2 (« 🔥 2 » à l'heure), case de l'Avent du lendemain vue, partie gardée (livraisons, argent) · node tests/retour_j1.js page_test.html "y8,itch,gj,pg,kg,pk,ng,dc"
const { chromium } = require('playwright'); const path = require('path');
const start = async q => { for (let i = 0; i < 400; i++) { const ok = await q.evaluate(() => { if ((window.__stats || []).includes('partie-lancee')) return true; const b = document.querySelector('#pkTitle button'); if (b) b.click(); return false; }); if (ok) return; await q.waitForTimeout(1500); } throw new Error('pas de partie'); };
(async () => { const page = path.resolve(process.argv[2]), pors = (process.argv[3] || 'y8,itch,gj,pg,kg,pk,ng,dc').split(','); let ok = true;
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  for (const por of pors) { const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
    await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 140)));
    await p.goto('file://' + page + '?portail=' + por + '&nostat=1'); await start(p);
    for (let i = 0; i < 40; i++) { const d = await p.evaluate(() => { const G = window.__CAP().G, M = G.mission, P = window.__W().P; if ((P.deliveries || 0) >= 1) return true; if (M && M.dx != null) { const o = G.onFoot ? G.me : G.car; o.x = M.dx + 3; o.z = M.dz + 1; o.v = 0; } return false; }); if (d) break; await p.waitForTimeout(1500); }
    await p.waitForTimeout(3000); const j1 = await p.evaluate(() => { const P = window.__W().P; return { del: P.deliveries, cash: P.cash, day: P.day, sd: P.streakDays || 1 }; }); await p.close();
    const p2 = await ctx.newPage(); p2.on('pageerror', e => errs.push(e.message.slice(0, 140)));
    await p2.goto('file://' + page + '?portail=' + por + '&nostat=1&jour=+1'); await start(p2); await p2.waitForTimeout(12000); for (let i = 0; i < 20; i++) { const has = await p2.evaluate(() => !!document.querySelector(".advc") || (window.__stats || []).includes("avent-vu")); if (has) break; await p2.evaluate(() => { const b = document.querySelector(".retc #retGo") || document.querySelector("#guide button:last-of-type, #guide .btn"); if (b) b.click(); }); await p2.waitForTimeout(1500); }
    const j2 = await p2.evaluate(() => { const P = window.__W().P, st = window.__stats || []; return { del: P.deliveries, cash: P.cash, day: P.day, sd: P.streakDays || 1, clock: (document.getElementById('clock') || {}).textContent, r1: st.includes('retour-j1'), avent: st.filter(s => /avent|coffre-j2|ecran-retour/.test(s)), adv: document.querySelector('.advc') ? document.querySelector('.advc .ck').textContent : null, advDue: new Date().getMonth() === 11 && new Date().getDate() <= 24 }; });
    const good = j2.del >= j1.del && j2.sd === 2 && j2.r1 && (j2.avent.includes('avent-vu') || !j2.advDue) && /🔥 2/.test(j2.clock || '') && errs.length === 0; if (!good) ok = false;
    console.log(por.padEnd(5), good ? 'VERT ' : 'ROUGE', 'J1', JSON.stringify(j1), '→ J2', JSON.stringify(j2), errs.length ? 'erreurs ' + errs.slice(0, 2).join(' | ') : ''); await ctx.close(); }
  console.log('RETOUR J1 :', ok ? 'VERT' : 'ROUGE'); await b.close(); })();
