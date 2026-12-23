// • Graphiste · Modèles 3D · essai d'un lot M3D : état du lot, dessins et triangles avec et sans les séries sur la même image figée, captures
// node lp1.js <page> · Q=&lp1=0 · MOBILE=1 · H=23 (heure) · VUES=depart,trottoir,... · SHOT=préfixe · WARM=ms · LOT=lp1
const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const VW = +(process.env.VW || 1280), VH = +(process.env.VH || 720);
  const ctx = await b.newContext(process.env.MOBILE ? { viewport: { width: 844, height: 390 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' } : { viewport: { width: VW, height: VH }, deviceScaleFactor: 1 });
  await ctx.route(/^https?:/, r => r.abort());
  const p = await ctx.newPage(); const errs = [], reqs = [];
  p.on('pageerror', e => errs.push(e.message.slice(0, 240))); p.on('console', m => { if (m.type() === 'error' && !/ERR_FAILED|net::ERR/.test(m.text())) errs.push('console: ' + m.text().slice(0, 240)); });
  p.on('request', r => { const u = r.url(); if (/assets\/3d\//.test(u)) reqs.push(u.split('/').pop()); });
  await p.goto('file://' + path.resolve(process.argv[2]) + '?nostat=1&portail=y8&lang=en&defer=0' + (process.env.Q || ''));
  let mode = ''; for (let k = 0; k < 150; k++) { await p.waitForTimeout(2000); try { mode = await p.evaluate(() => window.__W && window.__W().G.mode); } catch (e) { continue; } if (mode === 'play') break; if (process.env.MOBILE) await p.touchscreen.tap(300, 200).catch(() => {}); else await p.mouse.click(300, 200).catch(() => {}); }
  console.log('mode', mode);
  const H = +(process.env.H || 23);
  await p.evaluate((H) => { const W = window.__W(), G = W.G; window.__virtOn = true; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); try { W.P.nightStart = false; W.creatorSetHour(H); } catch (e) {} setInterval(() => { if (G.mode === 'card') try { W.resume(); } catch (e) {} G.idle = 0; G.viewK = 1; }, 15); G.snapCam = true; }, H);
  await p.waitForTimeout(+(process.env.WARM || 22000));
  const etat = () => p.evaluate(() => { const Z = window.__Z(), M = Z.M3D; let props = 0; const seen = new Set(); Z.PROPC.forEach(l => l.forEach(e => { if (!seen.has(e)) { seen.add(e); props++; } }));
    const ims = []; Z.scene.traverse(o => { if (o.isInstancedMesh && /^m3d_/.test(o.name)) ims.push(o.name + ':' + o.count + (o.visible ? '' : ' caché')); });
    return { phone: Z.PHONE, mode: Z.G.mode, props, m3d: M ? { on: M.on, built: M.built, lots: M.lots.map(l => l.k + ':' + l.on + ':' + l.done), defs: M.keys.map(k => { const d = M.def[k]; return k.replace(/^l[a-z0-9]+_/, '') + ' n=' + d.n + ' st=' + d.st + (d.im ? ' vus=' + d.im.count + ' tri=' + d.tri : ''); }), drawn: M.drawn, tris: M.tris } : null, lp1: Z.LP1 ? Z.LP1.n : null, lt1: Z.LT1 ? Z.LT1.n : null, ims, zones: Z.ZONES.size }; });
  console.log('ETAT', JSON.stringify(await etat())); await p.evaluate(() => { const S = new Set(); window.__Z().PROPC.forEach(l => l.forEach(e => S.add(e))); window.__props0 = S; });
  if (process.env.MOBILE || /=0/.test(process.env.Q || '') || process.env.ETAT) { console.log('FICHIERS 3D demandés', JSON.stringify(reqs.filter(u => /^l[pt]\d|^m3d/.test(u)))); }
  // vues : positions données par la page (pâtés trouvés dans ZONES)
  const vues = await p.evaluate(() => { const Z = window.__Z(), out = {}; const near = (zone) => { let best = null, bd = 1e9; Z.ZONES.forEach((v, k) => { if (v !== zone) return; const [i, j] = k.split(',').map(Number), x = Z.bC(i), z = Z.bC(j), d = Math.hypot(x, z); if (d < bd) { bd = d; best = [i, j, x, z]; } }); return best; };
    out.depart = { p: [2.5, 2.3, -16], t: [-2, 1.2, 30] };
    out.trottoir = { p: [9.6, 1.75, 9], t: [9.3, 1.0, 40] };            // trottoir ouest du pâté (7,7), vers le sud
    out.depot = { p: [-6.6, 1.8, 4], t: [-9.4, 0.9, 40] };              // trottoir est du Dépôt
    out.carrefour = { p: [-15, 7, -15], t: [6, 0.5, 18] };
    out.avenue2 = { p: [3, 3.2, 50], t: [-1, 1.0, 110] };
    out.toitdepot = { p: [-4, 22, -22], t: [-26, 11, 24] };             // toit du Dépôt vu du carrefour du départ, en hauteur
    out.toits = { p: [0, 40, 20], t: [42, 13, 92], fov: 60 };            // les toits au sud-est du départ, vus d'au-dessus de l'avenue
    out.rue = { p: [1.5, 1.7, -6], t: [-3, 9, 40], fov: 60 };            // à hauteur d'homme, le regard vers les toits
    const c = near('construction'); if (c) out.chantier = { p: [c[2] + 27, 4.5, c[3] + 9], t: [c[2] + 17, 1, c[3] - 4] };
    const k = near('parking'); if (k) out.parking = { p: [k[2] + 5, 5.5, k[3] + 26], t: [k[2] - 4, 0.6, k[3] + 12] };
    const g = near('park'); if (g) out.parc = { p: [g[2] + 9, 3.2, g[3] + 27], t: [g[2] - 2, 0.8, g[3] + 15] };
    const h = near('houses'); if (h) out.maisons = { p: [h[2] + 24, 3.0, h[3] + 26], t: [h[2] + 8, 0.8, h[3] + 17] };
    const M = Z.M3D; if (M) M.keys.forEach(key => { const d = M.def[key]; let bi = -1, bd = 1e9; for (let q = 0; q < d.n; q++) { const x = d.L[q * 5], z = d.L[q * 5 + 2], dd = Math.hypot(x, z - 20); if (dd < bd) { bd = dd; bi = q; } } if (bi < 0) return; const x = d.L[bi * 5], y = d.L[bi * 5 + 1], z = d.L[bi * 5 + 2];
      const i = Math.floor((x + 384) / 56), j = Math.floor((z + 384) / 56), cx = Z.bC(i), cz = Z.bC(j), ex = x - cx, ez = z - cz; let ox = 0, oz = 0; if (Math.abs(ex) > Math.abs(ez)) ox = Math.sign(ex); else oz = Math.sign(ez); const inside = Math.max(Math.abs(ex), Math.abs(ez)) < 16.5; const k = inside ? -1 : 1;
      const D = Math.max(3.2, d.s * 2.4); out['gp_' + key.replace(/^l[a-z0-9]+_/, '')] = { p: [x + k * ox * D + (ox ? 0 : D * 0.55), y + 1.5, z + k * oz * D + (oz ? 0 : D * 0.55)], t: [x, y + d.s * 0.42, z], fov: 42, pose: [Math.round(x * 10) / 10, Math.round(z * 10) / 10, i, j] }; });
    out.__info = { chantier: c, parking: k, parc: g, maisons: h, gp: Object.keys(out).filter(k => /^gp_/.test(k)).map(k => k + ' ' + JSON.stringify(out[k].pose)) }; return out; });
  console.log('VUES', JSON.stringify(vues.__info));
  let liste = (process.env.VUES || '').split(',').filter(Boolean); if (process.env.GP) liste = liste.concat(Object.keys(vues).filter(k => /^gp_/.test(k))); const S = process.env.SHOT || '/home/user/t/out/lp1';
  const fige = () => p.evaluate(() => { if (!window.__raf0) { window.__raf0 = window.requestAnimationFrame.bind(window); window.requestAnimationFrame = f => { (window.__q = window.__q || []).push(f); return 0; }; } });
  const libre = () => p.evaluate(() => { if (window.__raf0) { window.requestAnimationFrame = window.__raf0; window.__raf0 = null; const q = window.__q || []; window.__q = []; q.forEach(f => window.requestAnimationFrame(f)); } });
  const mesure = (avec) => p.evaluate(async (avec) => { const Z = window.__Z(), M = Z.M3D, R = Z.renderer; const on0 = M ? M.on : 0; if (M && !avec) { M.on = 0; M.keys.forEach(k => { const d = M.def[k]; if (d.im) d.im.visible = false; }); }
    const rbd = R.renderBufferDirect; let m = 0, s = 0, tm = 0, au = 0, tau = 0, mm = 0, tmm = 0, mau = 0; const cam = Z.camera; R.renderBufferDirect = function (camera, scn, g, mt, o) { const c0 = this.info.render.calls, t0 = this.info.render.triangles; rbd.apply(this, arguments); if (this.info.render.calls === c0) return; const dt = this.info.render.triangles - t0, is3 = o && /^m3d_/.test(o.name || ''); if (mt && (mt.isMeshDepthMaterial || mt.isMeshDistanceMaterial)) { s++; if (is3) mau++; } else if (camera === cam) { m++; tm += dt; if (is3) { mm++; tmm += dt; } } else { au++; tau += dt; if (is3) mau++; } };
    try { Z.renderFrame0(); } finally { R.renderBufferDirect = rbd; if (M) { M.on = on0; if (!avec) { M.tf = 0; } } }
    await new Promise(r => window.__raf0(() => window.__raf0(() => setTimeout(r, 60))));
    return { dessins: m, triangles: tm, autresPasses: au, ombres: s, m3dDessins: mm, m3dTriangles: tmm, m3dAutresPasses: mau, m3dPoses: M ? M.drawn : 0 }; }, avec);
  for (const v of liste) { const V = vues[v]; if (!V) { console.log(v, 'vue inconnue'); continue; }
    await libre(); await p.evaluate((V) => { window.__camK = () => ({ p: V.p, t: V.t, fov: V.fov || 55, hideCar: !!V.hideCar }); }, V);
    await p.waitForTimeout(+(process.env.ATT || 9000));
    for (let q = 0; q < 12; q++) { const st = await p.evaluate(() => { const M = window.__Z().M3D; return M ? M.busy || M.keys.some(k => M.def[k].st === 1) : 0; }); if (!st) break; await p.waitForTimeout(1500); }
    if (process.env.FORCE) { await p.evaluate(() => { const M = window.__Z().M3D; if (M) M.keys.forEach(k => { const d = M.def[k]; if (d.live) d.live.fill(1); }); }); }
    await p.waitForTimeout(2500); await fige(); await p.waitForTimeout(300);
    await mesure(true); await mesure(true); const a = await mesure(true); if (process.env.SHOT !== '0') await p.screenshot({ path: `${S}_${v}_avec.jpg`, quality: 90, type: 'jpeg' });
    await mesure(false); const s0 = await mesure(false); if (process.env.SHOT !== '0' && process.env.SANS) await p.screenshot({ path: `${S}_${v}_sans.jpg`, quality: 90, type: 'jpeg' });
    const a2 = await mesure(true), s2 = await mesure(false);
    console.log('VUE', v, '· AVEC', JSON.stringify(a), '· SANS', JSON.stringify(s0), '· écart dessins', a.dessins - s0.dessins, 'triangles', a.triangles - s0.triangles, '· 2e passage avec/sans', a2.dessins + '/' + s2.dessins, a2.triangles + '/' + s2.triangles); }
  await libre();
  console.log('ETAT FIN', JSON.stringify(await etat()));
  console.log('OBSTACLES ARRIVÉS APRÈS LE LOT', JSON.stringify(await p.evaluate(() => { const Z = window.__Z(), S0 = window.__props0; if (!S0) return null; let n = 0, ville = 0; const ex = []; const seen = new Set(); Z.PROPC.forEach(l => l.forEach(e => { if (seen.has(e)) return; seen.add(e); if (S0.has(e)) return; n++; if (Math.abs(e[0]) < 400 && Math.abs(e[1]) < 400) { ville++; if (ex.length < 12) ex.push([Math.round(e[0]), Math.round(e[1]), e[2]]); } })); const M = Z.M3D, RK = { poubelle: 0.36, parcmetre: 0.22, boite: 0.3, journaux: 0.77, cabine: 0.8, jardiniere: 0.84, velos: 1.35, barrieres: 1.1, benne: 1.15 }; const late = []; seen.forEach(e => { if (!S0.has(e) && Math.abs(e[0]) < 400 && Math.abs(e[1]) < 400) late.push(e); }); const conf = []; let gmin = 9;
    if (M) M.keys.forEach(key => { const d = M.def[key], rk = RK[key.replace(/^l[a-z0-9]+_/, '')] || 0.5; for (let q = 0; q < d.n; q++) { const x = d.L[q * 5], z = d.L[q * 5 + 2]; for (const e of late) { const dx = e[0] - x, dz = e[1] - z; if (Math.abs(dx) > 4 || Math.abs(dz) > 4) continue; const g = Math.hypot(dx, dz) - e[2] - rk; if (g < gmin) gmin = g; if (g < 0.3 && conf.length < 10) conf.push([key, Math.round(x * 10) / 10, Math.round(z * 10) / 10, e[2], Math.round(g * 100) / 100]); } } });
    return { n, ville, ex: ex.slice(0, 4), ecartMin: Math.round(gmin * 100) / 100, conflits: conf }; })));
  console.log('FICHIERS 3D', JSON.stringify(reqs.filter(u => /^l[pt]\d/.test(u))));
  console.log('ERR', errs.length ? errs.slice(0, 8).join(' | ') : 'none'); await b.close();
})().catch(e => { console.log('ERREUR', e.message.slice(0, 600)); process.exit(1); });
