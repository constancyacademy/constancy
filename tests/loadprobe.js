// node loadprobe.js <url> <tag> [cpu=6] [kbps=0] : chronologie du chargement (téléphone bridé)
const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url, tag, cpuS, kbpsS] = process.argv.slice(2); const cpu = +(cpuS || 6), kbps = +(kbpsS || 0);
 const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
 const ctx = await b.newContext({ ...devices['Galaxy S9+'] }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
 await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); window.__bwLog = []; let v; Object.defineProperty(window, '__bwF', { configurable: true, get: () => v, set: x => { if (v == null || Math.floor(x * 100) !== Math.floor(v * 100)) window.__bwLog.push([+(performance.now() / 1000).toFixed(2), +x.toFixed(3)]); v = x; } }); const lt = []; window.__lt = lt; try { new PerformanceObserver(l => { for (const e of l.getEntries()) if (e.duration > 300) lt.push([+(e.startTime / 1000).toFixed(1), Math.round(e.duration)]); }).observe({ type: 'longtask', buffered: true }); } catch (e) {} });
 const p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu });
 if (kbps) { await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: kbps * 1024 / 8, uploadThroughput: 750 * 1024 / 8 }); }
 const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160))); const stats = []; p.on('console', m => { const t = m.text(); if (/stat|portail|chargement/i.test(t) && stats.length < 60) stats.push(t.slice(0, 100)); });
 const t0 = Date.now(); await p.goto(url, { waitUntil: 'commit' }); let last = '', tPlay = null, tTap = 0;
 for (let i = 0; i < 400; i++) { await p.waitForTimeout(500); const s = Date.now() - t0;
  const r = await p.evaluate(() => { try { return { pct: window.__plPct, real: window.__plReal, bw: window.__bwF != null ? +window.__bwF.toFixed(2) : null, bwN: window.__bwN, warm: window.__plWarmF != null ? +window.__plWarmF.toFixed(2) : null, wn: window.__plWarmN, play: window.__plPlayT ? +((window.__plPlayT - performance.timeOrigin) / 1000).toFixed(1) : null, sm: window.__plSmooth || null, R1: window.__plR1 ? +((window.__plR1 - performance.timeOrigin) / 1000).toFixed(1) : null, ov: !!document.getElementById('plLoad'), site: window.__sitePct }; } catch (e) { return { err: String(e).slice(0, 60) }; } }).catch(e => ({ err: 'eval' }));
  const line = JSON.stringify(r); if (line !== last) { if (!process.env.Q) console.log((s / 1000).toFixed(1) + 's', line); last = line; }
  if (r.play && !tPlay) { tPlay = r.play * 1000; console.log('EN JEU à', (s / 1000).toFixed(1), 's'); }
  if (tPlay && !r.ov) { console.log('ÉCRAN PARTI à', (s / 1000).toFixed(1), 's'); break; }
  if (process.env.TAP && s - tTap > 2000) { tTap = s; await p.evaluate(() => { const el = [...document.querySelectorAll('button,div')].filter(e => e.getClientRects().length && /Touchez pour|Jouer maintenant|Play now|Tap to/i.test(e.textContent) && e.children.length < 4).pop(); if (el) { el.click(); return 1; } }).catch(() => {}); }
 }
 const sum = await p.evaluate(() => ({ terres: window.__terres, cs: window.__compileSliced, warmN: window.__plWarmN, bw: window.__bwLog, lt: window.__lt })).catch(() => ({}));
 console.log('RÉSUMÉ', tag, 'en jeu', tPlay && (tPlay / 1000).toFixed(1), JSON.stringify(sum), 'erreurs', errs.length, errs.slice(0, 3)); await b.close(); })();
