// V310.164 · constancy.fr : 1re image, « Jouer maintenant » touché tout de suite, puis le rêve sans 2e toucher · servi en http local, réseau 4G simulé (10 Mbit/s, 80 ms)
// node tests/site_accueil.js http://127.0.0.1:PORT/page.html sortie_ [ig|safari] [login]
const { chromium } = require('playwright');
const UA = { ig: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 350.0.0.0', safari: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1' };
(async () => { const url = process.argv[2], out = process.argv[3] || '/tmp/sa_', who = process.argv[4] || 'ig', login = process.argv[5] === 'login', inst = process.argv[5] === 'install';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, hasTouch: true, isMobile: true, userAgent: UA[who] });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const cdp = await ctx.newCDPSession(p); await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 10e6 / 8, uploadThroughput: 3e6 / 8 });
  let bytes = 0; const files = []; p.on('response', async r => { try { const h = await r.headerValue('content-length'); bytes += +h || 0; files.push([r.url().replace(/^.*?:8765\//, ''), +h || 0, ((Date.now() - t0) / 1000).toFixed(1)]); } catch (e) {} });
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(1);
  p.goto(url + (who === 'safari' ? '?nostat=1' : '?nostat=1&s=' + who)).catch(() => {});
  let img0 = null, tap = null, mb0 = null;
  for (let k = 0; k < 600 && !tap; k++) { await p.waitForTimeout(100); const st = await p.evaluate(() => { const vis = el => !!el && el.offsetParent !== null; return { b0: vis(document.getElementById('b0go')), bg: vis(document.getElementById('bootGo')) }; }).catch(() => ({})); if ((st.b0 || st.bg) && img0 == null) { img0 = T(); await p.screenshot({ path: out + 'image0.png' }).catch(() => {}); }
    if (st.b0) { await p.tap(login ? '#b0log' : inst ? '#b0inst' : '#b0go').catch(() => {}); tap = T(); mb0 = (bytes / 1e6).toFixed(1); } else if (st.bg) { await p.tap('#bootGo').catch(() => {}); tap = T() + ' (ancien écran)'; mb0 = (bytes / 1e6).toFixed(1); } }
  console.log('IMAGE0', img0, 's · TOUCHER', tap, 's ·', mb0, 'Mo reçus au toucher');
  await p.waitForTimeout(1500); await p.screenshot({ path: out + 'apres_toucher.png' }).catch(() => {});
  let dream = null, title = null, loginOpen = null, mbD = null, last = '';
  for (let k = 0; k < 900; k++) { await p.waitForTimeout(500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const vis = el => el && el.offsetParent !== null; return { mode: W && W.G && W.G.mode, dream: (window.__stats || []).includes('reve-debut'), quick: vis(document.getElementById('quick')), login: vis(document.getElementById('lgEm')) || vis(document.querySelector('input[type=email]')) || /écran d'accueil|Ouvre le jeu dans/.test((document.querySelector('.panel') || {}).innerText || ''), stats: (window.__stats || []).filter(s => /accueil|debut-direct|reve-debut|splash/.test(s)).join(',') }; }).catch(() => ({}));
    const sig = JSON.stringify([st.mode, st.dream, st.quick, st.login]); if (sig !== last) { console.log(T() + 's', sig, st.stats); last = sig; }
    if (st.quick && title == null) title = T(); if (st.quick && title != null && +T() - +title > 2.5 && !p.__q) { p.__q = 1; console.log(T() + 's 2e toucher sur « Jouer maintenant »'); await p.tap('#quick').catch(() => {}); } if (st.login && loginOpen == null) { loginOpen = T(); await p.screenshot({ path: out + 'login.png' }).catch(() => {}); break; }
    if (st.dream && dream == null) { dream = T(); mbD = (bytes / 1e6).toFixed(1); for (const w of [3, 9, 16]) { await p.waitForTimeout(w === 3 ? 3000 : (w === 9 ? 6000 : 7000)); await p.screenshot({ path: out + 'reve' + w + '.png' }).catch(() => {}); } break; } }
  if (process.env.LISTE) { const top = files.slice().sort((x, y) => y[1] - x[1]).slice(0, 40); console.log('FICHIERS', files.length, JSON.stringify(top.map(f => f[0].slice(0, 40) + ' ' + (f[1] / 1e6).toFixed(2) + 'Mo @' + f[2]))); }
  console.log('RESULTAT', JSON.stringify({ image0: img0, toucher: tap, titre: title, reve: dream, connexion: loginOpen, MoAuReve: mbD, stats: await p.evaluate(() => (window.__stats || []).filter(s => /accueil|debut|reve-debut|splash|chargement/.test(s))).catch(() => []) }));
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
