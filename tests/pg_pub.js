// V310.170 · pub interstitielle Playgama après une mission réussie : bridge simulé (interstitielle ouverte 3 s puis fermée), 1re livraison faite, pub vue, jeu en pause pendant la pub, reprise après
// node tests/pg_pub.js dossier_du_zip_pg sortie_ [tel]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const dir = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/pgp_', tel = process.argv[4] === 'tel';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true } : { viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false });
    const L = {}; const ad = { isRewardedSupported: true, on: (e, f) => { (L[e] = L[e] || []).push(f); }, off: (e, f) => { L[e] = (L[e] || []).filter(x => x !== f); }, showRewarded: () => {}, showInterstitial: () => { window.__pgAds = (window.__pgAds || 0) + 1; window.__pgAdLog = (window.__pgAdLog || []).concat([{ t: performance.now(), mission: !!(window.__W && window.__W().G.mission) }]); const emit = s => (L.interstitial_state_changed || []).slice().forEach(f => f(s)); setTimeout(() => emit('loading'), 50); setTimeout(() => { emit('opened'); window.__pgAdOpen = 1; }, 300); setTimeout(() => { window.__pgAdMode = window.__W && window.__W().G.mode; emit('closed'); window.__pgAdOpen = 0; }, 3300); } };
    const FAKE = { initialize: () => Promise.resolve(), platform: { id: 'playgama', sendMessage: () => {}, language: 'en' }, PLATFORM_MESSAGE: { GAME_READY: 'game_ready' }, advertisement: ad, storage: { get: () => Promise.resolve(null), set: () => Promise.resolve() }, version: 'test' };
    Object.defineProperty(window, 'bridge', { get: () => FAKE, set: () => {}, configurable: false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0) + 's';
  await p.goto('file://' + dir + '/index.html?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 }); console.log('EN JEU', T());
  await p.waitForFunction(() => { const G = window.__W().G; return G.mission && G.mission.type === 'livraison'; }, null, { timeout: 60000 });
  await p.evaluate(() => { window.__W().P.proloM1 = 1; }); await p.waitForTimeout(3000); const avant = await p.evaluate(() => window.__pgAds || 0);
  const r = await p.evaluate(async () => { const W = window.__W(), G = W.G, M = G.mission; const c = G.onFoot ? G.me : G.car; c.x = M.dx + 2; c.z = M.dz + 2; c.v = 0; await new Promise(z => setTimeout(z, 2000)); return { livre: (window.__stats || []).includes('livraison-1') }; });
  console.log('LIVRAISON 1', JSON.stringify(r), T(), '· pubs avant :', avant);
  let seen = null; for (let k = 0; k < 120 && !seen; k++) { await p.waitForTimeout(1000); const st = await p.evaluate(() => ({ n: window.__pgAds || 0, open: window.__pgAdOpen, mode: window.__W().G.mode, mis: !!window.__W().G.mission, look: !!document.getElementById('lookCard') })); if (st.look) await p.evaluate(() => { const x = document.querySelector('#lookCard [data-lk="x"]'); if (x) x.click(); }); if (st.open) { seen = st; console.log('PUB OUVERTE', T(), JSON.stringify(st)); await p.screenshot({ path: out + 'pendant.png' }); } }
  await p.waitForTimeout(6000); const fin = await p.evaluate(() => ({ pubs: window.__pgAds || 0, log: window.__pgAdLog, modePendant: window.__pgAdMode, modeApres: window.__W().G.mode, mission: window.__W().G.mission && window.__W().G.mission.type, stats: (window.__stats || []).filter(s => /pub-pg/.test(s)) }));
  console.log('FIN', JSON.stringify(fin)); await p.screenshot({ path: out + 'apres.png' });
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
