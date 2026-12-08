// Noël lot 1 · V310.213a : vue conducteur en décembre, pare-brise givré au départ puis essuie-glaces (captures à 0,5 s, 2 s et 5 s)
// node tests/givre.js page_test.html out_prefix
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/givre_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1&noel=8');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(16000); await p.evaluate(() => { const G = window.__W().G; G.fpv = false; G.camView = 0; G.snapCam = true; }); await p.waitForTimeout(6000);
  await p.evaluate(() => { const G = window.__W().G; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); G.fpv = true; G.camView = 2; G.snapCam = true; document.querySelectorAll('#tutPad,.tut,#guide').forEach(e => e.style.display = 'none'); });
  await p.evaluate(() => { if (self.__XWS) self.__XWS.on = false; }); for (const [ms, k] of [[300, 'a'], [1500, 'b'], [3000, 'c']]) { await p.waitForTimeout(ms); await p.screenshot({ path: out + k + '.png' }); console.log(k, JSON.stringify(await p.evaluate(() => { const r = []; window.__T().cam.traverse(o => { if (o.isMesh && o.material && o.material.transparent && o.geometry.type === 'PlaneGeometry' && o.geometry.parameters.width === 3) { const v = new THREE.Vector3(); o.getWorldPosition(v); v.project(window.__T().cam); r.push({ op: +o.material.opacity.toFixed(2), vis: o.visible, ndc: [v.x, v.y, v.z].map(q => +q.toFixed(2)) }); } }); r.push({ n: self.__XWSn, on: self.__XWS && self.__XWS.on, f0: self.__XWS && Math.round(performance.now() - self.__XWS.f0), last: self.__XWS && Math.round(performance.now() - self.__XWS.last) }); return r; }))); }
  console.log('stats', JSON.stringify(await p.evaluate(() => (window.__stats || []).filter(s => /noel/.test(s)))), 'erreurs', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
