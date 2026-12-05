// Sable surexposé la nuit (Thomas 5/12 19h02, capture CrazyGames) : la nuit sur la plage, avec et sans le halo rose du perso
// node tests/plage_nuit.js page.html out_prefix
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3];
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext({ viewport: { width: 1000, height: 560 } }); await ctx.route(/^https?:/, r => r.abort());
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1');
  await p.waitForFunction(() => { try { return window.__W().G.mode === 'play' && !document.getElementById('plLoad'); } catch (e) { return false; } }, null, { timeout: 900000, polling: 1000 });
  await p.waitForTimeout(3000);
  const info = await p.evaluate(() => { const W = window.__W(), T = window.__T(), G = W.G; document.querySelectorAll('.guide,#guide').forEach(e => e.remove());
    const o = G.onFoot ? G.me : G.car; o.x = W.HALF + 32; o.z = 30; window.__T().updateMe && window.__T().updateMe(); if (G.onFoot === false && window.__T().toggleCar) { try { window.__T().toggleCar(); } catch (e) {} } W.creatorSetHour(4); return { pied: G.onFoot, z: o.z }; });
  await p.waitForTimeout(9000);
  const lum = () => p.evaluate(() => { const T = window.__T(); let L = []; T.scene.traverse(x => { if (x.isPointLight && x.intensity > 0) L.push([x.color.getHexString(), +x.intensity.toFixed(2), +x.distance.toFixed(0), Math.round(x.position.x), Math.round(x.position.z)]); }); return L.slice(0, 12); });
  console.log('POSITION', JSON.stringify(info), 'LUMIÈRES', JSON.stringify(await lum()));
  await p.screenshot({ path: out + 'avec.png' });
  await p.evaluate(() => { const T = window.__T(); T.scene.traverse(x => { if (x.isPointLight && x.color.getHexString() === 'ff7fd0') Object.defineProperty(x, 'intensity', { get: () => 0, set: () => {} }); }); });
  await p.waitForTimeout(3000); await p.screenshot({ path: out + 'sans.png' });
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })();
