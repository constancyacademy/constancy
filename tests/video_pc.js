// V310.194 · vidéo de chargement : ordinateur = v2 horizontale plein écran avec bruitages (son ouvert), téléphone = v1 verticale muette · V310.203 : v3 (téléphone) et v4 (ordinateur), sans la vieille voiture
// node tests/video_pc.js page.html out_prefix [tel]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/vpc_', tel = process.argv.includes('tel');
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext(tel ? { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true } : { viewport: { width: 1440, height: 900 } });
  await ctx.route(/^https?:/, r => r.abort());
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?portail=cg&nostat=1'); await p.waitForSelector('#plLoad', { timeout: 60000 }); await p.waitForTimeout(5000);
  const st = () => p.evaluate(() => { const v = document.querySelector('#plSlides video'); const r = v ? v.getBoundingClientRect() : null; return v ? { src: (v.currentSrc || v.src).split('/').pop(), muet: v.muted, vol: v.volume, t: +v.currentTime.toFixed(2), lit: !v.paused, l: Math.round(r.width), h: Math.round(r.height), stats: (window.__stats || []).filter(s => /chargement|son-/.test(s)) } : null; });
  const a = await st(); console.log('PENDANT LE CHARGEMENT', JSON.stringify(a)); await p.screenshot({ path: out + 'chargement.png' });
  await p.waitForFunction(() => !document.getElementById('plLoad'), null, { timeout: 900000, polling: 500 }); await p.waitForTimeout(2500);
  const c = await p.evaluate(() => { const v = document.querySelector('#plSlides video'); return v ? { lit: !v.paused, src: v.getAttribute('src') } : 'retirée'; }); console.log('EN JEU', JSON.stringify(c));
  const ok = tel ? (a && /v3\.mp4/.test(a.src) && a.muet && a.lit) : (a && /v4\.mp4/.test(a.src) && !a.muet && a.lit && a.l >= 1430 && a.stats.includes('chargement-bruitages')) && (c === 'retirée' || !c.lit);
  console.log(ok ? (tel ? 'OK   téléphone : vidéo verticale v3 (V310.203), muette' : 'OK   ordinateur : vidéo horizontale plein écran, bruitages audibles, coupés quand la partie commence') : 'ÉCHEC'); console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); process.exit(ok && !errs.length ? 0 : 1); })();
