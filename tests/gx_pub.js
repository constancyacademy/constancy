// Porte GamePix (gx) : zip servi en http, SDK GamePix simulé d'après leur doc v3 (lifecycle, events pause/resume, ads.interstitial, lang, happyMoment)
// Vérifie : cycle loading (croissant) → loaded → gameStart (une fois), aucune requête externe hors integration.gamepix.com, aucun « constancy.fr » à l'écran,
// message de Thomas regardé sans pub, carte du look sans pub, 1 pub juste après (jeu en pause et son coupé pendant, reprise après)
// node tests/gx_pub.js http://127.0.0.1:PORT sortie_ [pc] [lang=fr]
const { chromium } = require('playwright');
(async () => { const base = process.argv[2], out = process.argv[3] || '/tmp/gx_', pc = process.argv.includes('pc'), lang = ((process.argv.find(a => /^lang=/.test(a)) || 'lang=en').split('=')[1]);
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 } } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  const ext = [], stv = []; const FAKE = `(() => { const H = { pause: [], resume: [] }, L = window.__gxLog = []; const fire = e => (H[e] || []).slice().forEach(f => { try { f(); } catch (er) {} });
    window.GamePix = { lifecycle: { loading: p => { L.push(['loading', p]); }, loaded: () => { L.push(['loaded']); return Promise.resolve(); }, gameStart: () => { L.push(['gameStart']); return L.filter(x => x[0] === 'gameStart').length === 1; } },
      events: { on: (e, f) => { (H[e] = H[e] || []).push(f); L.push(['on', e]); }, off: (e, f) => { H[e] = (H[e] || []).filter(x => x !== f); } },
      ads: { interstitial: () => { L.push(['interstitial', performance.now()]); window.__gxAdOpen = 1; fire('pause'); return new Promise(ok => setTimeout(() => { window.__gxAdState = window.__gxPz; window.__gxAdOpen = 0; fire('resume'); ok({ success: true }); }, 4000)); }, reward: () => Promise.resolve({ success: false }) },
      lang: () => '${lang}', happyMoment: t => L.push(['happy', t]), sadMoment: () => {}, updateScore: () => {}, updateLevel: () => {} }; })();`;
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => { const u = r.request().url(); if (/integration\.gamepix\.com\/sdk\/v3\/gamepix\.sdk\.js/.test(u)) return r.fulfill({ status: 200, contentType: 'application/javascript', body: FAKE }); if (/script\.google\.com|gc\.zgo\.at|goatcounter/.test(u)) { stv.push(u.slice(0, 160)); return r.fulfill(/\.js(\?|$)/.test(u) ? { status: 200, contentType: 'application/javascript', body: '' } : { status: 200, contentType: 'text/plain', body: 'ok' }); /* count.js servi vide (un « ok » servi comme script faisait une fausse erreur) */ } ext.push(u.slice(0, 90)); return r.abort(); });
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0) + 's';
  await p.goto(base + '/index.html');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000, polling: 500 }); console.log('EN JEU', T());
  await p.waitForTimeout(2000); const lc = await p.evaluate(() => { const L = window.__gxLog || []; const ld = L.filter(x => x[0] === 'loading').map(x => x[1]); return { n: ld.length, mono: ld.every((v, i) => !i || v > ld[i - 1]), first: ld[0], last: ld[ld.length - 1], ordre: L.filter(x => /^(loaded|gameStart)$/.test(x[0])).map(x => x[0]).join('>'), events: L.filter(x => x[0] === 'on').map(x => x[1]).join(','), lang: window.CST_LANG, loadedFlag: !!window.__gxLoaded }; });
  console.log('CYCLE', JSON.stringify(lc));
  await p.waitForFunction(() => { const G = window.__W().G; return G.mission && G.mission.type === 'livraison'; }, null, { timeout: 60000 });
  const txt0 = await p.evaluate(() => /constancy\.fr/i.test(document.body.innerText));
  const r = await p.evaluate(async () => { const W = window.__W(), G = W.G, M = G.mission; const c = G.onFoot ? G.me : G.car; c.x = M.dx + 2; c.z = M.dz + 2; c.v = 0; await new Promise(z => setTimeout(z, 2000)); return { livre: (window.__stats || []).includes('livraison-1') }; });
  console.log('LIVRAISON 1', JSON.stringify(r), T());
  let cine = 0, pubCine = 0, pubCarte = 0, txt = txt0; for (let k = 0; k < 150; k++) { await p.waitForTimeout(1000); const st = await p.evaluate(() => { const W = window.__W(); return { cine: !!W.CINE.on, t: W.CINE.t || 0, n: (window.__gxLog || []).filter(x => x[0] === 'interstitial').length, look: !!document.getElementById('lookCard'), cfr: /constancy\.fr/i.test(document.body.innerText) }; }); if (st.cfr) txt = true;
    if (st.cine) { cine = 1; if (st.n) pubCine = 1; if (st.t > 3.5) await p.evaluate(() => { const b = document.querySelector('.cskip'); if (b) b.click(); }); }
    if (st.look) { if (st.n) pubCarte = 1; await p.waitForTimeout(3000); if (await p.evaluate(() => (window.__gxLog || []).filter(x => x[0] === 'interstitial').length)) pubCarte = 1; await p.evaluate(() => { const x = document.querySelector('#lookCard [data-lk="x"]'); if (x) x.click(); }); console.log('CARTE FERMÉE', T()); break; } }
  console.log('MESSAGE VU', cine, '· pub pendant le message :', pubCine, '· pub carte ouverte :', pubCarte);
  let pendant = null; for (let k = 0; k < 120; k++) { await p.waitForTimeout(1000); const st = await p.evaluate(() => ({ open: window.__gxAdOpen, mode: window.__W().G.mode, pz: window.__gxPz })); if (st.open) { pendant = st; await p.screenshot({ path: out + 'pendant.png' }); break; } }
  console.log('PUB OUVERTE', T(), JSON.stringify(pendant)); await p.waitForTimeout(6000);
  const fin = await p.evaluate(() => ({ pubs: (window.__gxLog || []).filter(x => x[0] === 'interstitial').length, etatFinPub: window.__gxAdState, modeApres: window.__W().G.mode, happy: (window.__gxLog || []).filter(x => x[0] === 'happy').length, stats: (window.__stats || []).filter(s => /gx/.test(s)), cfr: /constancy\.fr/i.test(document.body.innerText) }));
  console.log('FIN', JSON.stringify(fin)); console.log('REQUETES EXTERNES', JSON.stringify([...new Set(ext)])); console.log('STATS VERS LE TABLEAU', stv.length, JSON.stringify(stv.slice(0, 3))); console.log('CONSTANCY.FR À L\'ÉCRAN', txt || fin.cfr);
  await p.screenshot({ path: out + 'apres.png' });
  const ok = lc.mono && lc.ordre === 'loaded>gameStart' && /pause/.test(lc.events) && /resume/.test(lc.events) && cine && !pubCine && !pubCarte && pendant && pendant.mode === 'menu' && fin.pubs === 1 && fin.modeApres === 'play' && !ext.length && !(txt || fin.cfr) && !errs.length;
  console.log(ok ? 'OK   porte GamePix conforme' : 'ÉCHEC porte GamePix'); console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); process.exit(ok ? 0 : 1); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
