// Tâche 1 de l'expert (4/12) · la barre figée à 95-97 % : zip servi en http, téléphone, 4G simulée 10 Mbit/s
// Mesure : temps entre 90 % de la barre et « partie-lancee », temps entre real ≥ 0,95 et partie-lancee, les 3 plus longues tâches dans cette tranche, plus long moment sans mise à jour du pourcentage affiché
// node tests/barre_fin.js http://127.0.0.1:PORT sortie_ [pc] [cpu=N]
const { chromium } = require('playwright');
(async () => { const base = process.argv[2], out = process.argv[3] || '/tmp/bf_', pc = process.argv.includes('pc'), wifi = process.argv.includes('wifi'), cpu = +((process.argv.find(a => /^cpu=/.test(a)) || 'cpu=1').split('=')[1]);
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 } } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false });
    const L = window.__BF = { lt: [], tl: [], t90: 0, t95: 0, tr95: 0, tr99: 0, last: -1, lastT: 0, gap: 0, gapAt: 0 };
    try { new PerformanceObserver(l => { for (const e of l.getEntries()) L.lt.push([Math.round(e.startTime), Math.round(e.duration)]); }).observe({ type: 'longtask', buffered: true }); } catch (e) {}
    setInterval(() => { const n = performance.now(), p = window.__plPct, r = window.__plReal; if (p == null) return; if (p !== L.last) { if (L.last >= 0 && n - L.lastT > L.gap && L.last >= 85) { L.gap = n - L.lastT; L.gapAt = L.last; } L.last = p; L.lastT = n; L.tl.push([Math.round(n), p, r]); }
      if (p >= 80 && !L.t80) L.t80 = n; if (p >= 90 && !L.t90) L.t90 = n; if (p >= 95 && !L.t95) L.t95 = n; if (r >= 95 && !L.tr95) L.tr95 = n; if (r >= 99 && !L.tr99) L.tr99 = n;
      if (!L.tp && (window.__stats || []).includes('partie-lancee')) L.tp = n; }, 50); });
  if (process.env.WRAPFN) await ctx.addInitScript({ path: process.env.WRAPFN });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const cdp = await ctx.newCDPSession(p); await cdp.send('Network.enable'); if (!wifi) await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 10e6 / 8, uploadThroughput: 3e6 / 8 });
  if (cpu > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu });
  await p.goto(base + '/index.html?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000, polling: 500 });
  await p.waitForTimeout(1500);
  const R = await p.evaluate(() => { const L = window.__BF, tp = L.tp || performance.now(), a = Math.min(L.tr95 || 1e12, L.t80 || 1e12), inW = L.lt.filter(([s, d]) => s + d >= a && s <= tp).sort((x, y) => y[1] - x[1]);
    // si le pourcentage n'a plus bougé jusqu'à l'entrée, compter aussi ce dernier trou
    let gap = L.gap, gapAt = L.gapAt; if (L.last >= 85 && tp - L.lastT > gap) { gap = tp - L.lastT; gapAt = L.last; }
    return { t90: Math.round(L.t90), t95: Math.round(L.t95), tr95: Math.round(L.tr95), tr99: Math.round(L.tr99), tp: Math.round(tp), de90: L.t90 ? Math.round(tp - L.t90) : -1, de80: Math.round(tp - L.t80), deR95: L.tr95 ? Math.round(tp - L.tr95) : -1, ph: window.__compileSliced ? 'c' : 'b' + (window.__bwN || 0), cs: window.__compileSliced, up: window.__upNear, top3: inW.slice(0, 3), nLong: inW.length, sumLong: inW.reduce((s, x) => s + x[1], 0), gap: Math.round(gap), gapAt, fin: L.tl.slice(-12), mk: window.__MKS, bwl: window.__BWL, csn: window.__CSN, ft: window.__FT, def: window.__DEF ? window.__DEF.t : null }; });
  console.log(JSON.stringify(R));
  console.log('80 % → partie-lancee', (R.de80 / 1000).toFixed(1), 's · 90 % → partie-lancee', (R.de90 / 1000).toFixed(1), 's · réel ≥ 95 % → partie-lancee', (R.deR95 / 1000).toFixed(1), 's · 3 plus longues tâches', R.top3.map(x => x[1] + ' ms').join(', '), '· plus long % immobile', (R.gap / 1000).toFixed(1), 's à', R.gapAt, '%');
  await p.screenshot({ path: out + 'fin.png' });
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
