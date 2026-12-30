
// boot commun : MOB=1 téléphone, URL extra, renvoie {b,p,errs,cons}
const { chromium } = require('playwright');
module.exports = async function boot(page, extra, opts = {}) {
  const mob = !!process.env.MOB;
  const b = await chromium.launch({executablePath:'/usr/bin/google-chrome', args: ['--allow-file-access-from-files', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const land = !!process.env.LAND; const ctx = await b.newContext(land ? { viewport: { width: +(process.env.VW || 844), height: +(process.env.VH || 390) }, deviceScaleFactor: +(process.env.DPR || 1), hasTouch: true, isMobile: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1' } : mob ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: +(process.env.DPR || 1), hasTouch: true, isMobile: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1' } : { viewport: { width: +(process.env.VW || 1280), height: +(process.env.VH || 760) } });
  await ctx.route(/^https?:/, r => { const u = r.request().url(); if (/^https?:\/\/(localhost|127\.0\.0\.1)/.test(u)) return r.continue(); if (/fonts\.googleapis/.test(u)) return r.fulfill({ status: 200, contentType: 'text/css', body: '' }); return r.abort(); });
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  if (process.env.MEM) await ctx.addInitScript(() => { const M = window.__gm = { tex: 0, buf: 0, rb: 0, nt: 0, nb: 0, lost: 0 }; const P = WebGL2RenderingContext.prototype, T = new Map(), B = new Map(), R = new Map(); let ct = {}, cu = 0, cr = null; const cb = {};
    const w = (n, f) => { const o = P[n]; P[n] = function (...a) { const r = o.apply(this, a); try { f.call(this, a, r); } catch (e) {} return r; }; };
    w('activeTexture', a => { cu = a[0]; }); w('bindTexture', a => { ct[cu + '|' + a[0]] = a[1]; }); w('bindBuffer', a => { cb[a[0]] = a[1]; }); w('bindVertexArray', () => { delete cb[34963]; }); w('bindRenderbuffer', a => { cr = a[1]; });
    const tg = t => ct[cu + '|' + (t >= 34069 && t <= 34074 ? 34067 : t)], bpp = f => ({ 6408: 4, 6407: 4, 32856: 4, 35907: 4, 34842: 8, 34836: 16, 33321: 1, 33323: 2, 35898: 4, 33190: 4, 36012: 4, 33189: 2, 35056: 4, 33325: 2, 33327: 4, 34843: 8 })[f] || 4;
    const add = (t, k, n) => { const x = tg(t); if (!x) return; let m = T.get(x); if (!m) T.set(x, m = {}); const q = m[k] || 0; m[k] = n; M.tex += n - q; };
    w('texImage2D', a => { let wd, h; if (a.length >= 8) { wd = a[3]; h = a[4]; } else { const s = a[5]; wd = s.videoWidth || s.naturalWidth || s.width; h = s.videoHeight || s.naturalHeight || s.height; } add(a[0], a[0] + '|' + a[1], wd * h * bpp(a[2])); });
    w('texStorage2D', a => add(a[0], 's', a[3] * a[4] * bpp(a[2]) * (a[1] > 1 ? 4 / 3 : 1) * (a[0] === 34067 ? 6 : 1))); w('texImage3D', a => add(a[0], '3|' + a[1], a[3] * a[4] * a[5] * bpp(a[2]))); w('texStorage3D', a => add(a[0], 's3', a[3] * a[4] * a[5] * bpp(a[2]))); w('compressedTexImage2D', a => add(a[0], a[0] + '|' + a[1], (a[6] || a[5]).byteLength || 0));
    w('generateMipmap', a => { const x = tg(a[0]), m = x && T.get(x); if (m && !m.s && !m.mip) { let n = 0; for (const k in m) n += m[k]; m.mip = n / 3; M.tex += m.mip; } });
    w('deleteTexture', a => { const m = T.get(a[0]); if (m) { for (const k in m) M.tex -= m[k]; T.delete(a[0]); } }); w('bufferData', a => { const b = cb[a[0]]; if (!b) return; const n = typeof a[1] === 'number' ? a[1] : a[1] ? a[1].byteLength : 0; M.buf += n - (B.get(b) || 0); B.set(b, n); }); w('deleteBuffer', a => { M.buf -= B.get(a[0]) || 0; B.delete(a[0]); });
    const rb = (n) => { if (!cr) return; M.rb += n - (R.get(cr) || 0); R.set(cr, n); }; w('renderbufferStorage', a => rb(a[2] * a[3] * bpp(a[1]))); w('renderbufferStorageMultisample', a => rb(a[3] * a[4] * bpp(a[2]) * Math.max(1, a[1]))); w('deleteRenderbuffer', a => { M.rb -= R.get(a[0]) || 0; R.delete(a[0]); });
    window.__gmN = () => { M.nt = T.size; M.nb = B.size; return M; }; });
  const p = await ctx.newPage(); const errs = [], cons = [];
  p.on('pageerror', e => errs.push('PAGEERR ' + e.message.slice(0, 220)));
  p.on('console', m => { if (m.type() === 'error') cons.push(m.text().slice(0, 220)); });
  await p.goto(page + extra);
  return { b, ctx, p, errs, cons, mob };
};

