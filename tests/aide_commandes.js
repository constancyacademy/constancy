// V310.187 · aide aux commandes : zip de porte servi en http, aucun toucher pendant 6 s après l'entrée en jeu → l'aide est là (texte anglais), la voiture n'a pas bougé · 1er toucher → l'aide part et ne revient pas
// node tests/aide_commandes.js http://127.0.0.1:PORT sortie_ [pc]
const { chromium } = require('playwright');
(async () => { const base = process.argv[2], out = process.argv[3] || '/tmp/ac_', pc = process.argv.includes('pc');
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 } } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(base + '/index.html?nostat=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000, polling: 300 });
  const st = () => p.evaluate(() => { const d = document.getElementById('aidC'); return { aide: !!d, texte: d ? d.innerText.replace(/\s+/g, ' ').trim() : '', roule: (window.__stats || []).includes('r3-roule'), vue: (window.__stats || []).filter(x => /^aide-commandes/.test(x)) }; });
  let s0 = null; const t0 = Date.now(); for (let k = 0; k < 120; k++) { await p.waitForTimeout(500); s0 = await st(); if (s0.aide && Date.now() - t0 > 2500) break; }
  console.log('SANS TOUCHER (' + ((Date.now() - t0) / 1000).toFixed(1) + ' s après partie-lancee)', JSON.stringify(s0)); await p.waitForTimeout(1500); await p.screenshot({ path: out + 'aide.png' });
  if (pc) { await p.keyboard.down('ArrowUp'); await p.waitForTimeout(1200); await p.keyboard.up('ArrowUp'); }
  else { const W = 390, H = 844; await p.touchscreen.tap(W / 2, H - 100); const cdp = await ctx.newCDPSession(p); await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: W / 2, y: H - 100 }] }); for (let i = 1; i <= 6; i++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: W / 2, y: H - 100 - i * 12 }] }); await p.waitForTimeout(150); } await p.waitForTimeout(800); await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); }
  await p.waitForTimeout(1500); const s1 = await st(); console.log('APRÈS LE 1ER TOUCHER', JSON.stringify(s1));
  await p.waitForTimeout(8000); const s2 = await st(); console.log('8 S PLUS TARD', JSON.stringify(s2)); await p.screenshot({ path: out + 'apres.png' });
  const ok = s0.aide && !s0.roule && /drive/i.test(s0.texte) && !s1.aide && !s2.aide && s1.vue.includes('aide-commandes-ok') && !errs.length;
  console.log(ok ? 'OK   aide vue sans toucher, voiture immobile, partie au 1er toucher, jamais revenue' : 'ÉCHEC aide aux commandes'); console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); process.exit(ok ? 0 : 1); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
