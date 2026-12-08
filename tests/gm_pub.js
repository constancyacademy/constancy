// V310.232c · GameMonetize : SDK simulé (showBanner → SDK_GAME_PAUSE 0,3 s puis SDK_GAME_START 3 s), pub au départ, jeu en pause pendant la pub, 0 erreur
// node tests/gm_pub.js dossier_du_zip_gm
const { chromium } = require('playwright'); const path = require('path');
(async () => { const dir = path.resolve(process.argv[2]);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false });
    window.sdk = { showBanner: () => { window.__gmAds = (window.__gmAds || 0) + 1; const ev = n => { try { window.SDK_OPTIONS.onEvent({ name: n }); } catch (e) {} }; setTimeout(() => { ev('SDK_GAME_PAUSE'); window.__gmMode = window.__W && window.__W().G.mode; }, 300); setTimeout(() => ev('SDK_GAME_START'), 3000); } }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + dir + '/index.html?nostat=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 });
  await p.waitForTimeout(9000);
  const r = await p.evaluate(() => ({ ads: window.__gmAds || 0, opts: !!window.SDK_OPTIONS, gid: window.SDK_OPTIONS && window.SDK_OPTIONS.gameId, st: (window.__stats || []).filter(s => /pub-|depart/.test(s)) }));
  console.log('GM', JSON.stringify(r), 'erreurs', errs.length, errs.slice(0, 2).join(' | ')); await b.close(); process.exit(r.ads >= 1 && r.st.includes('pub-gm-ok') && !errs.length ? 0 : 1); })();
