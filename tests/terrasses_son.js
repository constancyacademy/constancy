// V310.173 · sons des terrasses : à pied près d'un café, tasses + couverts + brouhaha déclenchés (compteur), 0 erreur
// node tests/terrasses_son.js page_test.html   (page avec window.__CAF, jamais publiée)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext({ viewport: { width: 640, height: 360 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  await p.mouse.click(320, 180);
  const r0 = await p.evaluate(() => { const X = window.__CAF(), G = X.G; if (!X.CAFES.length) return { cafes: 0 }; const [px, pz] = X.CAFES[0]; if (!G.onFoot) { try { window.__W().toggleCar(); } catch (e) {} } G.me.x = px + 4; G.me.z = pz + 4; G.snapCam = true; X.SND.on = true; try { if (!X.SND.ctx) audioInit(); X.SND.ctx && X.SND.ctx.resume(); } catch (e) {} return { cafes: X.CAFES.length, ctx: X.SND.ctx && X.SND.ctx.state, onFoot: G.onFoot }; });
  console.log('CAFE', JSON.stringify(r0)); await p.waitForTimeout(4000); await p.evaluate(() => { const X = window.__CAF(), G = X.G, [px, pz] = X.CAFES[0]; G.me.x = px + 4; G.me.z = pz + 4; G.me._lx = G.me.x; G.me._lz = G.me.z; G.snapCam = true; }); await p.waitForTimeout(4000);
  console.log('ETAT', JSON.stringify(await p.evaluate(() => { const X = window.__CAF(), G = X.G; return { me: [Math.round(G.me.x), Math.round(G.me.z)], cafe: X.CAFES[0].slice(0, 2).map(Math.round), hq: !!(X.HQ && X.HQ.ready), clips: !!(X.HQ && X.HQ.clips && X.HQ.clips.m), built: X.CAFEL.built, L: X.CAFEL.L && X.CAFEL.L.length, k: X.CAFEL.k, mode: G.mode, inside: G.inside, onFoot: G.onFoot }; })));
  for (let k = 0; k < 12; k++) { await p.evaluate(() => { window.__CAF().CAFEL.clinkT = 0; }); await p.waitForTimeout(1200); }
  const r1 = await p.evaluate(() => ({ sons: window.__cafeSnd || 0, ctx: window.__CAF().SND.ctx && window.__CAF().SND.ctx.state, serveur: !!(window.__CAF().CAFEL.waiter && window.__CAF().CAFEL.waiter.visible) }));
  console.log('SONS', JSON.stringify(r1)); console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
