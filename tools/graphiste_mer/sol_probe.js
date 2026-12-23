// pose window.__stepP(n, drive) : avance la boucle du jeu d'une image à la fois et lit 6 points du sol juste après le rendu
const T = __T(), W = __W();
window.__solPts = [[0.12, 0.30], [0.88, 0.30], [0.25, 0.10], [0.75, 0.10], [0.06, 0.45], [0.94, 0.45]];
window.__stepP = async function (n, drive) {
  const T = __T(), W = __W(), gl = T.renderer.getContext(), out = [];
  for (let i = 0; i < n; i++) {
    if (drive) { const c0 = W.G.car; c0.v = Math.min(drive.v || 25, Math.max(c0.v, 0) + 4); if (drive.h != null) c0.h = drive.h; if (drive.x != null) c0.x = drive.x; }
    const q = window.__q; window.__q = [];
    await new Promise(r => window.__raf0(t => {
      for (const cb of q) { try { cb(t); } catch (e) { console.error(e); } }
      try { if (T.renderer.getRenderTarget()) T.renderer.setRenderTarget(null); } catch (e) {}
      const BW = gl.drawingBufferWidth, BH = gl.drawingBufferHeight, row = [], p = new Uint8Array(4);
      for (const [u, v] of window.__solPts) { gl.readPixels(Math.floor(u * BW), Math.floor(v * BH), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, p); row.push([p[0], p[1], p[2]]); }
      const G = T.GFX, c0 = W.G.car, Q = T.TELQ;
      out.push({ px: row, z: +c0.z.toFixed(1), x: +c0.x.toFixed(1), v: +c0.v.toFixed(1), cls: T.cv.className, pr: +T.renderer.getPixelRatio().toFixed(2), vk: +(W.G.viewK || 1).toFixed(2), fx: !!T.FXR.on, tn: Q ? Q.n : -1, K: G ? G.K.value : -1, R: G ? G.R.value.toArray().map(x => +x.toFixed(3)) : 0, w: G ? +G.w.toFixed(2) : -1, rk: G ? +G.rk.toFixed(2) : -1, nk: G ? +G.nk.toFixed(2) : -1, su: T.SNOW ? +T.SNOW.u.value.toFixed(3) : -1, sc: T.SNOW ? T.SNOW.c.value.toArray().map(x => +x.toFixed(3)) : 0, SC: G ? G.SC.value.toArray().map(x => +x.toFixed(3)) : 0, calls: T.renderer.info.render.calls, tri: T.renderer.info.render.triangles });
      r();
    }));
  }
  return out;
};
return "ok";
