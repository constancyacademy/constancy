// Porte de chargement de Thomas (4/12 23h35), mesure À L'ŒIL : ce que le joueur voit de la barre, image par image (captures d'écran de la barre toutes les ~250 ms, même quand le jeu calcule)
// node tests/barre_visuelle.js http://127.0.0.1:PORT dossier_sortie [pc] [cpu=N] [wifi]  → puis python3 tests/barre_visuelle.py dossier_sortie
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const base = process.argv[2], out = process.argv[3], pc = process.argv.includes('pc'), wifi = process.argv.includes('wifi'), cpu = +((process.argv.find(a => /^cpu=/.test(a)) || 'cpu=1').split('=')[1]);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 } } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const cdp = await ctx.newCDPSession(p); await cdp.send('Network.enable'); if (!wifi) await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 10e6 / 8, uploadThroughput: 3e6 / 8 });
  if (cpu > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu });
  const t0 = Date.now(); await p.goto(base + '/index.html?nostat=1');
  await p.waitForSelector('#plLoad i', { timeout: 60000 });
  const r = await p.evaluate(() => { const e = document.querySelector('#plLoad i').parentElement.getBoundingClientRect(); return { x: Math.floor(e.left) - 2, y: Math.floor(e.top) - 2, width: Math.ceil(e.width) + 4, height: Math.ceil(e.height) + 4 }; });
  fs.writeFileSync(out + '/rect.json', JSON.stringify(r));
  // captures par le protocole du navigateur (ne passent pas par le script du jeu) · jusqu'à ce que l'écran soit parti
  let n = 0, gone = 0; const log = [];
  const check = setInterval(() => { p.evaluate(() => { const o = document.getElementById('plLoad'); return !o || o.style.opacity === '0'; }).then(g => { if (g && !gone) gone = Date.now() - t0; }).catch(() => {}); }, 400);
  while (!gone && Date.now() - t0 < 240000) { const t = Date.now() - t0; try { const { data } = await cdp.send('Page.captureScreenshot', { format: 'png', clip: { ...r, scale: 1 }, fromSurface: true }); fs.writeFileSync(`${out}/f${String(n).padStart(4, '0')}_${t}.png`, Buffer.from(data, 'base64')); n++; } catch (e) {} await new Promise(ok => setTimeout(ok, 200)); }
  clearInterval(check); const tp = await p.evaluate(() => (window.__stats || []).includes('partie-lancee')).catch(() => null);
  fs.writeFileSync(out + '/fin.json', JSON.stringify({ gone, n, errs, tp }));
  console.log('captures', n, '· écran parti à', (gone / 1000).toFixed(1), 's · ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
