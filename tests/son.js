// V310.190 · le son dès l'écran de chargement : zip servi en http, téléphone · sans geste (politique du navigateur par défaut) puis 1 toucher sur l'écran de chargement, et avec lecture autorisée d'office
// node tests/son.js http://127.0.0.1:PORT [autoplay]
const { chromium } = require('playwright');
(async () => { const base = process.argv[2], auto = process.argv.includes('autoplay');
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'].concat(auto ? ['--autoplay-policy=no-user-gesture-required'] : ['--autoplay-policy=document-user-activation-required']) });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(base + '/index.html?nostat=1'); await p.waitForSelector('#plLoad', { timeout: 60000 }); await p.waitForTimeout(4000);
  const st = () => p.evaluate(() => { const M = window.__MUS; return { musique: !!M, joue: M ? !M.el.paused && M.el.currentTime > 0 : false, t: M ? +M.el.currentTime.toFixed(1) : 0, ctx: (window.__ac0 || {}).state || (M && M.g ? M.g.context.state : 'aucun'), gain: M && M.g ? +M.g.gain.value.toFixed(2) : null, stats: (window.__stats || []).filter(x => /^son-/.test(x)) }; });
  const a = await st(); console.log('CHARGEMENT, AVANT TOUT GESTE', JSON.stringify(a));
  if (!auto) { await p.touchscreen.tap(195, 700); await p.waitForTimeout(2500); console.log('APRÈS 1 TOUCHER SUR L\'ÉCRAN DE CHARGEMENT', JSON.stringify(await st())); }
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee') && !document.getElementById('plLoad'), null, { timeout: 900000, polling: 1000 }); await p.waitForTimeout(4000);
  const c = await st(); console.log('EN JEU', JSON.stringify(c));
  const src = await p.evaluate(() => window.__MUS && window.__MUS.el.src.split('/').pop()); console.log('MORCEAU', src); const ok = !c.joue && c.ctx === 'running' && c.stats.includes('son-musique-fin') && /mus_theme/.test(src) && a.joue; /* V310.192 : Drive FM au chargement, fondu puis arrêt en jeu */
  console.log(ok ? 'OK   le thème synthwave dès le chargement, fondu puis arrêt quand la partie commence, son du jeu actif' : 'ÉCHEC'); console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); process.exit(ok && !errs.length ? 0 : 1); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
