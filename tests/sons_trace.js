// V310.147 · trace de TOUS les sons (oscillateurs, échantillons, boucles) d'une partie : à l'arrêt, en roulant (W), à pied · fonction appelante pour chacun
const { chromium } = require('playwright');
(async () => { const url = process.argv[2]; const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); window.__sndT = [];
    const AC = (window.AudioContext || window.webkitAudioContext).prototype; ['createOscillator', 'createBufferSource'].forEach(n => { const o = AC[n]; AC[n] = function (...a) { const node = o.apply(this, a); const fn = ((new Error().stack || '').match(/at [\w.$]+/g) || []).slice(1, 5).map(f => f.slice(3)).filter(f => !/^(Object|Array|Promise)$/.test(f)).join('<'); const st = node.start.bind(node); node.start = (...x) => { window.__sndT.push([(performance.now() / 1000).toFixed(1), n[6] + ' ' + fn + (node.buffer ? ' [' + node.buffer.duration.toFixed(2) + 's' + (node.loop ? ' BOUCLE' : '') + ']' : '')]); return st(...x); }; return node; }; }); });
  const p = await ctx.newPage(); await p.goto(url + '?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 }); await p.mouse.click(640, 360); await p.waitForTimeout(3000);
  const seg = async (name, ms) => { const t0 = await p.evaluate(() => performance.now() / 1000); await p.waitForTimeout(ms); console.log(name, JSON.stringify(await p.evaluate(t0 => { const c = {}; window.__sndT.filter(([t]) => +t > t0).forEach(([t, k]) => { (c[k] = c[k] || []).push((+t - t0).toFixed(1)); }); return Object.entries(c).sort((a, b) => b[1].length - a[1].length).map(([k, v]) => v.length + 'x ' + v.slice(0, 8).join(',') + ' | ' + k); }, t0), null, 1)); };
  await seg('ARRET 20 s', 20000);
  await p.keyboard.down('KeyW'); await seg('EN ROULANT 30 s', 30000); await p.keyboard.up('KeyW');
  await p.keyboard.press('KeyF'); await p.waitForTimeout(2000); await p.keyboard.down('KeyW'); await seg('A PIED 20 s', 20000); await p.keyboard.up('KeyW');
  await b.close(); })();
