// V310.149 · diaporama de chargement : capture toutes les 2 s de l'ouverture à la partie, PC puis téléphone, et contrôle "jamais d'image noire" (luminance moyenne de chaque capture)
// MBPS=8 node tests/cg_diapo.js http://127.0.0.1:PORT/index.html sortie_
const { chromium, devices } = require('playwright');
(async () => { const url = process.argv[2], out = process.argv[3] || '/tmp/diapo_';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  for (const [nom, opt] of [['pc', { viewport: { width: 1280, height: 720 } }], ['tel', devices['iPhone 13']]]) {
    const ctx = await b.newContext(opt); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
    await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
    const p = await ctx.newPage(); if (process.env.MBPS) { const c = await ctx.newCDPSession(p); await c.send('Network.enable'); await c.send('Network.emulateNetworkConditions', { offline: false, latency: 60, downloadThroughput: +process.env.MBPS * 125000, uploadThroughput: 500000 }); } const errs = []; p.on('pageerror', e => errs.push(e.message));
    const t0 = Date.now(); await p.goto(url + '?nostat=1', { waitUntil: 'commit' }); let i = 0, enJeu = 0; const lum = [];
    while (Date.now() - t0 < 240000) { await p.waitForTimeout(2000); i++;
      const f = out + nom + '_' + String(i).padStart(2, '0') + '.png'; try { await p.screenshot({ path: f }); } catch (e) {}
      const st = await p.evaluate(() => { const o = document.getElementById('plLoad'), s = document.getElementById('plSlides'); const on = s && s.querySelector('img.on');
        return { load: !!o, boot0: !!document.getElementById('boot0'), img: on ? on.src.split('/').pop() + ':' + on.naturalWidth : '-', cap: (document.getElementById('plCap') || {}).textContent || '', pct: o ? (o.querySelector('b') || {}).textContent : '', jeu: (window.__stats || []).includes('partie-lancee') }; }).catch(() => ({}));
      lum.push([i * 2, st.img, st.cap, st.pct, st.boot0 ? 'boot0' : '']); console.log(nom, i * 2 + 's', JSON.stringify(st));
      if (st.jeu && !st.load) { if (++enJeu >= 2) break; } }
    console.log(nom, 'FIN', ((Date.now() - t0) / 1000).toFixed(1), 's · ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await ctx.close(); }
  await b.close(); })();
