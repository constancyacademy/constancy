// Zip au téléphone : page « cachée » 10 s juste après « jouer » (visibilité simulée : requestAnimationFrame suspendu, visibilitychange envoyé), puis revenue · le jeu doit entrer quand même
const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url, when] = process.argv.slice(2); const D = devices['iPhone 13']; const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio', '--disable-dev-shm-usage'] });
  const ctx = await b.newContext({ ...D }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); let hid = false; const q = []; const raf = window.requestAnimationFrame.bind(window);
    window.requestAnimationFrame = cb => { if (hid) { q.push(cb); return 0; } return raf(cb); };
    Object.defineProperty(Document.prototype, 'hidden', { get: () => hid, configurable: true }); Object.defineProperty(Document.prototype, 'visibilityState', { get: () => hid ? 'hidden' : 'visible', configurable: true });
    window.__setHid = v => { hid = v; document.dispatchEvent(new Event('visibilitychange')); if (!v) { const l = q.splice(0); l.forEach(cb => raf(cb)); } }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 120))); const t0 = Date.now(); await p.goto(url);
  const S = () => p.evaluate(() => (window.__stats || []).join(' ')).catch(() => '');
  let hidAt = 0; for (let i = 0; i < 400; i++) { await p.waitForTimeout(250); const s = await S(); const trig = when === 'chargement' ? (Date.now() - t0 > 6000) : / jouer( |$)|^jouer /.test(s); if (trig) { hidAt = Date.now() - t0; break; } }
  await p.evaluate(() => window.__setHid(true)); console.log('cachée à', (hidAt / 1000).toFixed(1), 's ·', when); await p.waitForTimeout(10000); await p.evaluate(() => window.__setHid(false)); console.log('revenue à', ((Date.now() - t0) / 1000).toFixed(1), 's');
  let ok = false; for (let i = 0; i < 120; i++) { await p.waitForTimeout(1000); const s = await S(); if (/partie-lancee/.test(s)) { ok = true; console.log('EN JEU à', ((Date.now() - t0) / 1000).toFixed(1), 's'); break; } }
  const s = await S(); console.log(ok ? 'OK' : 'BLOQUÉ', '· stats :', s.split(' ').filter(x => /jouer|partie|bloque|quitte|portail-en-jeu|hid/.test(x)).join(' '), '· erreurs', errs.length, errs.slice(0, 2).join(' | '));
  if (!ok) { const st = await p.evaluate(() => { try { const T = window.__TG(); return { mode: T.G.mode, started: T.G.started, pl: !!document.getElementById('plLoad'), scr: (document.getElementById('screen') || {}).innerText.slice(0, 120) }; } catch (e) { return e.message; } }); console.log(JSON.stringify(st)); await p.screenshot({ path: '/home/claude/cap/cache10.png' }); }
  await b.close(); })();
