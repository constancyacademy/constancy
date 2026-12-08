// V310.234a · ville enneigée : ?neige=1 (et ?noel=25) → toits, routes, arbres blancs, personnages et voitures non · captures jour et nuit · 0 erreur
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  for (const [tag, q, hour] of [['jour', '&noel=25', 13], ['nuit', '&noel=25', 21], ['avant', '&noel=12', 13]]) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
    await p.goto('file://' + path.resolve(process.argv[2]) + '?portail=cg&nostat=1&noprologue=1' + q); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 });
    await p.evaluate(h => window.__W().creatorSetHour(h), hour); await p.waitForTimeout(16000);
    const r = await p.evaluate(() => { const S = window.__SNOWC(); return { k: S.k, mats: S.done.size, small: S.small.size }; });
    await p.screenshot({ path: '/tmp/neige_' + tag + '.jpg', quality: 72 });
    console.log(tag.toUpperCase(), JSON.stringify(r), 'stats', JSON.stringify((await p.evaluate(() => window.__stats || [])).filter(s => /neige/.test(s))), 'erreurs', errs.length, errs.slice(0, 2).join(' | ')); await ctx.close(); }
  await b.close(); })();
