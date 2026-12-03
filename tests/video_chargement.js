// V310.181 · vidéo de chargement : zip servi en http, 4G simulée 10 Mbit/s · 1re image tout de suite, la vidéo tourne (60 i/s), captures à 1 s, 3 s, 6 s, temps d'entrée en jeu
// node tests/video_chargement.js http://127.0.0.1:PORT sortie_ [pc]
const { chromium } = require('playwright');
(async () => { const base = process.argv[2], out = process.argv[3] || '/tmp/vc_', pc = process.argv[4] === 'pc';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 } } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const cdp = await ctx.newCDPSession(p); await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 10e6 / 8, uploadThroughput: 3e6 / 8 });
  const t0 = Date.now(); let vidB = 0; p.on('response', async r => { if (/v1\.mp4/.test(r.url())) { try { vidB += +(await r.headerValue('content-length')) || 0; } catch (e) {} } });
  await p.goto(base + '/index.html?nostat=1'); const V = () => p.evaluate(() => { const v = document.querySelector('#plSlides video'); return v ? { t: +v.currentTime.toFixed(2), rs: v.readyState, paused: v.paused, w: v.videoWidth, h: v.videoHeight, joue: window.__plVid || 0, ov: !!document.getElementById('plLoad') } : { ov: !!document.getElementById('plLoad') }; });
  for (const s of [1, 3, 6]) { const w = t0 + s * 1000 - Date.now(); if (w > 0) await p.waitForTimeout(w); const v = await V(); console.log('À ' + s + ' s', JSON.stringify(v)); await p.screenshot({ path: out + s + 's.png' }); }
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000 }); const tj = (Date.now() - t0) / 1000;
  const st = await p.evaluate(() => (window.__stats || []).filter(x => /video|partie-lancee/.test(x)));
  console.log('EN JEU', tj.toFixed(1) + 's', '· vidéo téléchargée', (vidB / 1e6).toFixed(2), 'Mo', JSON.stringify(st));
  await p.waitForTimeout(2500); console.log('APRÈS ENTRÉE', JSON.stringify(await V()));
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
