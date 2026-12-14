// node foules_fps.js <url> : temps de rendu (ms) d'une vue plage avec foule (mannequin vs vraies personnes), CPU ×6, alterné
const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url] = process.argv.slice(2); const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--mute-audio'] });
 const ctx = await b.newContext({ ...devices['iPhone 13'] }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
 const sv = require('fs').readFileSync('/tmp/save_j2.json', 'utf8'); await ctx.addInitScript(v => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); try { if (!sessionStorage.getItem('sd')) { sessionStorage.setItem('sd', '1'); localStorage.setItem('constancy-beta-v1', v); } } catch (e) {} }, sv);
 const p = await ctx.newPage(); await p.goto(url);
 const tapTxt = async (re) => p.evaluate((src) => { const R = new RegExp(src, 'i'); const el = [...document.querySelectorAll('button,div,span,a')].filter(e => e.getClientRects().length && R.test(e.textContent) && e.children.length < 4).pop(); if (!el) return false; el.click(); return true; }, re);
 for (let i = 0; i < 150; i++) { await p.waitForTimeout(1000); if (i % 3 === 0) await tapTxt('Touchez pour|Continuer|Reprendre|Jouer maintenant'); if (await p.evaluate(() => { const e = document.getElementById('em'), g = document.getElementById('emGo'); return !!(e && g && !e.value); }).catch(() => false)) { await p.tap('#em').catch(() => {}); await p.keyboard.type('thoms.certified+test245@gmail.com', { delay: 10 }); await p.evaluate(() => document.getElementById('emGo').click()).catch(() => {}); } if (await p.evaluate(() => { try { return window.__TG().G.mode === 'play' && window.__TG().CROWD.hqOk; } catch (e) { return false; } })) break; }
 await p.waitForTimeout(6000);
 const c = await ctx.newCDPSession(p); await c.send('Emulation.setCPUThrottlingRate', { rate: 6 });
 for (const vue of [[2, 'Esplanade/plage debout'], [0, 'plage allongés'], [12, '1re rue']]) {
  const R = await p.evaluate(async ([gi]) => { const T = window.__TG(), G0 = T.CROWD.groups[gi], cam = T.camera; const raf = window.requestAnimationFrame; window.requestAnimationFrame = () => 0; await new Promise(k => setTimeout(k, 300));
   cam.position.set(G0.cx + G0.r * 0.6, 3, G0.cz + G0.r * 0.6); cam.lookAt(G0.cx, 1, G0.cz); cam.updateMatrixWorld();
   const set = hq => { for (const g of T.CROWD.groups) { const d = Math.hypot(cam.position.x - g.cx, cam.position.z - g.cz), v = d < g.r + g.far, near = hq && v && d < g.r + 140; g.im.visible = v && !near; if (g.hq) g.hq.forEach(h => h.visible = near); } };
   const gl = T.renderer.getContext(); const px = new Uint8Array(4); const one = () => { const t = performance.now(); T.renderer.render(T.scene, cam); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return performance.now() - t; };
   set(false); one(); set(true); one(); one(); const A = [], B = [];
   for (let i = 0; i < 8; i++) { set(false); A.push(one()); set(true); B.push(one()); }
   window.requestAnimationFrame = raf; const med = a => a.sort((x, y) => x - y)[a.length >> 1]; return { mannequin: Math.round(med(A)), vrais: Math.round(med(B)), info: T.renderer.info.render.triangles };
  }, vue); console.log(vue[1], JSON.stringify(R), 'écart', Math.round((R.vrais / R.mannequin - 1) * 100) + ' %'); }
 await b.close(); })();
