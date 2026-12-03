// V310.171 · chargement avec la page cachée (le joueur change d'onglet) : la construction passe par MessageChannel et finit, et le tableau reçoit &v=, &ph=, &hid=
// node tests/cg_cache.js dossier_du_zip sortie_ [tel]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const dir = process.argv[2], url = /^https?:/.test(dir) ? dir + '/index.html' : 'file://' + path.resolve(dir) + '/index.html', out = process.argv[3] || '/tmp/cc_', tel = process.argv[4] === 'tel';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true } : { viewport: { width: 1280, height: 720 } });
  const urls = []; await ctx.route(/^https?:/, r => { const u = r.request().url(); if (/script\.google/.test(u)) urls.push(u); if (/127\.0\.0\.1/.test(u)) return r.continue(); r.abort(); });
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); window.__fakeHidden = true; Object.defineProperty(Document.prototype, 'hidden', { get: () => !!window.__fakeHidden, configurable: true }); Object.defineProperty(Document.prototype, 'visibilityState', { get: () => (window.__fakeHidden ? 'hidden' : 'visible'), configurable: true }); setTimeout(() => document.dispatchEvent(new Event('visibilitychange')), 1500); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const t0 = Date.now(); await p.goto(url);
  // page « cachée » jusqu'à ce que la ville soit construite (shaders compris), puis le joueur revient
  await p.waitForFunction(() => !!window.__compileSliced, null, { timeout: 900000 }).catch(() => {}); const mid = await p.evaluate(() => ({ bwN: window.__bwN, bwH: window.__bwH, hid: window.__hidN, comp: window.__compileSliced }));
  console.log('CONSTRUITE PAGE CACHÉE', ((Date.now() - t0) / 1000).toFixed(0) + 's', JSON.stringify(mid));
  await p.evaluate(() => { window.__fakeHidden = false; document.dispatchEvent(new Event('visibilitychange')); });
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000 }); console.log('EN JEU', ((Date.now() - t0) / 1000).toFixed(0) + 's');
  await p.waitForTimeout(3000);
  const pl = urls.filter(u => /action=pl/.test(u)).map(u => { const q = new URL(u).searchParams; return { e: q.get('e'), v: q.get('v'), ph: q.get('ph'), hid: q.get('hid'), dv: q.get('dv') }; });
  console.log('ENVOIS', pl.length, JSON.stringify(pl.slice(0, 6)));
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
