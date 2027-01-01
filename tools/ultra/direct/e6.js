// même instant, ancien chemin contre chemin rapide
if (!await p.evaluate(() => !!window.__UBANC)) await p.evaluate(() => new Promise((a, b) => { const s = document.createElement('script'); s.src = window.__UD + 'banc.js'; s.onload = a; s.onerror = b; document.body.appendChild(s); }));
globalThis.LIEUX = [-225, -185, -120]; await p.evaluate(() => { window.__UBANC.sec = 1; });
const o = []; for (const z of (globalThis.LIEUX || [-225, -150])) { await p.evaluate(z => window.__UBANC.fige(z), z);
 const r = await p.evaluate(async z => { const D = window.__ULTRAD, UL = window.__ULTRA, c = window.__T().renderer.domElement, im = v => { UL.vite = v; UL.cut = true; UL.T.cn = 0; UL.hsT = undefined; UL.hs = undefined; UL.simT = (z + 262) / 15; UL.fr = 0; D.image(1 / 30); return c.toDataURL('image/png'); }; im(true); return [im(false), im(true)]; }, z); r.forEach((u, i) => save('/home/user/ultra/dx/v' + z + '_' + i + '.png', u)); o.push([z, r[0] === r[1]]); }
return o;
