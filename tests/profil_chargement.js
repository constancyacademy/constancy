// Profil CPU du chargement (V310.195, objectif Thomas 5/12 : jeu lancé en 10 s max sur téléphone) : même mise en scène que barre_fin.js (téléphone, 4G 10 Mbit/s, cpu=N), profileur CDP jusqu à partie-lancee
// node tests/profil_chargement.js http://127.0.0.1:PORT sortie_ [pc] [cpu=N]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const base = process.argv[2], out = process.argv[3] || '/tmp/bf_', pc = process.argv.includes('pc'), wifi = process.argv.includes('wifi'), cpu = +((process.argv.find(a => /^cpu=/.test(a)) || 'cpu=1').split('=')[1]);
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 } } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  // SDK CrazyGames simulé (nouveau joueur) : loadingStart / loadingStop / gameplayStart notés · octets reçus (CDP) jusqu'à loadingStop, comme la QA CrazyGames (« Load size »)
  const CGF = `(() => { const ev = window.__cgEv = []; const L = n => { ev.push([n, Math.round(performance.now())]); try { if (n === 'loadingStop') window.__cgStopB && window.__cgStopB(); } catch (e) {} };
    const tol = o => new Proxy(o, { get: (t, k) => (k in t ? t[k] : (k === 'then' ? undefined : () => {})) });
    window.CrazyGames = { SDK: tol({ init: () => Promise.resolve(), environment: 'crazygames', game: tol({ loadingStart: () => L('loadingStart'), loadingStop: () => L('loadingStop'), gameplayStart: () => L('gameplayStart'), gameplayStop: () => L('gameplayStop'), happytime: () => {}, getInviteParam: () => null, settings: { muteAudio: false }, addSettingsChangeListener: () => {} }),
      user: tol({ systemInfo: { device: { type: 'mobile' } }, isUserAccountAvailable: false, getUser: () => Promise.resolve(null), addAuthListener: () => {} }), data: tol({ getItem: () => null, setItem: () => {}, removeItem: () => {}, clear: () => {} }),
      ad: tol({ requestAd: (t, cb) => { try { cb && cb.adError && cb.adError({ code: 'other' }); } catch (e) {} }, hasAdblock: () => Promise.resolve(false) }) }) }; })();`;
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => /sdk\.crazygames\.com\/crazygames-sdk-v3\.js/.test(r.request().url()) ? r.fulfill({ status: 200, contentType: 'application/javascript', body: CGF }) : r.abort());
  let BY = 0, BYstop = null; const T0n = Date.now(); let stopAt = null;
  await ctx.exposeBinding('__cgStopB', () => { if (stopAt == null) { stopAt = Date.now() - T0n; BYstop = BY; } });
  if (process.argv.includes('novideo')) await ctx.route(/assets\/load\/v1\.(mp4|webm)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false });
    const L = window.__BF = { lt: [], tl: [], t90: 0, t95: 0, tr95: 0, tr99: 0, last: -1, lastT: 0, gap: 0, gapAt: 0, lastD: null, lastDT: 0, gapA: 0, gapAAt: 0 };
    try { new PerformanceObserver(l => { for (const e of l.getEntries()) L.lt.push([Math.round(e.startTime), Math.round(e.duration)]); }).observe({ type: 'longtask', buffered: true }); } catch (e) {}
    setInterval(() => { const n = performance.now(), p = window.__plPct, r = window.__plReal; { const ov = document.getElementById('plLoad'); if (ov && ov.style.opacity !== '0') L.seenOv = 1; else if (L.seenOv && !L.tg) L.tg = n; } /* écran parti = son fondu commence */ if (p == null || (L.tp && (L.tg || !L.seenOv))) return; /* V310.189 : mesuré jusqu'à ce que l'écran de chargement soit parti */ const d = window.__plPd != null ? Math.round(window.__plPd * 10) / 10 : p; /* règle de Thomas du 4/12 23h35 : l'affichage (une décimale) ne reste jamais immobile plus de 1 s, à aucun moment */ if (d !== L.lastD) { if (L.lastD != null && n - L.lastDT > L.gapA) { L.gapA = n - L.lastDT; L.gapAAt = L.lastD; } L.lastD = d; L.lastDT = n; } if (p !== L.last) { if (L.last >= 0 && n - L.lastT > L.gap && L.last >= 85) { L.gap = n - L.lastT; L.gapAt = L.last; } L.last = p; L.lastT = n; L.tl.push([Math.round(n), p, r]); }
      if (p >= 80 && !L.t80) L.t80 = n; if (p >= 85 && !L.t85) L.t85 = n; if (p >= 90 && !L.t90) L.t90 = n; if (p >= 95 && !L.t95) L.t95 = n; if (r >= 95 && !L.tr95) L.tr95 = n; if (r >= 99 && !L.tr99) L.tr99 = n;
      if (!L.tp && (window.__stats || []).includes('partie-lancee')) L.tp = n; }, 50); });
  { const rt = process.argv.find(a => /^retour=/.test(a)); if (rt) { const LS = JSON.parse(require('fs').readFileSync(rt.slice(7), 'utf8')); await ctx.addInitScript(ls => { try { if (!sessionStorage.getItem('__rt')) { sessionStorage.setItem('__rt', '1'); for (const k in ls) localStorage.setItem(k, ls[k]); } } catch (e) {} }, LS); } } /* retour=fichier.json : joueur qui revient (sauvegarde posée avant le chargement) */
  if (process.env.WRAPFN) await ctx.addInitScript({ path: process.env.WRAPFN });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const cdp = await ctx.newCDPSession(p); await cdp.send('Network.enable'); const RQ = new Map(), LST = []; cdp.on('Network.requestWillBeSent', e => RQ.set(e.requestId, e.request.url)); cdp.on('Network.loadingFinished', e => { BY += e.encodedDataLength || 0; LST.push([(RQ.get(e.requestId) || '?').replace(/^https?:\/\/[^/]+\//, '').slice(0, 70), e.encodedDataLength || 0, Date.now() - T0n]); }); if (!wifi) await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 10e6 / 8, uploadThroughput: 3e6 / 8 });
  if (cpu > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu });
  await p.addInitScript(() => { window.__statT = []; let A = null; Object.defineProperty(window, '__stats', { configurable: true, get: () => A, set: v => { A = v; const o = v.push.bind(v); v.push = (...x) => { for (const n of x) window.__statT.push([n, Math.round(performance.now())]); return o(...x); }; } });
    const iv = setInterval(() => { const ov = document.getElementById('plLoad'); if (ov) window.__ovSeen = 1; else if (window.__ovSeen && !window.__ovGone) { window.__ovGone = Math.round(performance.now()); clearInterval(iv); } }, 100); });
  await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 2000 }); await cdp.send('Profiler.start');
  await p.goto(base + '/index.html?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000, polling: 500 }); if (process.argv.includes('apres')) { await cdp.send('Profiler.stop'); await cdp.send('Profiler.start'); } if (process.argv.includes('ov')) await p.waitForFunction(() => window.__ovGone, null, { timeout: 900000, polling: 500 });
  const tp = await p.evaluate(() => performance.now()); const { profile } = await cdp.send('Profiler.stop');
  const chrono = await p.evaluate(() => (window.__statT || []).slice(0, 80)); console.log('CHRONO', chrono.map(([n, t]) => n + '@' + (t / 1000).toFixed(1)).join(' '));
  const N = new Map(profile.nodes.map(n => [n.id, n])), par = new Map(); for (const n of profile.nodes) for (const c of (n.children || [])) par.set(c, n.id);
  const dt = new Map(); for (let i = 0; i < profile.samples.length; i++) dt.set(profile.samples[i], (dt.get(profile.samples[i]) || 0) + (profile.timeDeltas[i + 1] || 0));
  const key = n => { const f = n.callFrame; return (f.functionName || '(anon)') + ' ' + (f.url || '').split('/').pop().split('?')[0] + ':' + (f.lineNumber + 1); };
  const self = new Map(), incl = new Map(); let tot = 0;
  for (const [id, t] of dt) { tot += t; const n = N.get(id); self.set(key(n), (self.get(key(n)) || 0) + t); const seen = new Set(); let c = id; while (c != null) { const k = key(N.get(c)); if (!seen.has(k)) { seen.add(k); incl.set(k, (incl.get(k) || 0) + t); } c = par.get(c); } }
  const top = (m, k) => [...m].sort((a, b) => b[1] - a[1]).slice(0, k).map(([a, b]) => (b / 1000).toFixed(0).padStart(6) + ' ms  ' + a);
  console.log('PARTIE LANCÉE à', (tp / 1000).toFixed(1), 's · écran parti à', await p.evaluate(() => ((window.__ovGone || 0) / 1000).toFixed(1)), 's · échantillons', (tot / 1e6).toFixed(1), 's');
  console.log('== TEMPS PROPRE'); console.log(top(self, 35).join('\n'));
  console.log('== TEMPS INCLUS (index.html)'); console.log(top(new Map([...incl].filter(([k]) => /index\.html|\(anon\) :/.test(k) || /^[a-zA-Z_$][\w$]* index/.test(k))), 70).join('\n'));
  fs.writeFileSync(out + 'profil.json', JSON.stringify({ tp, chrono })); await b.close(); })();
