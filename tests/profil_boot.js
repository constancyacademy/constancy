// Profil CPU du démarrage de constancy.fr jusqu'à l'écran prêt : temps propre et temps total par fonction
const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url] = process.argv.slice(2); const D = devices['iPhone 13'];
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio', '--disable-dev-shm-usage'] });
  const ctx = await b.newContext({ ...D }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); const iv = setInterval(() => { if (document.querySelector('.panel.boot.ready')) { window.__rdyT = performance.now(); clearInterval(iv); } }, 50); });
  const p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 1000 }); await cdp.send('Profiler.start');
  await p.goto(url); for (let i = 0; i < 120; i++) { await p.waitForTimeout(500); if (await p.evaluate(() => window.__rdyT).catch(() => 0)) break; }
  const rt = await p.evaluate(() => window.__rdyT); const { profile } = await cdp.send('Profiler.stop'); console.log('prêt à', (rt / 1000).toFixed(1), 's');
  const N = new Map(profile.nodes.map(n => [n.id, n])), self = new Map(), par = new Map(); profile.nodes.forEach(n => (n.children || []).forEach(c => par.set(c, n.id)));
  const dt = profile.timeDeltas; const cnt = new Map(); profile.samples.forEach((id, i) => cnt.set(id, (cnt.get(id) || 0) + (dt[i] || 0) / 1000));
  const nm = n => (n.callFrame.functionName || '(anon)') + ':' + n.callFrame.lineNumber; const tot = new Map();
  for (const [id, ms] of cnt) { const n = N.get(id); self.set(nm(n), (self.get(nm(n)) || 0) + ms); const seen = new Set(); let c = id; while (c != null) { const k = nm(N.get(c)); if (!seen.has(k)) { seen.add(k); tot.set(k, (tot.get(k) || 0) + ms); } c = par.get(c); } }
  const top = (m, k) => [...m].sort((a, b) => b[1] - a[1]).slice(0, k).map(([a, v]) => (v / 1000).toFixed(2) + ' s  ' + a).join('\n');
  console.log('== TOTAL (inclusif)\n' + top(tot, 45)); console.log('== PROPRE\n' + top(self, 20)); await b.close(); })();
