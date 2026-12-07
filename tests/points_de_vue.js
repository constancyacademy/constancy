// Bug 14 · V310.211e : points de vue (Tour de guet, sommet du Mont, belvédère) · à pied on arrive, la caméra monte et fait le tour, puis rend la main
// node tests/points_de_vue.js page_test.html out_prefix
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/vp_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(3000);
  const spots = await p.evaluate(() => (self.__VP ? self.__VP.spots.map(o => ({ id: o.id, x: Math.round(o.x), z: Math.round(o.z), y: Math.round(o.y) })) : null));
  console.log('points', JSON.stringify(spots)); let bad = !spots || spots.length < 3 ? 1 : 0;
  for (const o of spots || []) {
    const r = await p.evaluate(async id => { const W = window.__W(), G = W.G, V = self.__VP, o = V.spots.find(q => q.id === id), wait = ms => new Promise(ok => setTimeout(ok, ms));
      if (!G.onFoot) { G.car.v = 0; W.toggleCar(); for (let i = 0; i < 20 && !G.onFoot; i++) await wait(250); }
      G.me.x = o.x + 30; G.me.z = o.z; G.snapCam = true; await wait(1500); G.me.x = o.x + 2; G.me.z = o.z + 1; G.snapCam = true; for (let i = 0; i < 20 && !V.on; i++) await wait(250);
      const on = V.on && V.on.id; await wait(2500); const cy = camera ? null : null; return { on, camY: Math.round(window.__T ? window.__T().cam.position.y : 0), stats: (window.__stats || []).filter(s => /point-de-vue/.test(s)) }; }, o.id);
    await p.screenshot({ path: out + o.id + '.png' });
    const fin = await p.evaluate(async () => { const V = self.__VP, wait = ms => new Promise(ok => setTimeout(ok, ms)); for (let i = 0; i < 60 && V.on; i++) await wait(250); return { libre: !V.on }; });
    console.log(o.id, JSON.stringify(r), JSON.stringify(fin)); if (r.on !== o.id || !fin.libre) bad++;
  }
  console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); console.log(bad || errs.length ? 'POINTS DE VUE : ROUGE' : 'POINTS DE VUE : VERT'); await b.close(); })();
