// Tâche 4 de l'Expert : pendant le message en roulant (carte « THOMS · CHANNEL 1 »), le bandeau de mission reste lisible (téléphone 390 × 844)
// node tests/talkie_bandeau.js page_test.html out_prefix
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/tkb_'; let bad = 0;
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  for (const [w, h, mob] of (process.env.PC ? [[1280, 720, 0]] : [[390, 844, 1], [1280, 720, 0]]).slice(0, process.env.UN ? 1 : 2)) {
    const ctx = await b.newContext(mob ? { viewport: { width: w, height: h }, isMobile: true, hasTouch: true } : { viewport: { width: w, height: h } }); await ctx.route(/^https?:/, r => r.abort());
    await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
    await p.goto('file://' + page + '?portail=cg&nostat=1');
    await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 500 });
    await p.waitForFunction(() => { const G = window.__W().G; return G.mission && G.mission.type === 'livraison'; }, null, { timeout: 120000, polling: 500 });
    await p.evaluate(() => { const G = window.__W().G, M = G.mission; window.__auto = () => ({ fwd: 0, side: 0, brake: true }); G.car.x = M.dx + 4; G.car.z = M.dz; G.car.v = 0; G.snapCam = true; });
    let seen = false; for (let i = 0; i < 60 && !seen; i++) { await p.waitForTimeout(1000); seen = await p.evaluate(() => { const t = document.getElementById('talkie'); return !!(t && t.classList.contains('roule') && t.getClientRects().length && +getComputedStyle(t).opacity > 0.05); }); }
    await p.waitForTimeout(2500);
    const r = await p.evaluate(() => { const o = {}; ['mission', 'talkie', 'mainGoal'].forEach(id => { const t = document.getElementById(id); if (!t || !t.getClientRects().length || getComputedStyle(t).visibility === 'hidden' || +getComputedStyle(t).opacity < 0.05) return; const a = t.getBoundingClientRect(); if (a.height > 2) o[id] = [Math.round(a.left), Math.round(a.top), Math.round(a.right), Math.round(a.bottom)]; }); return o; });
    await p.screenshot({ path: out + w + '.png' }); console.log(w, 'talkie vu', seen, JSON.stringify(r)); console.log('stats', (await p.evaluate(() => (window.__stats || []).slice(-25).join(' '))));
    const c = r.mission; for (const k of ['talkie', 'mainGoal']) { const a = r[k]; if (c && a && a[0] < c[2] && a[2] > c[0] && a[1] < c[3] && a[3] > c[1]) { bad++; console.log('chevauchement', k); } } if (!seen) bad++;
    console.log(w, 'erreurs', errs.length, errs.slice(0, 2).join(' | ')); bad += errs.length; await ctx.close(); }
  console.log(bad ? 'TALKIE BANDEAU : ROUGE' : 'TALKIE BANDEAU : VERT'); await b.close(); })();
