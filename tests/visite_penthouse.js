// Bug 15 · V310.211b : visite du penthouse (32 × 20 m) et de la villa, captures des 4 points de vue, fauteuil loin du jacuzzi
// node tests/visite_penthouse.js page_test.html out_prefix
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/pent_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 });
  await p.waitForTimeout(3000);
  for (const id of (process.env.IDS || 'penthouse,villa').split(',')) {
    const r = await p.evaluate(async id => { const W = window.__W(), wait = ms => new Promise(ok => setTimeout(ok, ms)); const a = W.AGENCE.find(x => x.id === id); if (!a) return 'absent'; W.startVisit(a); for (let i = 0; i < 40 && !W.VISIT.on; i++) await wait(250); await wait(1500);
      const g = W.VISIT.g; let L = null, J = null; g.traverse(o => { if (!L && o.userData && /lounge3/.test(o.userData.key || '')) L = o; }); return { on: W.VISIT.on, lounge: L ? [+L.position.x.toFixed(1), +L.position.z.toFixed(1)] : null }; }, id);
    console.log(id, JSON.stringify(r));
    for (let v = 0; v < 4; v++) { await p.waitForTimeout(2500); await p.screenshot({ path: out + id + '_' + v + '.png' }); await p.evaluate(() => { try { window.__W().visitNext(); } catch (e) {} }); }
    await p.evaluate(async () => { const W = window.__W(); W.endVisit(true); }); await p.waitForTimeout(2500);
  }
  console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
