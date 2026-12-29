// node m.js scenario.js · PHONE=1 · PORT=1 (vertical) · PAGE= · PARAMS= · LG=fr · PORTAIL=sg  (horloge pilotée : images, minuteries et performance.now)
const { chromium } = require('/home/user/nm/node_modules/playwright-core'); const fs = require('fs');
const init = () => { try { localStorage.setItem('skipgc', '1'); } catch (e) {} Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false });
  let s = 0x2F6E2B1 >>> 0; Math.random = function () { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const pn = performance.now.bind(performance), raf = window.requestAnimationFrame.bind(window), sT = window.setTimeout.bind(window), cT = window.clearTimeout.bind(window), sI = window.setInterval.bind(window), cI = window.clearInterval.bind(window);
  let base = 0, vt = null, q = [], tid = 1e6; const tm = new Map();
  const now = () => vt != null ? vt : pn() + base; performance.now = now;
  window.requestAnimationFrame = f => { if (vt != null) { q.push(f); return 1; } return raf(() => { if (vt != null) q.push(f); else f(now()); }); };
  window.setTimeout = (f, d = 0, ...a) => { const id = ++tid, o = { f, a, at: now() + (+d || 0) }; tm.set(id, o); if (vt == null) arm(id, o); return id; };
  window.setInterval = (f, d = 0, ...a) => { const id = ++tid, o = { f, a, at: now() + Math.max(4, +d || 0), ev: Math.max(4, +d || 0) }; tm.set(id, o); if (vt == null) arm(id, o); return id; };
  window.clearTimeout = window.clearInterval = id => { const o = tm.get(id); if (o) { cT(o.r); tm.delete(id); } };
  const fire = (id, o) => { if (o.ev) o.at += o.ev; else tm.delete(id); try { typeof o.f === 'function' ? o.f(...o.a) : 0; } catch (e) { sT(() => { throw e; }, 0); } };
  function arm(id, o) { o.r = sT(() => { if (vt != null || !tm.has(id)) return; fire(id, o); if (o.ev && tm.has(id)) { o.at = Math.max(o.at, now()); arm(id, o); } }, Math.max(0, o.at - now())); }
  const due = () => { let g = 0; for (;;) { let best = null, bi = 0; for (const [id, o] of tm) if (o.at <= vt && (!best || o.at < best.at)) { best = o; bi = id; } if (!best || g++ > 5000) break; fire(bi, best); } };
  window.__virt = on => { if (on) { vt = pn() + base; } else { base = vt - pn(); vt = null; const a = q; q = []; a.forEach(f => raf(() => f(now()))); for (const [id, o] of tm) arm(id, o); } };
  window.__step = async (sec, hz = 30, code) => { const fn = code ? (0, eval)('(' + code + ')') : null, n = Math.round(sec * hz); window.__norender = true; for (let i = 0; i < n; i++) { vt += 1000 / hz; due(); const a = q; q = []; a.forEach(f => f(vt)); if (fn && fn(i)) return i / hz; if (i % 6 === 5) await new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = r; c.port2.postMessage(0); }); } return sec; };
  window.__img = () => { window.__norender = false; vt += 16; const a = q; q = []; a.forEach(f => f(vt)); window.__norender = true; }; };
(async () => { const T0 = Date.now(), PH = !!process.env.PHONE, W = PH ? (process.env.PORT ? [390, 750] : [844, 390]) : [1100, 620];
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: W[0], height: W[1] }, deviceScaleFactor: 1, ...(PH ? { isMobile: true, hasTouch: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' } : {}) });
  await ctx.route(u => !/^(localhost|127)/.test(u.hostname), r => r.abort()); await ctx.addInitScript(init);
  if (process.env.LS) await ctx.addInitScript(o => { for (const k in o) if (!localStorage.getItem(k)) localStorage.setItem(k, o[k]); }, JSON.parse(process.env.LS));
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300) + ' ' + String(e.stack || '').split('\n')[1])); p.on('response', r => { if (r.status() >= 400) errs.push(r.status() + ' ' + r.url().slice(-80)); });
  await p.goto('http://localhost:8765/' + (process.env.PAGE || 't_m.html') + '?nostat=1&portail=' + (process.env.PORTAIL || 'sg') + '&lang=' + (process.env.LG || 'fr') + '&noreve=1' + (process.env.PARAMS || ''));
  let ok = false; for (let k = 0; k < 150; k++) { await p.waitForTimeout(1000); const s = await p.evaluate(() => { try { return __EV('G.mode+"|"+!!P+"|"+!!G.started'); } catch (e) { return ''; } }); if (/^play\|true\|true/.test(s) && !(await p.$('#plLoad'))) { ok = true; break; } await (PH ? p.touchscreen.tap(W[0] / 2, W[1] * 0.67) : p.mouse.click(W[0] / 2, W[1] * 0.67)).catch(() => {}); }
  console.log('entree', ok, Math.round((Date.now() - T0) / 1000) + ' s');
  if (!ok) await p.screenshot({ path: '/home/user/t/s/echec.jpg', type: 'jpeg' });
  await p.evaluate(() => { window.__virtOn = true; __virt(true); });
  const E = s => p.evaluate(s => { const r = __EV(s); return r && typeof r === 'object' ? JSON.parse(JSON.stringify(r)) : r; }, s), step = (s, hz, code) => p.evaluate(([s, hz, c]) => __step(s, hz, c), [s, hz || 30, code]);
  const shot = async n => { await p.evaluate(() => __img()); await p.screenshot({ path: '/home/user/t/s/' + n + '.jpg', type: 'jpeg', quality: 80, timeout: 120000 }); };
  const txt = () => p.evaluate(() => { const v = e => { if (!e || !e.getClientRects().length) return ''; let q = e; while (q && q.nodeType === 1) { const c = getComputedStyle(q); if (c.visibility === 'hidden' || +c.opacity < 0.05) return ''; q = q.parentElement; } return e.innerText.replace(/\s+/g, ' ').trim(); }; const o = {}; for (const [k, s] of Object.entries({ aide: '#help.on', sous: '#sub', mission: '#mission', ban: '#r3Ban', but: '#mainGoal', fil: '#filM', appel: '#aplCard', bouton: '#exitBtn', ecran: '#screen:not(.hidden)' })) { const t = v(document.querySelector(s)); if (t) o[k] = t.slice(0, 260); } const n = [...document.querySelectorAll('#notes .note-bar.on')].map(v).filter(Boolean); if (n.length) o.notes = n; return o; });
  try { if (ok) await require(require('path').resolve(process.argv[2]))({ p, E, step, shot, txt, PH, log: (...a) => console.log(...a.map(x => typeof x === 'string' ? x : JSON.stringify(x))) }); } catch (e) { console.log('SCENARIO', e.message.slice(0, 900)); }
  console.log('erreurs', errs.length, [...new Set(errs)].slice(0, 5).join(' | '), Math.round((Date.now() - T0) / 1000) + ' s'); await b.close(); process.exit(0); })();
