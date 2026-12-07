// V310.203 · captures au volant (Expert jeu 7/12 4h00) : images à 30 s et 90 s sur la route du 1er client, pour prouver qu'aucune zone différée ne laisse de trou · dérivé de la porte « conduite fluide »
// node tests/captures_volant.js http://127.0.0.1:PORT sortie_ [pc] [cpu=4] sec=95
// Porte « conduite fluide » (expert jeu, 6/12 23h45) · durée de chaque image pendant les N premières secondes APRÈS partie-lancee, le joueur qui roule tout droit vers le client
// Zip de plateforme servi en http (comme barre_fin.js), SDK CrazyGames simulé, téléphone 390 × 844 (doigt maintenu sur le rond, poussé vers le haut) ou ordinateur 1280 × 720 (flèche haut maintenue)
// node tests/conduite_60s.js http://127.0.0.1:PORT sortie_ [pc] [cpu=4] [wifi] [sec=60] [ref=sortie_ref_c60.json]
// Sortie : image médiane, 95e centile, images de plus de 50 ms et de 100 ms, plus longue image, part du temps où la voiture roule, attentes d'image du correctif (__bwFr), tranches de construction (__bwN)
// Avec ref= : code 1 si le 95e centile OU le nombre d'images de plus de 50 ms dépasse la référence de plus de 10 % (même machine, même réglage). Sans ref= : code 0, chiffres seulement.
// Les i/s du cloud (rendu logiciel) ne valent que pour comparer deux versions entre elles. La vraie mesure se fait sur l'iMac (cpu=4 + 4G).
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const A = process.argv, base = A[2], out = A[3] || '/tmp/c60_', pc = A.includes('pc'), wifi = A.includes('wifi'), cpu = +((A.find(a => /^cpu=/.test(a)) || 'cpu=1').split('=')[1]), sec = +((A.find(a => /^sec=/.test(a)) || 'sec=60').split('=')[1]), ref = (A.find(a => /^ref=/.test(a)) || '').slice(4);
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const W = pc ? 1280 : 390, H = pc ? 720 : 844;
  const ctx = await b.newContext(pc ? { viewport: { width: W, height: H } } : { viewport: { width: W, height: H }, hasTouch: true, isMobile: true });
  const CGF = `(() => { const ev = window.__cgEv = []; const L = n => ev.push([n, Math.round(performance.now())]); const tol = o => new Proxy(o, { get: (t, k) => (k in t ? t[k] : (k === 'then' ? undefined : () => {})) });
    window.CrazyGames = { SDK: tol({ init: () => Promise.resolve(), environment: 'crazygames', game: tol({ loadingStart: () => L('loadingStart'), loadingStop: () => L('loadingStop'), gameplayStart: () => L('gameplayStart'), gameplayStop: () => L('gameplayStop'), happytime: () => {}, getInviteParam: () => null, settings: { muteAudio: false }, addSettingsChangeListener: () => {} }),
      user: tol({ systemInfo: { device: { type: '${pc ? 'desktop' : 'mobile'}' } }, isUserAccountAvailable: false, getUser: () => Promise.resolve(null), addAuthListener: () => {} }), data: tol({ getItem: () => null, setItem: () => {}, removeItem: () => {}, clear: () => {} }),
      ad: tol({ requestAd: (t, cb) => { try { cb && cb.adError && cb.adError({ code: 'other' }); } catch (e) {} }, hasAdblock: () => Promise.resolve(false) }) }) }; })();`;
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => /sdk\.crazygames\.com\/crazygames-sdk-v3\.js/.test(r.request().url()) ? r.fulfill({ status: 200, contentType: 'application/javascript', body: CGF }) : r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); const C = window.__C60 = { on: 0, fr: [], lt: [], mv: 0, n: 0, last: 0 };
    try { new PerformanceObserver(l => { for (const e of l.getEntries()) if (C.on) C.lt.push(Math.round(e.duration)); }).observe({ type: 'longtask', buffered: false }); } catch (e) {}
    const tick = t => { if (C.on) { if (C.last) { C.fr.push(t - C.last); try { const G = window.__W && window.__W().G; if (G && Math.abs((G.onFoot ? G.me.v : G.car.v) || 0) > 1.5) C.mv++; } catch (e) {} C.n++; } C.last = t; } requestAnimationFrame(tick); }; requestAnimationFrame(tick); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const cdp = await ctx.newCDPSession(p); await cdp.send('Network.enable'); if (!wifi) await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 10e6 / 8, uploadThroughput: 3e6 / 8 });
  if (cpu > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu });
  await p.goto(base + '/index.html?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 1200000, polling: 500 });
  await p.waitForFunction(() => !document.getElementById('plLoad'), null, { timeout: 60000, polling: 200 }).catch(() => {});
  const bw0 = await p.evaluate(() => ({ n: window.__bwN || 0, fr: window.__bwFr || 0 }));
  // le joueur roule : ordinateur = flèche haut maintenue · téléphone = doigt posé dans le bas de l'écran puis poussé de 60 px vers le haut (rond de conduite)
  const X = Math.round(W / 2), Y = Math.round(H * 0.85);
  const press = async () => { if (pc) { await p.keyboard.down('ArrowUp'); return; } await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: X, y: Y, id: 7 }] }); for (let k = 1; k <= 6; k++) await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: X, y: Y - k * 10, id: 7 }] }); };
  await p.evaluate(() => { window.__C60.on = 1; window.__C60.last = 0; }); await press(); const t0 = Date.now(), track = [];
  const SH = [30, 90], done = new Set(); while (Date.now() - t0 < sec * 1000) { await p.waitForTimeout(2000); for (const k of SH) if (!done.has(k) && Date.now() - t0 >= k * 1000) { done.add(k); await p.screenshot({ path: out + 'volant_' + k + 's.png' }).catch(() => {}); } const s = await p.evaluate(() => { try { const G = window.__W().G; return { m: G.mode, v: +(Math.abs((G.onFoot ? G.me.v : G.car.v) || 0)).toFixed(1), j: G.joy ? +Math.hypot(G.joy.x, G.joy.y).toFixed(2) : 0 }; } catch (e) { return {}; } }); track.push(s);
    if (!pc && s.m === 'play' && !(s.j > 0.15)) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }).catch(() => {}); await press(); } /* une carte a pris le doigt : on le repose */ }
  await p.evaluate(() => { window.__C60.on = 0; }); if (pc) await p.keyboard.up('ArrowUp'); else await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }).catch(() => {});
  const C = await p.evaluate(() => window.__C60), bw1 = await p.evaluate(() => ({ n: window.__bwN || 0, fr: window.__bwFr || 0 })), st = await p.evaluate(() => (window.__stats || []).filter(x => /terres|devantures|details|partie-lancee|ecart/.test(x)).join(' '));
  const f = C.fr.slice().sort((a, b) => a - b), q = x => f.length ? Math.round(f[Math.min(f.length - 1, Math.floor(x * f.length))]) : 0;
  const R = { images: f.length, mediane: q(0.5), p95: q(0.95), plus50: f.filter(x => x > 50).length, plus100: f.filter(x => x > 100).length, max: Math.round(f[f.length - 1] || 0), roule: f.length ? Math.round(100 * C.mv / C.n) : 0, ips: f.length ? +(1000 * f.length / f.reduce((s, x) => s + x, 0)).toFixed(1) : 0, longues: C.lt.sort((a, b) => b - a).slice(0, 5), tranches: bw1.n - bw0.n, attentesImage: bw1.fr - bw0.fr, stats: st, vitesse: track.map(x => x.v).join(','), erreurs: errs.length };
  fs.writeFileSync(out + 'c60.json', JSON.stringify(R)); await p.screenshot({ path: out + 'c60.png' }).catch(() => {});
  console.log('CONDUITE ' + sec + ' s ·', pc ? 'ordinateur' : 'téléphone', 'cpu ×' + cpu, '· images', R.images, '· médiane', R.mediane, 'ms · 95e centile', R.p95, 'ms · > 50 ms', R.plus50, '· > 100 ms', R.plus100, '· max', R.max, 'ms ·', R.ips, 'i/s · roule', R.roule + ' %', '· tranches de construction', R.tranches, '· attentes d\'image', R.attentesImage, '· plus longues tâches', JSON.stringify(R.longues));
  console.log('VITESSE', R.vitesse, '· STATS', R.stats); console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none');
  let ko = errs.length > 0 || R.roule < 50; if (ref) { const F = JSON.parse(fs.readFileSync(ref, 'utf8')); const k1 = R.p95 > F.p95 * 1.1, k2 = R.plus50 > F.plus50 * 1.1 + 2; console.log('RÉFÉRENCE', ref, '· 95e centile', F.p95, '→', R.p95, k1 ? 'PIRE' : 'ok', '· > 50 ms', F.plus50, '→', R.plus50, k2 ? 'PIRE' : 'ok'); ko = ko || k1 || k2; }
  if (R.roule < 50) console.log('⚠️ La voiture a roulé moins de la moitié du temps : mesure non valable (carte à l\'écran ou commandes non prises).');
  console.log(ko ? 'PORTE CONDUITE : ROUGE' : 'PORTE CONDUITE : VERTE'); await b.close(); process.exit(ko ? 1 : 0); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
