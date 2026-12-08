// V310.214b + 214c · 1re livraison : client à 20 m pendant 20 s → livrée (r3-pres-20s), dépassement → r3-depasse + « U-turn », puis talkie sous le bandeau (téléphone)
// node tests/livraison1.js page_test.html out_prefix
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/liv1_'; let bad = 0;
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + page + '?portail=cg&nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 });
  await p.waitForFunction(() => { const G = window.__W().G; return G.mission && G.mission.type === 'livraison'; }, null, { timeout: 120000, polling: 500 });
  const r1 = await p.evaluate(async () => { const W = window.__W(), G = W.G, M = G.mission, wait = ms => new Promise(ok => setTimeout(ok, ms)); window.__auto = () => ({ fwd: 0, side: 0, brake: true });
    const put = d => { G.car.x = M.dx + d; G.car.z = M.dz; G.car.v = 0; G.snapCam = true; };
    put(25); await wait(2500); put(55); await wait(2500); const dep = (window.__stats || []).includes('r3-depasse'), help = (document.getElementById('help') || {}).textContent || '';
    put(20); const t0 = performance.now(); for (let i = 0; i < 90 && G.mission === M; i++) await wait(500); return { dep, help: help.slice(0, 80), livree: G.mission !== M, s: Math.round((performance.now() - t0) / 1000), stats: (window.__stats || []).filter(s => /r3-/.test(s)) }; });
  console.log('livraison', JSON.stringify(r1)); if (!r1.dep || !r1.livree || !r1.stats.includes('r3-pres-20s')) bad++;
  for (let i = 0; i < 40; i++) { const on = await p.evaluate(() => { const t = document.getElementById('talkie'); return !!(t && t.classList.contains('roule') && t.offsetParent); }); if (on) break; await p.waitForTimeout(1000); }
  await p.waitForTimeout(2500); const r2 = await p.evaluate(() => { const m = document.getElementById('mission'), c = m.getBoundingClientRect(), o = {}; ['talkie', 'mainGoal'].forEach(id => { const t = document.getElementById(id); if (!t || !t.offsetParent || getComputedStyle(t).visibility === 'hidden') return; const a = t.getBoundingClientRect(); o[id] = [Math.round(a.left), Math.round(a.top), Math.round(a.right), Math.round(a.bottom)]; }); o.mission = [Math.round(c.left), Math.round(c.top), Math.round(c.right), Math.round(c.bottom)]; o.roule = !!document.querySelector('#talkie.roule'); return o; });
  await p.screenshot({ path: out + 'talkie.png' }); console.log('talkie', JSON.stringify(r2)); for (const k of ['talkie', 'mainGoal']) { const a = r2[k], c = r2.mission; if (a && a[0] < c[2] && a[2] > c[0] && a[1] < c[3]) bad++; }
  console.log('erreurs', errs.length, errs.slice(0, 3).join(' | ')); console.log(bad || errs.length ? 'LIVRAISON 1 : ROUGE' : 'LIVRAISON 1 : VERT'); await b.close(); })();
