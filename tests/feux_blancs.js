// V310.174 · feux d'artifice de la 1re minute sur téléphone : 4 captures (390×844) pour mesurer la part de pixels presque blancs (tests/feux_blancs.py)
// node tests/feux_blancs.js page_test.html sortie_
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/fb_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?nostat=1&noreve=1');
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }); if (st === 'play') break; }
  // la fête de la 1re minute, gros bouquets au-dessus du joueur (comme hypeBoom)
  await p.evaluate(() => { const FW = window.__FW; FW.party = 30; window.__fwBig = 1; });
  for (let k = 0; k < 4; k++) { await p.waitForTimeout(2500); await p.screenshot({ path: out + k + '.png' }); }
  console.log('INFO', JSON.stringify(await p.evaluate(() => ({ h: document.querySelector('canvas').height, party: window.__FW.party }))));
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
