// Images du diaporama de chargement (expert jeu 3/12, tâche 2) : 6 scènes en action, caméra posée à la main (window.__camFix, page de test seulement)
// node tests/diapo_capture.js page_test.html dossier_sortie scene1,scene2,...   (scènes : coupe, volcan, rex, feu, coucher, saut)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3], want = (process.argv[4] || 'coupe,volcan,rex,feu,coucher,saut').split(','); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1&alldino=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  console.log('EN JEU');
  for (let k = 0; k < 60; k++) { await p.waitForTimeout(3000); const r = await p.evaluate(() => !!window.__zonesPretes && !!window.__DIA().TRIPON.done.volcan); if (r) break; }
  // interface cachée : seule l'image du jeu
  await p.addStyleTag({ content: 'body > *:not(canvas):not(#c){visibility:hidden!important} canvas{visibility:visible!important}' });
  await p.evaluate(() => { const X = window.__DIA(), G = X.G; G.mission = null; try { const g = document.getElementById('guide'); if (g) g.remove(); } catch (e) {} if (G.onFoot) { try { window.__W().toggleCar(); } catch (e) {} } window.__auto = () => ({ fwd: 0, side: 0, brake: true }); });
  const shot = async (name, wait) => { await p.waitForTimeout(wait || 6000); await p.screenshot({ path: path.join(out, name + '.png') }); console.log('IMAGE', name); };
  const place = (x, z, h) => p.evaluate(([x, z, h]) => { const G = window.__DIA().G; for (const o of [G.me, G.car]) { o.x = x; o.z = z; o.h = h; } G.car.v = 0; G.snapCam = true; }, [x, z, h]);

  if (want.includes('coucher')) { // la ville au coucher du soleil, vue d'en haut
    await p.evaluate(() => { const X = window.__DIA(); X.creatorSetHour(18.9); X.WX.rain = X.WX.target = 0; const h = X.LM.home; window.__camFix = { p: [h.x - 260, 170, h.z + 420], t: [h.x + 120, 10, h.z - 200], fov: 55 }; });
    await shot('coucher', 9000); }
  if (want.includes('coupe')) { // la coupé néon de nuit sous la pluie
    await p.evaluate(() => { const X = window.__DIA(), W = window.__W(), G = X.G; try { W.setCarW('coupe'); } catch (e) { console.warn(e); } X.creatorSetHour(22.5); X.WX.rain = X.WX.target = 1; X.WX.wet = 1; });
    const c = await p.evaluate(() => { const G = window.__DIA().G; return [G.car.x, G.car.z, G.car.h]; }); await place(c[0], c[1], c[2]); await p.waitForTimeout(3000);
    await p.evaluate(() => { const G = window.__DIA().G, c = G.car, fx = Math.cos(c.h), fz = -Math.sin(c.h), sx = Math.sin(c.h), sz = Math.cos(c.h); window.__camFix = { p: [c.x + fx * 6.5 + sx * 3.2, 1.05, c.z + fz * 6.5 + sz * 3.2], t: [c.x - fx * 0.5, 0.75, c.z - fz * 0.5], fov: 50 }; });
    await shot('coupe', 8000); }
  if (want.includes('volcan')) { // le volcan en éruption au-dessus du parc
    const r = await p.evaluate(() => { const X = window.__DIA(), v = X.SAVANE.volc; if (!v) return 'pas de volcan'; X.creatorSetHour(21.5); X.WX.rain = X.WX.target = 0; const [hx, hz] = X.JW.hub, L = Math.hypot(hx - v.x, hz - v.z), ux = (hx - v.x) / L, uz = (hz - v.z) / L; const cx = v.x + ux * 620, cz = v.z + uz * 620; const G = X.G; for (const o of [G.me, G.car]) { o.x = cx; o.z = cz; } G.snapCam = true; const ok = X.volStart(true); window.__camFix = { p: [cx, X.GH(cx, cz) + 26, cz], t: [v.x, (v.top || 120) * 0.8, v.z], fov: 55 }; return { ok, v: [Math.round(v.x), Math.round(v.z), v.top] }; });
    console.log('VOLCAN', JSON.stringify(r)); for (let k = 0; k < 4; k++) await shot('volcan_' + k, 7000); }
  if (want.includes('feu')) { // l'immeuble en feu
    await p.evaluate(() => { const X = window.__DIA(); X.creatorSetHour(21.8); X.WX.rain = X.WX.target = 0; window.__camFix = null; });
    const r = await p.evaluate(() => { const X = window.__DIA(); try { const ok = X.fireStart(true); const F = X.FIRE; return { ok, st: F.st, keys: Object.keys(F).slice(0, 30), b: F.b ? [F.b.x, F.b.z] : null, sp: F.sp ? JSON.stringify(F.sp).slice(0, 200) : null }; } catch (e) { return 'err ' + e.message; } });
    console.log('FEU', JSON.stringify(r)); await p.waitForTimeout(4000); await shot('feu_chase', 4000); }
  if (want.includes('rex')) { // le T-rex qui court
    const r = await p.evaluate(() => { const X = window.__DIA(), d = X.REX.d; return d && d.g ? { x: Math.round(d.g.position.x), z: Math.round(d.g.position.z), gate: X.JUNGLE.gate } : 'pas de rex ' + JSON.stringify(Object.keys(X.REX)); });
    console.log('REX', JSON.stringify(r)); }
  if (want.includes('saut')) { console.log('RAMPES', JSON.stringify(await p.evaluate(() => { const X = window.__DIA(); return { stunt: X.STUNT, n: X.RAMPS.length, r: X.RAMPS.slice(0, 4).map(r => [Math.round(r.x), Math.round(r.z), +r.h.toFixed(2), r.L, r.H, r.W]) }; }))); }
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); })();
