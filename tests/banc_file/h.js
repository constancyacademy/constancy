// node h.js scenario.js · PHONE=1 · PARAMS='&x=0' · PAGE=t_a.html
const { chromium } = require('/opt/node22/lib/node_modules/playwright'); const fs = require('fs');
const init = () => { try { localStorage.setItem('skipgc', '1'); } catch (e) {}
  const pn = performance.now.bind(performance), raf = window.requestAnimationFrame.bind(window); let base = 0, vt = null, q = [];
  performance.now = () => vt != null ? vt : pn() + base;
  window.requestAnimationFrame = f => { if (vt != null) { q.push(f); return 1; } return raf(t => { if (vt != null) q.push(f); else f(performance.now()); }); };
  window.__virt = on => { if (on) vt = pn() + base; else { base = vt - pn(); vt = null; const a = q; q = []; a.forEach(f => raf(() => f(performance.now()))); } };
  window.__step = async (sec, hz = 30, fn) => { const n = Math.round(sec * hz); window.__norender = true; for (let i = 0; i < n; i++) { vt += 1000 / hz; const a = q; q = []; a.forEach(f => f(vt)); if (fn) { const r = fn(i); if (r) return i / hz; } if (i % 10 === 9) await new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = r; c.port2.postMessage(0); }); } return sec; };
  window.__img = () => { window.__norender = false; vt += 16; const a = q; q = []; a.forEach(f => f(vt)); const c = document.getElementById('cv') || document.querySelector('canvas'); window.__norender = true; return c.toDataURL('image/jpeg', 0.85); }; };
(async () => { const T0 = Date.now(), PH = !!process.env.PHONE;
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(PH ? { viewport: { width: 844, height: 390 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' } : { viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  await ctx.route(u => !/localhost/.test(u.host), r => r.abort()); await ctx.addInitScript(init);
  if (process.env.LS) await ctx.addInitScript(o => { for (const k in o) if (!localStorage.getItem(k)) localStorage.setItem(k, o[k]); }, JSON.parse(process.env.LS));
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto('http://localhost:8765/' + (process.env.PAGE || 't_a.html') + '?nostat=1&portail=y8&lang=' + (process.env.LG || 'en') + '&noreve=1' + (process.env.PARAMS || ''));
  let ok = false; for (let k = 0; k < 120; k++) { await p.waitForTimeout(1000); const s = await p.evaluate(() => { try { return __EV('G.mode+"|"+!!P+"|"+!!G.started'); } catch (e) { return ''; } }); if (/^play\|true\|true/.test(s) && !(await p.$('#plLoad'))) { ok = true; break; } await (PH ? p.touchscreen.tap(422, 260) : p.mouse.click(640, 480)).catch(() => {}); }
  console.log('entree', ok, Math.round((Date.now() - T0) / 1000) + ' s');
  await p.waitForTimeout(1500); await p.evaluate(() => { window.__virtOn = true; __virt(true); });
  const E = s => p.evaluate(s => __EV(s), s), step = (s, hz) => p.evaluate(([s, hz]) => __step(s, hz), [s, hz || 30]);
  const shot = async (n, ui) => { const d = await p.evaluate(() => __img()); fs.writeFileSync('/home/user/t/' + n + '.jpg', Buffer.from(d.split(',')[1], 'base64')); if (ui) await p.screenshot({ path: '/home/user/t/' + n + '_ui.jpg', type: 'jpeg', quality: 80 }); };
  try { if (ok) await require(require('path').resolve(process.argv[2]))({ p, E, step, shot, PH, log: (...a) => console.log(...a.map(x => typeof x === 'string' ? x : JSON.stringify(x))) }); } catch (e) { console.log('SCENARIO', e.message.slice(0, 600)); }
  console.log('erreurs', errs.length, errs.slice(0, 4).join(' | '), Math.round((Date.now() - T0) / 1000) + ' s'); await b.close(); process.exit(0); })();
