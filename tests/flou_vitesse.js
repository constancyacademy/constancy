// V310.232a · flou de vitesse : à 0 km/h rien, à 160 km/h en accélérant flou sur les côtés (ordinateur) / traits (téléphone) · captures
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  for (const tel of [false, true]) { const ctx = await b.newContext(tel ? { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true } : { viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
    await p.goto('file://' + path.resolve(process.argv[2]) + '?portail=cg&nostat=1&noprologue=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(2500);
    const o0 = await p.evaluate(() => window.__SPD().k);
    await p.evaluate(() => { const G = window.__CAP().G; window.__auto = () => ({ fwd: 1, side: 0, brake: false }); G.__boost = setInterval(() => { G.car.v = Math.max(G.car.v, 44); G.car.acc = 3; G.car.pv = G.car.v; }, 16); });
    await p.waitForTimeout(7000); const k1 = await p.evaluate(() => ({ k: window.__SPD().k, op: document.querySelector('#spdFx .l') && document.querySelector('#spdFx .l').style.opacity, blur: !!document.querySelector('#spdFx .b'), kmh: Math.round(window.__CAP().G.car.v * 3.6) }));
    await p.screenshot({ path: '/tmp/flou_' + (tel ? 'tel' : 'pc') + '.jpg', quality: 70 });
    await p.evaluate(() => { const G = window.__CAP().G; clearInterval(G.__boost); G.car.v = 0; G.car.acc = 0; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); }); await p.waitForTimeout(2000); const k2 = await p.evaluate(() => window.__SPD().k);
    console.log(tel ? 'TEL' : 'PC', 'arret', o0, 'vite', JSON.stringify(k1), 'apres', k2, 'stats', JSON.stringify((await p.evaluate(() => window.__stats || [])).filter(s => /flou/.test(s))), 'erreurs', errs.length, errs.slice(0, 2).join(' | ')); await ctx.close(); }
  await b.close(); })();
