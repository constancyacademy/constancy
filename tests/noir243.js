const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url] = process.argv.slice(2); const D = devices['iPhone 13']; const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio', '--disable-dev-shm-usage'] });
  const ctx = await b.newContext({ ...D }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(url);
  for (let i = 0; i < 120; i++) { await p.waitForTimeout(1000); if (await p.evaluate(() => { try { return window.__TG().G.mode === 'play' && !document.getElementById('plLoad'); } catch (e) { return false; } })) break; }
  await p.waitForTimeout(8000); console.log('jeu normal 8 s :', await p.evaluate(() => (window.__stats || []).filter(x => /ecran-noir/.test(x)).join(' ') || 'aucune alerte'), '· pbo', await p.evaluate(() => !!window.__TG().NOIR.pbo));
  await p.evaluate(() => { const T = window.__TG(); T.renderer.setClearColor(0x000000, 1); T.scene.visible = false; T.scene.background = null; });
  await p.waitForTimeout(12000); console.log('image noire forcée 12 s :', await p.evaluate(() => (window.__stats || []).filter(x => /ecran-noir/.test(x)).join(' ') || 'RIEN DÉTECTÉ'), '· erreurs', errs.length); await b.close(); })();
