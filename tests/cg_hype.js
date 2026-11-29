// V310.150 · la première minute (billets, explosions, feux d'artifice) : captures après l'entrée en jeu · node tests/cg_hype.js http://127.0.0.1:PORT/index.html sortie_ [tel]
const { chromium, devices } = require('playwright');
(async () => { const url = process.argv[2], out = process.argv[3], tel = process.argv[4] === 'tel';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? devices['iPhone 13 landscape'] : { viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(url + '?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('hype-debut'), null, { timeout: 300000 });
  await p.keyboard.down('ArrowUp');
  for (const s of [2, 6, 14, 30]) { await p.waitForTimeout(s === 2 ? 2000 : (s === 6 ? 4000 : s === 14 ? 8000 : 16000)); await p.screenshot({ path: out + s + 's.png' });
    console.log(s + 's', await p.evaluate(() => { const H = window.__hype(); return JSON.stringify({ on: H.on, t: +H.t.toFixed(1), billets: H.b.filter(x => !x.dead).length, attrapes: H.got || 0, explosions: H.n, booms: H.booms.length }); })); }
  await p.keyboard.up('ArrowUp'); await p.waitForTimeout(36000);
  console.log('70s', await p.evaluate(() => { const H = window.__hype(); return JSON.stringify({ on: H.on, im: !!H.im, booms: H.booms.length, n: H.n, got: H.got || 0, stats: (window.__stats || []).filter(s => /hype/.test(s)) }); }));
  console.log('ERR', errs.slice(0, 3).join(' | ') || 'none'); await b.close(); })();
