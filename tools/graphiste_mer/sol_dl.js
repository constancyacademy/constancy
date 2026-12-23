// liste des objets dessinés dans la passe principale, image par image · window.__stepD(n, drive, force)
const T = __T(), W = __W(), r = T.renderer;
if (!r.__rbd0) { r.__rbd0 = r.renderBufferDirect; r.renderBufferDirect = function (camera, scene, geometry, material, object, group) { const L = window.__dl; if (L) { const rt = r.getRenderTarget(); L.push([object.id, material.id, rt ? (rt === T.FXR.comp.renderTarget1 ? 1 : rt === T.FXR.comp.renderTarget2 ? 2 : 9) : 0, object.isInstancedMesh ? object.count : -1, scene === T.scene ? 1 : 0]); if (!window.__ob[object.id]) window.__ob[object.id] = object; if (!window.__mt[material.id]) window.__mt[material.id] = material; } return r.__rbd0.apply(this, arguments); }; }
window.__ob = window.__ob || {}; window.__mt = window.__mt || {};
window.__stepD = async function (n, drive, force) {
  const T = __T(), W = __W(), gl = T.renderer.getContext(), out = [];
  for (let i = 0; i < n; i++) {
    if (force) { window.__virtOn = true; T.FXR.fail = false; T.FXR.on = true; T.FXR.auto = false; W.G.viewK = 1; }
    if (drive) { const c0 = W.G.car; c0.v = Math.min(drive.v || 25, Math.max(c0.v, 0) + 4); if (drive.h != null) c0.h = drive.h; if (drive.x != null) c0.x = drive.x; }
    const q = window.__q; window.__q = []; window.__dl = [];
    await new Promise(res => window.__raf0(t => {
      for (const cb of q) { try { cb(t); } catch (e) { console.error(e); } }
      const dl = window.__dl; window.__dl = null;
      try { if (T.renderer.getRenderTarget()) T.renderer.setRenderTarget(null); } catch (e) {}
      const BW = gl.drawingBufferWidth, BH = gl.drawingBufferHeight, row = [], p = new Uint8Array(4);
      for (const [u, v] of window.__solPts) { gl.readPixels(Math.floor(u * BW), Math.floor(v * BH), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, p); row.push([p[0], p[1], p[2]]); }
      const lum = q => 0.2126 * q[0] + 0.7152 * q[1] + 0.0722 * q[2]; let nd = 0; for (let k = 0; k < 4; k++) if (lum(row[k]) < 45) nd++;
      out.push({ dark: nd >= 3, px: row, dl, z: +W.G.car.z.toFixed(1), fx: !!T.FXR.on });
      res();
    }));
  }
  window.__fr = (window.__fr || []).concat(out);
  return out.map(f => ({ dark: f.dark, n: f.dl.length, main: f.dl.filter(d => d[2] === 1 || d[2] === 2).length, rts: [...new Set(f.dl.map(d => d[2]))].join(""), z: f.z, px0: f.px[0], fx: f.fx }));
};
return "ok";
