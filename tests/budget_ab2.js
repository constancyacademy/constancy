// Même image exacte : rendu avec le budget, puis sans, dans la même tâche JavaScript (caméra, temps et circulation identiques) · pixels différents
const { chromium } = require('/home/claude/pw/node_modules/playwright'); const fs = require('fs');
const SPOTS = [['depart', null], ['ville_sud', [0, 300, 3.14]], ['avenue', [-150, -200, 1.2]], ['campagne', [700, -400, 2.3]], ['plage', [-900, 500, 0.6]], ['nord', [200, -700, 0]], ['est', [1100, 100, -1.6]], ['ouest', [-1300, -300, 1.6]]];
(async () => { const url = process.argv[2]; const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio', '--disable-dev-shm-usage'] });
  const p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true })).newPage(); await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await p.goto(url); for (let i = 0; i < 200; i++) { await p.waitForTimeout(1500); const ok = await p.evaluate(() => { try { const T = window.__TG(); return T.G.mode === 'play' && T.G.playT0 && !document.getElementById('plLoad'); } catch (e) { return false; } }).catch(() => false); if (ok) break; }
  await p.waitForTimeout(10000);
  for (const [nm, pos] of SPOTS) { if (pos) await p.evaluate(([x, z, h]) => { const T = window.__TG(), c = T.G.car; c.x = x; c.z = z; c.h = h; c.v = 0; T.G.snapCam = true; }, pos); await p.waitForTimeout(6000);
    const r = await p.evaluate(() => { const T = window.__TG(), R = T.renderer, cv = R.domElement, B = T.BUD; const shot = () => { R.setRenderTarget(null); R.render(T.scene, T.camera); return { url: cv.toDataURL('image/png'), calls: R.info.render.calls }; };
      self.__budOff = false; B.on = true; T.budHide(); const a = shot(); B.on = false; T.budHide(); const o = shot(); B.on = true; T.budHide(); return { a, o, ff: Math.round(B.ff), px: Math.round(B.px) }; });
    const save = (u, f) => fs.writeFileSync(f, Buffer.from(u.split(',')[1], 'base64')); save(r.a.url, `/home/claude/cap/ab2_${nm}_on.png`); save(r.o.url, `/home/claude/cap/ab2_${nm}_off.png`);
    console.log(nm, 'appels avec budget', r.a.calls, '· sans', r.o.calls, '· brouillard', r.ff, '· px', r.px); }
  await b.close(); })();
