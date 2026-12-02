// Mesure des enclos du parc : clôtures (X.JUNGLE.fence), enclos du Rex (REX), lagune, volière, place · liste des paires qui se touchent (écart < 6 m)
// node tests/enclos_mesure.js page_test.html
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 640, height: 360 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  for (let k = 0; k < 60; k++) { await p.waitForTimeout(2000); if (await p.evaluate(() => { const X = window.__PPX(); return !!window.__zonesPretes && X.JUNGLE.fence && X.JUNGLE.fence.length; })) break; }
  const r = await p.evaluate(() => { const X = window.__PPX(), L = []; (X.JUNGLE.fence || []).forEach((f, i) => L.push({ n: 'clot' + i, x: f[0], z: f[1], R: f[2] })); L.push({ n: 'rex', x: X.REX.c[0], z: X.REX.c[1], R: X.REX.R + 7 }); L.push({ n: 'lagune', x: X.JG.lag[0], z: X.JG.lag[1], R: X.JG.lag[2] }); L.push({ n: 'voliere', x: X.JW.avi[0], z: X.JW.avi[1], R: X.JW.avi[2] }); L.push({ n: 'place', x: X.JW.hub[0], z: X.JW.hub[1], R: X.JW.hub[2] });
    if (X.RES) L.push({ n: 'resort', x: X.RES.c[0], z: X.RES.c[1], R: X.RES.R });
    const pairs = []; for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const d = Math.hypot(L[i].x - L[j].x, L[i].z - L[j].z) - L[i].R - L[j].R; if (d < 12) pairs.push([L[i].n, L[j].n, +d.toFixed(1)]); }
    const trk = L.filter(o => /^clot/.test(o.n)).map(o => { let m = 1e9; for (const q of X.JTRACK) m = Math.min(m, Math.hypot(q[0] - o.x, q[1] - o.z) - o.R); return [o.n, +m.toFixed(1)]; }); return { piste: trk, L: L.map(o => [o.n, Math.round(o.x), Math.round(o.z), Math.round(o.R)]), pairs, clear: X.JUNGLE.clear, lagWater: X.JG.lag, volc: X.SAVANE.volc && [Math.round(X.SAVANE.volc.x), Math.round(X.SAVANE.volc.z), X.SAVANE.volc.VS] }; });
  console.log(JSON.stringify(r)); console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message); process.exit(1); });
