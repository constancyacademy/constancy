// V310.150 · chronologie de la barre de chargement des plateformes (%, avancement réel, étapes) · MBPS=8 node tests/cg_barre.js http://127.0.0.1:PORT/index.html [tel]
const { chromium, devices } = require('playwright');
(async () => { const url = process.argv[2], tel = process.argv[3] === 'tel';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? devices['iPhone 13'] : { viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); window.__lt = []; try { new PerformanceObserver(l => l.getEntries().forEach(e => { if (e.duration > 300) window.__lt.push([Math.round(e.startTime / 100) / 10, Math.round(e.duration)]); })).observe({ type: 'longtask', buffered: true }); } catch (e) {} });
  const p = await ctx.newPage(); if (process.env.MBPS) { const c = await ctx.newCDPSession(p); await c.send('Network.enable'); await c.send('Network.emulateNetworkConditions', { offline: false, latency: 60, downloadThroughput: +process.env.MBPS * 125000, uploadThroughput: 500000 }); }
  const errs = []; p.on('pageerror', e => errs.push(e.message)); const t0 = Date.now(); await p.goto(url + '?nostat=1', { waitUntil: 'commit' }); let last = '';
  while (Date.now() - t0 < 240000) { await p.waitForTimeout(500);
    const s = await p.evaluate(() => ({ pct: window.__plPct, real: window.__plReal, load: !!document.getElementById('plLoad'), st: (window.__stats || []).slice(-1)[0] || '' })).catch(() => ({}));
    const l = `${s.pct}% réel ${s.real}% ${s.st}`; if (l !== last) { console.log(((Date.now() - t0) / 1000).toFixed(1) + 's', l); last = l; }
    if (s.load === false && s.pct != null) break; }
  console.log('FIN', ((Date.now() - t0) / 1000).toFixed(1), 's · TÂCHES LONGUES', JSON.stringify(await p.evaluate(() => window.__lt)), '· ERR', errs.slice(0, 2).join(' | ') || 'none'); await b.close(); })();
