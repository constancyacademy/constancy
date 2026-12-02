// mesure de la construction de la ville (porte cg) : durée de chaque morceau de buildWorld entre deux pauses + longues tâches + étapes · node tests/prof_build.js http://127.0.0.1:PORT/index.html
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); window.__lt = []; try { new PerformanceObserver(l => l.getEntries().forEach(e => { if (e.duration > 250) window.__lt.push([+(e.startTime / 1000).toFixed(1), Math.round(e.duration)]); })).observe({ type: 'longtask', buffered: true }); } catch (e) {} });
  const p = await ctx.newPage(); await p.goto(process.argv[2] + '?nostat=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000 });
  const r = await p.evaluate(() => ({ warm: window.__warm, bw: (window.__bw || []).filter(x => x[0] > 150), lt: window.__lt, t: Math.round(performance.now()) }));
  console.log('MORCEAUX > 150 ms (durée, ligne de la pause qui suit, heure)', JSON.stringify(r.bw)); console.log('LONGUES TACHES (s, ms)', JSON.stringify(r.lt)); console.log('EN JEU', r.t, 'WARM', JSON.stringify(r.warm)); await b.close(); })();
