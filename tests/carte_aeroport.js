// Carte 3D au-dessus de l'aéroport (Thomas, 2/12 16h14 : « l'aéroport est toujours dans le noir, en vue de la map ») · captures de jour à 3 hauteurs + luminosité moyenne de l'aéroport et de la ville
// node tests/carte_aeroport.js page_test.html sortie_   (page construite par mkt.sh : window.__T)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/ca_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  await p.waitForTimeout(6000);
  const shots = [[0, 1500, 900], [0, 1500, 2200], [0, 900, 4200]];
  for (const [x, z, d] of shots) {
    await p.evaluate(([x, z, d]) => { const T = window.__T(); if (!T.G.map3d) T.openMap3D(); const M = T.M3; M.x = x; M.z = z; M.d = d; M.t = 99; }, [x, z, d]); await p.waitForTimeout(9000);
    const lum = await p.evaluate(() => { const c = document.querySelector('canvas'); const g = document.createElement('canvas'); g.width = 160; g.height = 90; const x = g.getContext('2d'); x.drawImage(c, 0, 0, 160, 90); const d = x.getImageData(0, 0, 160, 90).data; const zone = (x0, y0, x1, y1) => { let s = 0, n = 0; for (let y = y0; y < y1; y++) for (let xx = x0; xx < x1; xx++) { const i = (y * 160 + xx) * 4; s += 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]; n++; } return Math.round(s / n); }; return { centre: zone(50, 30, 110, 60), haut: zone(0, 0, 160, 25), bas: zone(0, 65, 160, 90) }; });
    console.log('CARTE', x, z, d, JSON.stringify(lum)); await p.screenshot({ path: out + 'd' + d + '.png' }); }
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
