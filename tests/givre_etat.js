const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  const p = await ctx.newPage(); await p.goto('file://' + path.resolve(process.argv[2]) + '?portail=cg&nostat=1&noprologue=1&noel=8');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 }); await p.waitForTimeout(8000);
  await p.evaluate(() => { const G = window.__W().G; G.fpv = true; G.camView = 2; G.snapCam = true; }); await p.waitForTimeout(5000);
  const rd = () => p.evaluate(() => { const X = self.__XWS; return X ? { n: self.__XWSn, on: X.on, age: Math.round(performance.now() - X.f0), op: X.fr && X.fr.style.opacity } : null; });
  console.log('avant', JSON.stringify(await rd())); await p.evaluate(() => { self.__XWS.on = false; self.__XWS.last = 0; }); console.log('remis', JSON.stringify(await rd()));
  for (let k = 0; k < 6; k++) { await p.waitForTimeout(700); console.log(k, JSON.stringify(await rd())); if (k === 0) { console.log('dom', await p.evaluate(() => { const f = document.getElementById('xFrost'); const e = document.elementFromPoint(640, 200); return f ? [getComputedStyle(f).opacity, getComputedStyle(f).display, f.getBoundingClientRect().height, e && (e.id || e.tagName), getComputedStyle(f).backgroundImage.slice(0, 60)].join(' | ') : 'absent'; })); await p.screenshot({ path: '/tmp/xws.png' }); } }
  await b.close(); })();
