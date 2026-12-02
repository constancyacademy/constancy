// V310.152 · client plus proche : joueur qui ne bouge pas sur la porte cg, le client doit être remplacé une fois (stat r3-client-proche-60s) · node tests/cg_proche.js http://127.0.0.1:PORT/index.html
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(process.argv[2] + '?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 400000 }); const t0 = Date.now();
  await p.waitForFunction(() => (window.__stats || []).some(s => /r3-client-proche/.test(s)), null, { timeout: 200000 }).catch(() => {});
  console.log('APRES', ((Date.now() - t0) / 1000).toFixed(0) + 's', JSON.stringify((await p.evaluate(() => window.__stats)).filter(s => /r3-|hype|client/.test(s))));
  await p.screenshot({ path: '/home/claude/work/hype/proche.png' }); console.log('ERR', errs.slice(0, 2).join(' | ') || 'none'); await b.close(); })();
