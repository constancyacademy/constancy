const { chromium } = require('playwright'); const fs = require('fs');
module.exports = async function boot(opt={}) {
  const VD='/root/vendor'; const b = await chromium.launch({ args: ['--allow-file-access-from-files','--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 432, height: 768 }, deviceScaleFactor: 2.5, isMobile: true, hasTouch: true, userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
  const p = await ctx.newPage(); const MAP = {}; for (const l of fs.readFileSync(VD + '/map.txt', 'utf8').trim().split('\n')) { const [u, f] = l.split(' '); MAP[u] = VD + '/' + f; } MAP['https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js'] = VD + '/three.min.js';
  await ctx.route(/^https?:/, r => { const u = r.request().url(); if (MAP[u]) return r.fulfill({ path: MAP[u], contentType: 'application/javascript' }); return r.abort(); });
  await p.addInitScript(() => { const rP = performance.now.bind(performance), rD = Date.now, rRAF = window.requestAnimationFrame.bind(window); let fz = false, vt = 0, q = []; const d0 = rD(), p0 = rP();
    performance.now = () => fz ? vt : rP(); Date.now = () => fz ? Math.round(d0 + (vt - p0)) : rD();
    window.requestAnimationFrame = cb => { if (!fz) return rRAF(cb); q.push(cb); return q.length; };
    window.__freeze = () => { vt = rP(); fz = true; }; window.__step = ms => { vt += ms; const c = q; q = []; for (const f of c) { try { f(vt); } catch (e) { console.log('STEPERR ' + e.message); } } return c.length; }; });
  p.on('pageerror', e => console.log('PAGEERR', e.message)); p.on('console', m => { const t=m.text(); if (t.startsWith('LOG')) console.log(t); });
  await p.goto('file:///home/claude/constancy/index_cap.html?nostat=1', { timeout: 300000 });
  return {b,ctx,p};
}
