// profil CPU (CDP) de la page entre la fin de buildWorld et l'entrée en jeu, porte cg · fonctions les plus coûteuses (temps propre et temps total par nom) · node tests/prof_cpu.js URL
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const c = await ctx.newCDPSession(p); await c.send('Profiler.enable'); await c.send('Profiler.setSamplingInterval', { interval: 10000 });
  await c.send('Profiler.start'); await p.goto(process.argv[2] + '?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000 }); await p.waitForTimeout(3000);
  const { profile } = await c.send('Profiler.stop'); const byId = new Map(profile.nodes.map(n => [n.id, n])); const self = new Map(); const dt = new Map();
  const counts = new Map(); profile.samples.forEach((id, i) => counts.set(id, (counts.get(id) || 0) + (profile.timeDeltas[i] || 0)));
  const parent = new Map(); profile.nodes.forEach(n => (n.children || []).forEach(ch => parent.set(ch, n.id)));
  const nm = n => (n.callFrame.functionName || '(anon)') + ':' + (n.callFrame.lineNumber + 1);
  counts.forEach((us, id) => { const n = byId.get(id); self.set(nm(n), (self.get(nm(n)) || 0) + us); const seen = new Set(); let k = id; while (k != null) { const m = nm(byId.get(k)); if (!seen.has(m)) { seen.add(m); dt.set(m, (dt.get(m) || 0) + us); } k = parent.get(k); } });
  const top = (M, n) => [...M.entries()].sort((a, b) => b[1] - a[1]).slice(0, n).map(([k, v]) => k + ' ' + Math.round(v / 1000) + 'ms');
  console.log('TEMPS PROPRE', JSON.stringify(top(self, 25))); console.log('TEMPS TOTAL', JSON.stringify(top(dt, 40))); await b.close(); })();
