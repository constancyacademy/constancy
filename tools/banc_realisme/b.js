// banc : const B = await require('./b')({page, tel, q})
const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path = require('path'), fs = require('fs');
module.exports = async ({ page, tel, q = '', hour = 14 }) => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? { viewport: { width: 844, height: 390 }, hasTouch: true, isMobile: true, deviceScaleFactor: 1 } : { viewport: { width: 1280, height: 720 } });
  await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => true });
    const rn = performance.now.bind(performance), rr = window.requestAnimationFrame.bind(window); let off = 0, vt = null, cbs = [], id = 1e6;
    window.__virt = on => { if (on) { if (vt == null) vt = rn() + off; } else if (vt != null) { off = vt - rn(); vt = null; const c = cbs; cbs = []; c.forEach(x => rr(() => x.f(performance.now()))); } };
    performance.now = () => vt == null ? rn() + off : vt;
    window.requestAnimationFrame = f => { if (vt == null) return rr(() => vt == null ? f(performance.now()) : cbs.push({ f })); const i = ++id; cbs.push({ i, f }); return i; };
    window.__step = (n, dt) => { for (let k = 0; k < n; k++) { vt += (dt || 1 / 60) * 1000; const c = cbs; cbs = []; c.forEach(x => { try { x.f(vt); } catch (e) { console.error('RAF ' + e.stack); } }); } };
    window.__skip = false; });
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300))); p.on('console', m => { const t = m.text(); if (m.type() === 'error' && !/ERR_FAILED|net::|CORS|Failed to load/.test(t) || /WebGLProgram|RAF /.test(t)) errs.push('C ' + t.slice(0, 900)); });
  await p.goto('file://' + path.resolve(page) + '?nostat=1&noreve=1' + q);
  for (let k = 0; k < 300; k++) { await p.waitForTimeout(700); const st = await p.evaluate(() => { const W = window.__W && window.__W(); const q = document.getElementById('quick'); if (W && W.G.mode === 'title' && q) q.click(); const c = document.querySelector('.choice'); if (c) c.click(); const ok = document.getElementById('ok'); if (ok) ok.click(); return W && W.G.mode; }).catch(() => null); if (st === 'play') break; }
  const E = s => p.evaluate(s => window.__E(s), s);
  await p.waitForTimeout(1500);
  await E(`(() => { const r = renderer, rd = r.render.bind(r); r.render = function (a, b) { if (window.__skip) return; window.__rc = (window.__rc || 0) + 1; return rd(a, b); }; const g = document.getElementById('guide'); if (g) g.remove(); if (P) { P.nightStart = false; P.day = 3; } G.mission = null; })()`);
  // attendre le chargement de fond
  for (let k = 0; k < (+process.env.WZ || 25); k++) { if (await E(`!!(window.__zonesPretes)`)) break; await p.waitForTimeout(1000); }
  await p.evaluate(h => { try { window.__W().creatorSetHour(h); } catch (e) {} window.__virt(true); window.__virtOn = true; }, hour);
  const step = async (n, dt) => { while (n > 0) { const m = Math.min(n, 60); await p.evaluate(([m, dt]) => { window.__skip = true; window.__step(m, dt); window.__skip = false; }, [m, dt]); n -= m; await p.waitForTimeout(5); } };
  const shot = async (f, o = {}) => { const d = await p.evaluate(() => { window.__skip = false; window.__E('renderer.info.autoReset = false; renderer.info.reset()'); window.__step(1); const r = window.__E('({ c: renderer.info.render.calls, t: renderer.info.render.triangles, u: renderer.domElement.toDataURL("image/jpeg", 0.9) })'); window.__E('renderer.info.autoReset = true'); return r; }); fs.writeFileSync(f, Buffer.from(d.u.split(',')[1], 'base64')); return { calls: d.c, tri: d.t }; };
  return { b, p, E, step, shot, errs, hour: h => p.evaluate(h => window.__W().creatorSetHour(h), h) };
};
