// V310.207b · constancy.fr : entrée vivante dès la 1re seconde (tâche 4 de l'Expert jeu)
// Captures à 0,5 s, 2 s et 6 s sur téléphone 390 × 844 : la tour de nuit et le titre doivent être visibles dès 0,5 s, jamais d'écran noir.
// node tests/entree_vivante.js http://127.0.0.1:PORT/ sortie_ [?s=tg]
const { chromium } = require('playwright');
(async () => { const url = process.argv[2], out = process.argv[3] || '/tmp/ev_', q = process.argv[4] || '?s=tg&nostat=1';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1' });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  const t0 = Date.now(); p.goto(url + q).catch(() => {});
  const shot = async (s) => { const w = t0 + s * 1000 - Date.now(); if (w > 0) await p.waitForTimeout(w); await p.screenshot({ path: out + String(s).replace('.', '_') + 's.png' }).catch(e => console.log('capture', s, e.message.slice(0, 80)));
    const r = await p.evaluate(() => { const sc = document.getElementById('screen'), b0 = document.getElementById('boot0'); const txt = (document.body ? document.body.innerText : '').replace(/\s+/g, ' ').slice(0, 160); return { b0: !!(b0 && getComputedStyle(b0).display !== 'none'), screen: sc ? sc.className + (sc.classList.contains('hidden') ? '' : ' visible') : null, bg: sc ? getComputedStyle(sc).backgroundImage.slice(0, 60) : '', txt }; }).catch(e => ({ err: e.message.slice(0, 80) }));
    console.log('À ' + s + ' s', JSON.stringify(r)); };
  for (const s of [0.5, 2, 6, 10]) await shot(s);
  console.log('ERR', errs.length ? errs.join(' | ') : 'none'); await b.close(); })();
