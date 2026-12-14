const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url, cpuS] = process.argv.slice(2); const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--mute-audio'] });
 const ctx = await b.newContext({ ...devices['Galaxy S9+'] }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
 await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
 const p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate: +(cpuS || 1) }); await p.goto(url, { waitUntil: 'commit' }); let last = '';
 for (let i = 0; i < 240; i++) { await p.waitForTimeout(250); const r = await p.evaluate(() => { try { const T = window.__TG(), R = T.renderer; let L = []; T.scene.traverseVisible(o => { if (o.isLight) L.push(o.type[0] + (o.castShadow ? 's' : '')); }); const c = {}; L.forEach(k => c[k] = (c[k] || 0) + 1); return { pct: window.__plPct, t: Math.round(performance.now() / 100) / 10, pr: R.info.programs.length, L: JSON.stringify(c), bw: window.__bwF && +window.__bwF.toFixed(2), m: T.G.mode, w: window.__plWarmF && +window.__plWarmF.toFixed(2), ov: !!document.getElementById('plLoad') }; } catch (e) { return { e: String(e).slice(0, 40) }; } }).catch(() => ({ e: 'x' }));
  const l = JSON.stringify(r); if (l !== last) { console.log((i * 0.25).toFixed(2), l); last = l; } if (r.m === 'play' && !r.ov) break; }
 await b.close(); })();
