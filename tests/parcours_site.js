// constancy.fr nouveau visiteur au doigt : captures du chargement, de l'accueil (dans le temps, pour voir si quelque chose apparaît), du rêve · stats
const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url, tag] = process.argv.slice(2); const D = devices['iPhone 13'];
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio', '--disable-dev-shm-usage'] });
  const ctx = await b.newContext({ ...D }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 150))); p.on('console', m => { if (m.type() === 'error' && !/ERR_FAILED|vibrate|Failed to load resource/.test(m.text())) errs.push('console: ' + m.text().slice(0, 140)); });
  const t0 = Date.now(); const sh = async n => { await p.screenshot({ path: `/home/claude/cap/pc_${tag}_${n}.jpg`, quality: 70 }).catch(() => {}); };
  const btn = re => p.evaluate(src => { const R = new RegExp(src); const e = [...document.querySelectorAll('button')].find(q => q.offsetParent && R.test(q.textContent)); if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }, re.source).catch(() => null);
  const st = () => p.evaluate(() => { let T = null; try { T = window.__TG(); } catch (e) {} return { s: Math.round(performance.now() / 100) / 10, mode: T && T.G.mode, dream: !!(T && T.D && T.D.on), rg: T ? { r: !!T.RG.r, done: !!T.RG.done } : null, pct: window.__sitePct, stats: (window.__stats || []).filter(x => /site-|accueil-source|terres|jouer|reve-debut/.test(x)).join(' ') }; }).catch(e => ({ err: e.message.slice(0, 50) }));
  await p.goto(url); for (const t of [1000, 3000, 10000]) { await p.waitForTimeout(t - (Date.now() - t0)); await sh('charge' + t / 1000); console.log(t / 1000, 's', JSON.stringify(await st())); }
  for (let i = 0; i < 60; i++) { const c = await btn(/Touchez pour/); if (c) { console.log('PRÊT', JSON.stringify(await st())); await sh('pret'); await p.touchscreen.tap(c[0], c[1]); break; } await p.waitForTimeout(500); }
  for (let i = 0; i < 40; i++) { const c = await btn(/Jouer maintenant/); if (c && (await p.evaluate(() => { try { return window.__TG().G.mode === 'title'; } catch (e) { return false; } }))) break; await p.waitForTimeout(500); }
  for (const k of [0, 1, 2, 3]) { await sh('accueil' + k); console.log('accueil', k, JSON.stringify(await st())); await p.waitForTimeout(2500); }
  const j = await btn(/Jouer maintenant/); if (j) { await p.touchscreen.tap(j[0], j[1]); console.log('TAP Jouer'); }
  for (let k = 0; k < 8; k++) { await p.waitForTimeout(2500); await sh('apres' + k); console.log('après', k, JSON.stringify(await st())); }
  console.log('erreurs', errs.length, errs.slice(0, 4).join(' | ')); await b.close(); })();
