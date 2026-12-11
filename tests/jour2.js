// Ouverture d'une partie au Jour 2 (début de journée) : heure du jeu au départ puis 30 s plus tard, stat de départ, capture du ciel
const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url, tag, seed] = process.argv.slice(2); const D = devices['iPhone 13']; const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio', '--disable-dev-shm-usage'] });
  const ctx = await b.newContext({ ...D }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); const sv = require('fs').readFileSync(seed, 'utf8');
  await ctx.addInitScript(v => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); try { if (!sessionStorage.getItem('sd')) { sessionStorage.setItem('sd', '1'); localStorage.setItem('constancy-beta-v1', v); } } catch (e) {} }, sv);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 100))); await p.goto(url);
  for (let i = 0; i < 200; i++) { await p.waitForTimeout(1000); if (await p.evaluate(() => { try { const T = window.__TG(); return T.G.mode === 'play' && T.G.started; } catch (e) { return false; } }).catch(() => false)) break; }
  const H = () => p.evaluate(() => { const T = window.__TG(); return { jour: T.P.day, h: T.hourNow ? +T.hourNow().toFixed(2) : +((8 - (T.G.dawn || 0) + T.P.dayT / 60) % 24).toFixed(2), dawn: +(T.G.dawn || 0).toFixed(2), st: (window.__stats || []).filter(x => /depart-(nuit|lever)/.test(x)).join(' ') }; });
  console.log('départ', JSON.stringify(await H())); await p.screenshot({ path: `/home/claude/cap/j2_${tag}_0.png` });
  await p.waitForTimeout(30000); console.log('30 s', JSON.stringify(await H())); await p.screenshot({ path: `/home/claude/cap/j2_${tag}_30.png` }); console.log('erreurs', errs.length); await b.close(); })();
