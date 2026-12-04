// Tâche 1 · qui fait la plus longue tâche entre 80 % et « partie-lancee » : profil CDP, fonctions classées par temps propre dans les N plus longues tâches
// node tests/barre_profil.js http://127.0.0.1:PORT [pc] [n=3]
const { chromium } = require('playwright');
(async () => { const base = process.argv[2], pc = process.argv.includes('pc'), N = +((process.argv.find(a => /^n=/.test(a)) || 'n=3').split('=')[1]), cpu = +((process.argv.find(a => /^cpu=/.test(a)) || 'cpu=1').split('=')[1]), g4 = !process.argv.includes('wifi');
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 } } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); const L = window.__BF = { lt: [] };
    try { new PerformanceObserver(l => { for (const e of l.getEntries()) L.lt.push([e.startTime, e.duration]); }).observe({ type: 'longtask', buffered: true }); } catch (e) {}
    setInterval(() => { if (!L.t80 && window.__plPct >= 80) L.t80 = performance.now(); if (!L.tbw && window.__bwF >= 1) L.tbw = performance.now(); if (!L.tp && (window.__stats || []).includes('partie-lancee')) L.tp = performance.now(); }, 50); /* cpu=N : processeur ralenti, 4G par défaut (wifi pour réseau rapide) */ });
  const p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p); if (cpu > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu }); if (g4) { await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 10e6 / 8, uploadThroughput: 3e6 / 8 }); }
  await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 500 }); await cdp.send('Profiler.start');
  await p.goto(base + '/index.html?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000, polling: 100 });
  const now = await p.evaluate(() => performance.now()); const { profile } = await cdp.send('Profiler.stop');
  const L = await p.evaluate(() => window.__BF); const off = profile.endTime - now * 1000; // µs profil = µs page + off
  const t0f = process.argv.includes('bw1') ? (L.tbw || 0) - 50 : (L.t80 || 0) - 50; const tasks = L.lt.filter(([s]) => s >= t0f && s <= (L.tp || now)).sort((a, b) => b[1] - a[1]).slice(0, N);
  const byId = new Map(profile.nodes.map(n => [n.id, n])), parent = new Map(); profile.nodes.forEach(n => (n.children || []).forEach(c => parent.set(c, n.id)));
  const nm = n => (n.callFrame.functionName || '(anon)') + ':' + (n.callFrame.lineNumber + 1);
  let t = profile.startTime; const ts = profile.timeDeltas.map(d => (t += d));
  for (const [s, d] of tasks) { const a = s * 1000 + off, z = (s + d) * 1000 + off, self = {}, incl = {};
    profile.samples.forEach((id, i) => { if (ts[i] < a || ts[i] > z) return; let n = byId.get(id); self[nm(n)] = (self[nm(n)] || 0) + 1; const seen = new Set(); for (let q = id; q != null; q = parent.get(q)) { const k = nm(byId.get(q)); if (seen.has(k)) continue; seen.add(k); incl[k] = (incl[k] || 0) + 1; } });
    const tot = Object.values(self).reduce((x, y) => x + y, 0) || 1, f = o => Object.entries(o).sort((x, y) => y[1] - x[1]).slice(0, 14).map(([k, v]) => k + ' ' + Math.round(100 * v / tot) + '%').join(' · ');
    console.log('TÂCHE', Math.round(s), 'ms, durée', Math.round(d), 'ms, échantillons', tot); console.log('  INCLUSIF', f(incl)); console.log('  PROPRE  ', f(self)); }
  await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
