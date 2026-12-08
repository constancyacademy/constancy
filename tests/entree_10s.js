// Mesure « entrée en jeu » sur un build de plateforme servi en http (Y8 ou Playgama) : temps jusqu'à la 1re image, 90 % (téléchargement fini), partie-lancee, sur machine sans carte graphique, processeur bridé ×N
// node tests/entree_10s.js http://127.0.0.1:8761 [bridage=4]
const { chromium } = require('playwright');
(async () => { const url = process.argv[2], rate = +(process.argv[3] || 4);
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate });
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 120))); const t0 = Date.now(); const marks = {};
  await p.goto(url + '/index.html?nostat=1');
  for (let i = 0; i < 600; i++) { const st = await p.evaluate(() => ({ pct: window.__plPct || 0, ok: (window.__stats || []).includes('partie-lancee') })).catch(() => ({ pct: 0, ok: false })); const t = (Date.now() - t0) / 1000;
    for (const k of [25, 60, 83, 90, 99]) if (st.pct >= k && !marks[k]) marks[k] = +t.toFixed(1); if (st.ok) { marks.enJeu = +t.toFixed(1); break; } await p.waitForTimeout(250); }
  console.log('BRIDAGE x' + rate, JSON.stringify(marks), 'erreurs', errs.length); await b.close(); })();
