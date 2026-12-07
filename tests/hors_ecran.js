// Rés. 4 de l'Expert jeu (7/12) · RIEN NE SORT JAMAIS DE L'ÉCRAN : téléphone, menu, carte 3D, boutique et applis du téléphone,
// mesurés en 844 × 390, 667 × 375, 390 × 844, 1280 × 720 et 1121 × 1117 (fenêtre d'envoi de Y8). Échec si un panneau dépasse de plus de 2 px.
// node tests/hors_ecran.js page_test.html   (page faite par tools/mk_test_page.py)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]); const VP = [[844, 390, 1], [667, 375, 1], [390, 844, 1], [1280, 720, 0], [1121, 1117, 0]]; let bad = 0;
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  for (const [w, h, touch] of VP) { const ctx = await b.newContext(touch ? { viewport: { width: w, height: h }, hasTouch: true, isMobile: true } : { viewport: { width: w, height: h } });
    await ctx.route(/^https?:/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 120)));
    await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 });
    await p.waitForFunction(() => !document.getElementById('plLoad'), null, { timeout: 120000 }).catch(() => 0); await p.waitForTimeout(2500);
    const measure = async (nom) => { const r = await p.evaluate(() => { const W = innerWidth, H = innerHeight, out = []; document.querySelectorAll('#screen:not(.hidden) .phone, #screen:not(.hidden) .panel, #screen:not(.hidden) .m3s, #m3tools, #lookCard, .chestc').forEach(e => { if (!e.getClientRects().length) return; const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.05) return; const b = e.getBoundingClientRect(); const o = Math.max(0, -b.top, b.bottom - H, -b.left, b.right - W); out.push({ el: (e.id ? '#' + e.id : '.' + [...e.classList].join('.')), o: Math.round(o), r: [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)] }); }); return out; });
      const over = r.filter(x => x.o > 2); if (over.length) bad++; console.log(`${w}x${h} ${nom}`, over.length ? 'DÉPASSE ' + JSON.stringify(over) : 'ok (' + r.length + ')'); if (over.length) await p.screenshot({ path: `/tmp/he_${w}x${h}_${nom}.png` }); };
    const click = async s => { const ok = await p.evaluate(s => { const e = document.querySelector(s); if (e) { e.click(); return true; } return false; }, s); await p.waitForTimeout(1500); return ok; };
    const esc = async () => { await p.keyboard.press('Escape'); await p.waitForTimeout(900); await p.evaluate(() => { const c = document.querySelector('#screen:not(.hidden) #close, #screen:not(.hidden) [data-close]'); if (c) c.click(); }); await p.waitForTimeout(700); };
    if (await click('#feedBtn')) { await measure('telephone'); const apps = await p.evaluate(() => [...document.querySelectorAll('.phone [data-app]')].map(e => e.dataset.app)); for (const a of apps) { await click('#feedBtn'); await click(`[data-app="${a}"]`); await measure('appli-' + a); } await esc(); }
    if (await click('.tl .menu-btn')) { await measure('menu'); await esc(); }
    await p.keyboard.press('m'); await p.waitForTimeout(3500); await measure('carte'); await esc();
    console.log(`${w}x${h} ERR`, errs.length ? errs.join(' | ') : 'none'); await ctx.close(); }
  await b.close(); console.log(bad ? `ÉCHEC : ${bad} écran(s) qui dépassent` : 'OK : rien ne sort de l\'écran'); process.exit(bad ? 1 : 0); })();
