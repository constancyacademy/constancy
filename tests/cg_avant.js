// V310.144 · ce qui est téléchargé AVANT gameplayStart sur un zip de plateforme (fichier par fichier, taille réelle) + chronologie du démarrage
const { chromium } = require('playwright');
(async () => { const url = process.argv[2]; const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const files = []; let playing = false; const t0 = Date.now();
  p.on('requestfinished', async rq => { try { const r = await rq.response(); const s = await rq.sizes(); files.push({ u: rq.url().replace(/^.*?:\d+\//, ''), b: s.responseBodySize, t: (Date.now() - t0) / 1000, before: !playing }); } catch (e) {} });
  await p.goto(url + '?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 }); playing = true; const tp = (Date.now() - t0) / 1000;
  await p.waitForTimeout(1500);
  const B = files.filter(f => f.before); const tot = B.reduce((a, f) => a + f.b, 0);
  const cat = {}; B.forEach(f => { const k = /\.(glb|json)$/.test(f.u) && /assets\/(m_|.*model)/.test(f.u) ? 'modeles' : /\.(jpg|png|webp)$/.test(f.u) ? 'images' : /\.(mp3|ogg|m4a)$/.test(f.u) ? 'sons' : /lib\//.test(f.u) ? 'three.js' : /index\.html$/.test(f.u) ? 'page' : 'autres'; cat[k] = (cat[k] || 0) + f.b; });
  console.log('EN JEU', tp.toFixed(1), 's ·', B.length, 'fichiers ·', (tot / 1e6).toFixed(2), 'Mo bruts avant le départ');
  console.log('PAR TYPE', JSON.stringify(Object.fromEntries(Object.entries(cat).map(([k, v]) => [k, +(v / 1e6).toFixed(2)]))));
  console.log('LES 40 PLUS GROS', JSON.stringify(B.sort((a, b) => b.b - a.b).slice(0, 40).map(f => f.u.slice(0, 50) + ' ' + Math.round(f.b / 1000) + 'k @' + f.t.toFixed(1))));
  console.log('CHRONO', JSON.stringify(await p.evaluate(() => (window.__bootT || []).slice(0, 40))));
  await b.close(); })();
