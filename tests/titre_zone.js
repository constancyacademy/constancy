// V310.156 · le grand titre « Tu es à … » ne doit jamais être à l'écran en même temps que la carte « Make it yours », un message d'aide, le taxi ou le feu
// node tests/titre_zone.js http://127.0.0.1:PORT/index.html sortie_ [tel|portrait]   (zip cg construit avec window.__ZTX)
const { chromium, devices } = require('playwright');
(async () => { const url = process.argv[2], out = process.argv[3] || '/tmp/tz_', mode = process.argv[4] || '';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(mode === 'tel' ? devices['iPhone 13 landscape'] : mode === 'portrait' ? { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 } : { viewport: { width: 1280, height: 720 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text().slice(0, 140)); });
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0) + 's'; await p.goto(url + '?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 }); console.log('EN JEU', T());
  if (mode) await p.touchscreen.tap(200, 200); else await p.mouse.click(640, 360);
  const S = () => p.evaluate(() => { const X = window.__ZTX(), z = document.getElementById('zoneT'), h = document.getElementById('help'); return { titre: !!(z && z.style.opacity === '1'), txt: z ? z.textContent.slice(0, 50) : '', look: !!document.getElementById('lookCard'), aide: !!(h && h.classList.contains('on')), tx: !!X.TX.on, feu: !!(X.FIRE.on && X.FIRE.st !== 'done') }; });
  let over = 0, titres = 0; const seen = new Set();
  const watch = async (ms, lbl) => { const tEnd = Date.now() + ms; while (Date.now() < tEnd) { const s = await S(); if (s.titre) titres++; if (s.titre && (s.look || s.aide || s.tx || s.feu)) { if (!over) await p.screenshot({ path: out + 'chevauchement.png' }); over++; } const k = JSON.stringify(s); if (!seen.has(k)) { seen.add(k); console.log('  ', lbl, ((Date.now() - t0) / 1000).toFixed(1) + 's', k); } await p.waitForTimeout(200); } };
  await p.waitForFunction(() => { const G = window.__ZTX().G; return G.mission && G.mission.type === 'livraison'; }, null, { timeout: 60000 });
  await p.evaluate(() => { window.__ZTX().P.proloM1 = 1; }); await watch(15000, 'debut'); await p.screenshot({ path: out + 'debut.png' }); await p.waitForTimeout(45000);
  await p.evaluate(async () => { const X = window.__ZTX(), G = X.G, M = G.mission; const c = G.onFoot ? G.me : G.car; c.x = M.dx + 2; c.z = M.dz + 2; c.v = 0; await new Promise(z => setTimeout(z, 1500)); }); console.log('LIVRAISON 1', T());
  await watch(16000, 'apres livraison'); await p.screenshot({ path: out + 'apres_livraison.png' });
  const vig = await p.evaluate(() => [...document.querySelectorAll('#lookCard img')].map(i => i.src)); console.log('VIGNETTES', vig.length); { const fs = require('fs'); vig.forEach((u, i) => fs.writeFileSync(out + 'vignette' + i + '.png', Buffer.from(u.split(',')[1], 'base64'))); }
  const lc = await p.$('#lookCard'); if (lc) await lc.screenshot({ path: out + 'carte_look.png' });
  await p.evaluate(() => { const x = document.querySelector('#lookCard [data-lk="x"]'); if (x) x.click(); });
  await p.evaluate(() => { const X = window.__ZTX(); X.ZT.cur = 'x'; }); await p.waitForTimeout(600); await watch(4000, 'titre?');
  await p.evaluate(() => { const X = window.__ZTX(); X.ZT.cur = 'y'; const h = document.getElementById('help'); if (h) h.classList.remove('on'); window.__ZTX().G.helpTimer = 0; }); await p.waitForTimeout(1600);
  const avant = await S(); await p.evaluate(() => { const X = window.__ZTX(); if (X.G.mission) X.G.mission = null; try { X.fireStart(true); } catch (e) { console.log('fire err ' + e.message); } });
  await p.waitForTimeout(500); const apres = await S(); console.log('FEU PENDANT LE TITRE · avant', JSON.stringify(avant), '· 0,5 s après', JSON.stringify(apres));
  await watch(6000, 'feu'); await p.screenshot({ path: out + 'feu.png' });
  console.log('TITRE VU', titres, 'relevés · CHEVAUCHEMENTS', over); console.log('ERR', errs.length ? errs.slice(0, 5).join(' | ') : 'none'); await b.close(); })();
