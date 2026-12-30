
// Essai accéléré : le jeu avance image par image à 60 i/s sans dessiner, on ne dessine que pour les captures. usage : const S = await sim(url)
const boot = require('./boot.js');
module.exports = async function (url, tag) { const O = '/home/user/w/out/' + tag + '_'; const { b, p, errs, cons } = await boot(url, ''); const L = q => p.evaluate(q => { const r = window.__L(q); return typeof r === 'object' ? JSON.stringify(r) : r; }, q).catch(e => 'ERR ' + e.message.slice(0, 300));
  if (process.env.PRE) for (let k = 0; k < 400; k++) { const r = await L(process.env.PRE); if (r === 'ok') break; await p.waitForTimeout(100); }
  for (let k = 0; k < 300; k++) { await p.waitForTimeout(700); const st = await p.evaluate(() => { let g = 'x'; try { g = window.__L('G.mode + "|" + !!G.started'); } catch (e) {} for (const id of ['quick', 'ok', 'cont', 'wgo', 'emLater']) { const e = document.getElementById(id); if (e && e.offsetParent) { e.click(); break; } } return g; }); if (/^play\|true/.test(st) && k > (+process.env.KMIN || 6)) break; }
  await L(`(() => { const g = document.getElementById("guide"); if (g) g.remove(); P.nightStart = false; creatorSetHour(13); ${process.env.KEEP ? "" : "G.mission = null;"} window.__auto = () => ({ fwd: 0, side: 0, brake: true });
    let t = performance.now(), Q = []; const R0 = window.requestAnimationFrame.bind(window), pn = performance.now.bind(performance); window.__R0 = R0; performance.now = () => t; window.requestAnimationFrame = f => { Q.push(f); return Q.length; };
    const rr = renderer.render.bind(renderer); window.__draw = false; renderer.render = (s, c) => { if (window.__draw) return rr(s, c); if (s === scene) scene.updateMatrixWorld(); };
    window.__step = (n, each) => { const lim = pn() + 25000; let i = 0; for (; i < n && pn() < lim; i++) { t += window.__dt || 1000 / 60; const q = Q; Q = []; for (const f of q) { try { f(t); } catch (e) { window.__se = (window.__se || 0) + 1; window.__sm = e.stack.slice(0, 300); } } if (each) each(i); } return i; }; return 1; })()`);
  p.on('console', m => { const t = m.text(); if (/^(STAT|QUIT)/.test(t)) { (S0.st = S0.st || []).push(t); if (process.env.STATS || /recharge|QUIT|perdu|cst/.test(t)) console.log('   ', t.slice(0, 300)); } }); const S0 = {}; await p.evaluate(() => { for (const n of ['webglcontextlost', 'webglcontextrestored']) window.addEventListener(n, e => { e.stopImmediatePropagation(); }, true); });
  await L('(() => { const s0 = stat; stat = function () { console.log("STAT " + arguments[0]); return s0.apply(this, arguments); }; addEventListener("beforeunload", () => console.log("QUIT " + new Error().stack)); return 1; })()');
  await L('(() => { glLost = function () {}; return 1; })()'); await p.waitForTimeout(1500);
  const step = (s, each) => L(`window.__step(${Math.round(s * 60)}, ${each || 'null'})`);
  const run = async s => { let n = Math.round(s * 60); while (n > 0) { const r = await L(`window.__step(${n})`); if (typeof r !== 'number' || !r) { console.log('pas', r); break; } n -= r; } };
  const shot = async n => { await L('(() => { window.__draw = true; window.__step(2); window.__draw = false; return 1; })()'); await p.screenshot({ path: O + n + '.jpg', type: 'jpeg', quality: 80, timeout: 90000 }).catch(e => console.log(n, e.message.slice(0, 80))); };
  const key = (c, k) => p.evaluate(([c, k]) => { dispatchEvent(new KeyboardEvent('keydown', { code: c, key: k, bubbles: true })); setTimeout(() => dispatchEvent(new KeyboardEvent('keyup', { code: c, key: k, bubbles: true })), 60); }, [c, k]);
  return { b, p, L, step, run, shot, key, errs, cons }; };

