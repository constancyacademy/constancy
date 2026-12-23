const T = __T(), W = __W(), gl = T.renderer.getContext();
window.__probe = () => { try { if (T.renderer.getRenderTarget()) T.renderer.setRenderTarget(null); } catch (e) {} const BW = gl.drawingBufferWidth, BH = gl.drawingBufferHeight, row = [], p = new Uint8Array(4); for (const [u, v] of window.__solPts) { gl.readPixels(Math.floor(u * BW), Math.floor(v * BH), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, p); row.push([p[0], p[1], p[2]]); } const lum = q => 0.2126 * q[0] + 0.7152 * q[1] + 0.0722 * q[2]; let nd = 0; for (let k = 0; k < 4; k++) if (lum(row[k]) < 45) nd++; return { dark: nd >= 3, px0: row[0], px2: row[2] }; };
window.__rfP = () => { T.rf(); return window.__probe(); };
window.__tp(0, -90, 0); window.__camK = null; await window.__step(3);
let i = 0, f = null; for (; i < 45; i++) { const o = await window.__stepD(1, { v: 25, h: 0, x: 0 }, true); f = o[0]; if (f.dark && i > 3) break; }
return { i, f };
