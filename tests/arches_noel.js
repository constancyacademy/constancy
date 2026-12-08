// Noël lot 1 · V310.212c : arches lumineuses au-dessus des avenues (route 7 vue depuis le sol, de nuit)
// node tests/arches_noel.js page_test.html out_prefix
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/arch_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1&noel=8');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 });
  await p.waitForFunction(() => (window.__stats || []).includes('noel-arches'), null, { timeout: 120000, polling: 500 }).catch(() => {});
  const r = await p.evaluate(async () => { const W = window.__W(), G = W.G, wait = ms => new Promise(ok => setTimeout(ok, ms)); W.creatorSetHour(21); G.car.x = 0; G.car.z = -260; G.car.h = 0; G.car.v = 0; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); G.snapCam = true; await wait(3000); return (window.__stats || []).filter(s => /noel/.test(s)); });
  await p.screenshot({ path: out + 'avenue.png' }); console.log('stats', JSON.stringify(r), 'erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
