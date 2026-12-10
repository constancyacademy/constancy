// Chrono d'un zip au téléphone : jouer, partie-lancee, écran de chargement parti, i/s
const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url] = process.argv.slice(2); const D = devices['iPhone 13']; const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio', '--disable-dev-shm-usage'] });
  const ctx = await b.newContext({ ...D }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const t0 = Date.now(); await p.goto(url); const ev = {}; let last = '';
  for (let i = 0; i < 400; i++) { await p.waitForTimeout(250); const r = await p.evaluate(() => ({ s: (window.__stats || []).join(' '), pl: !!document.getElementById('plLoad'), pct: window.__plPct, sm: !!window.__plSmooth, bw: window.__bwF })).catch(() => null); if (!r) continue; const t = ((Date.now() - t0) / 1000).toFixed(1);
    for (const k of ['jouer', 'partie-lancee', 'terres-debut', 'terres-pretes']) if (!ev[k] && new RegExp('(^| )' + k + '( |$)').test(r.s)) { ev[k] = t; console.log(t, 's', k, '· pct', r.pct); }
    if (!ev.smooth && r.sm) { ev.smooth = t; console.log(t, 's fluide'); } if (!ev.gone && ev['partie-lancee'] && !r.pl) { ev.gone = t; console.log(t, 's écran de chargement parti'); break; }
    const m = (r.s.match(/portail-en-jeu-\d+s/) || [''])[0]; if (m && m !== last) { last = m; console.log(t, 's', m); } }
  console.log(JSON.stringify(ev)); await b.close(); })();
