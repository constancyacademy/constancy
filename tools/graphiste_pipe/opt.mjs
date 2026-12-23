// Chaîne d'allègement des modèles Tripo pour Constancy : City Driver
// usage : node pipe/opt.mjs brut.glb sortie.glb --tris 2000 --mode vc|tex [--tex 512] [--bake 512] [--cw 1.0] [--blend 0.5] [--q 82]
// mode vc  : couleur de la texture cuite dans les sommets (COLOR_0 linéaire, comme les modèles « 3 » du jeu), aucune texture
// mode tex : texture gardée, réduite à --tex pixels (JPEG), UV conservées
import { NodeIO, Document } from '@gltf-transform/core';
import { ALL_EXTENSIONS, EXTTextureWebP } from '@gltf-transform/extensions';
import { quantize, meshopt, prune } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
import sharp from 'sharp';
import fs from 'fs';

const args = process.argv.slice(2);
const inp = args[0], out = args[1];
const opt = { smooth: 0, tris: 2000, mode: 'vc', tex: 512, bake: 512, cw: 1.0, nw: 0.4, uw: 2.0, blend: 0.5, q: 82, err: 0.08, cbits: 10, prune: 1 };
for (let i = 2; i < args.length; i += 2) { const k = args[i].replace(/^--/, ''); opt[k] = isNaN(+args[i + 1]) ? args[i + 1] : +args[i + 1]; }

const geo = opt.mode === 'geo', vc = opt.mode === 'vc' || geo;
await MeshoptDecoder.ready; await MeshoptEncoder.ready; await MeshoptSimplifier.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const doc = await io.read(inp);
const root = doc.getRoot();

const s2l = v => v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
const l2s = v => v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - 0.055;

// --- 1. tout rassembler dans le repère monde ---
const texCache = new Map();
async function texOf(mat, size) {
  const t = mat && mat.getBaseColorTexture(); if (!t) return null;
  const key = t.getName() + '|' + (t.getImage() ? t.getImage().byteLength : 0) + '|' + size;
  if (texCache.has(key)) return texCache.get(key);
  const img = sharp(Buffer.from(t.getImage()));
  const { data, info } = await img.resize(size, size, { fit: 'fill', kernel: 'lanczos3' }).removeAlpha().raw().toBuffer({ resolveWithObject: true });
  const o = { data, w: info.width, h: info.height, raw: Buffer.from(t.getImage()), mime: t.getMimeType() };
  texCache.set(key, o); return o;
}
function sample(T, u, v) { // bilinéaire, répétition
  u = u - Math.floor(u); v = v - Math.floor(v);
  const x = u * T.w - 0.5, y = v * T.h - 0.5, x0 = Math.floor(x), y0 = Math.floor(y), fx = x - x0, fy = y - y0;
  const px = (xx, yy) => { xx = (xx + T.w) % T.w; yy = (yy + T.h) % T.h; const i = (yy * T.w + xx) * 3; return [T.data[i], T.data[i + 1], T.data[i + 2]]; };
  const a = px(x0, y0), b = px(x0 + 1, y0), c = px(x0, y0 + 1), d = px(x0 + 1, y0 + 1), r = [0, 0, 0];
  for (let k = 0; k < 3; k++) r[k] = ((a[k] * (1 - fx) + b[k] * fx) * (1 - fy) + (c[k] * (1 - fx) + d[k] * fx) * fy) / 255;
  return r;
}
const P = [], N = [], C = [], U = [], I = []; let base = 0, srcTris = 0, srcTex = null, matName = '';
const stats = { prims: 0, mats: new Set() };
for (const scene of root.listScenes()) scene.traverse(node => {
  const mesh = node.getMesh(); if (!mesh) return; const M = node.getWorldMatrix();
  for (const prim of mesh.listPrimitives()) { if (prim.getMode() !== 4) continue; stats.prims++;
    const pos = prim.getAttribute('POSITION'), nor = prim.getAttribute('NORMAL'), uv = prim.getAttribute('TEXCOORD_0'), col = prim.getAttribute('COLOR_0'), idx = prim.getIndices(), mat = prim.getMaterial();
    stats.mats.add(mat ? mat.getName() : '');
    const n = pos.getCount(), p = [0, 0, 0], q = [0, 0, 0], t = [0, 0], cc = [1, 1, 1, 1];
    I.push({ base, n, idx: idx ? Array.from(idx.getArray()) : [...Array(n).keys()], mat, hasUV: !!uv, hasCol: !!col, hasNor: !!nor });
    for (let i = 0; i < n; i++) {
      pos.getElement(i, p);
      P.push(M[0] * p[0] + M[4] * p[1] + M[8] * p[2] + M[12], M[1] * p[0] + M[5] * p[1] + M[9] * p[2] + M[13], M[2] * p[0] + M[6] * p[1] + M[10] * p[2] + M[14]);
      if (nor) { nor.getElement(i, q); const x = M[0] * q[0] + M[4] * q[1] + M[8] * q[2], y = M[1] * q[0] + M[5] * q[1] + M[9] * q[2], z = M[2] * q[0] + M[6] * q[1] + M[10] * q[2], l = Math.hypot(x, y, z) || 1; N.push(x / l, y / l, z / l); } else N.push(0, 0, 0);
      if (uv) { uv.getElement(i, t); U.push(t[0], t[1]); } else U.push(0, 0);
      if (col) { col.getElement(i, cc); C.push(cc[0], cc[1], cc[2]); } else C.push(1, 1, 1);
    }
    base += n; srcTris += (idx ? idx.getCount() : n) / 3;
  }
});
const nV = P.length / 3;
// couleurs : texture × facteur × couleur de sommet (tout en linéaire)
let anyTex = false;
for (const g of I) {
  const f = g.mat ? g.mat.getBaseColorFactor() : [1, 1, 1, 1];
  const T = g.hasUV && !geo ? await texOf(g.mat, opt.bake) : null; if (T) { anyTex = true; if (!srcTex) { srcTex = T; matName = g.mat.getName(); } }
  for (let i = g.base; i < g.base + g.n; i++) {
    let r = C[i * 3] * f[0], gg = C[i * 3 + 1] * f[1], b = C[i * 3 + 2] * f[2];
    if (T) { const s = sample(T, U[i * 2], U[i * 2 + 1]); r *= s2l(s[0]); gg *= s2l(s[1]); b *= s2l(s[2]); }
    C[i * 3] = r; C[i * 3 + 1] = gg; C[i * 3 + 2] = b;
  }
}
let indices = []; for (const g of I) for (const k of g.idx) indices.push(g.base + k);
// normales manquantes : calculées par face
if (I.some(g => !g.hasNor)) { const acc = new Float32Array(nV * 3); for (let i = 0; i < indices.length; i += 3) { const a = indices[i], b = indices[i + 1], c = indices[i + 2]; const ux = P[b * 3] - P[a * 3], uy = P[b * 3 + 1] - P[a * 3 + 1], uz = P[b * 3 + 2] - P[a * 3 + 2], vx = P[c * 3] - P[a * 3], vy = P[c * 3 + 1] - P[a * 3 + 1], vz = P[c * 3 + 2] - P[a * 3 + 2]; const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; for (const k of [a, b, c]) { acc[k * 3] += nx; acc[k * 3 + 1] += ny; acc[k * 3 + 2] += nz; } } for (let i = 0; i < nV; i++) { const l = Math.hypot(acc[i * 3], acc[i * 3 + 1], acc[i * 3 + 2]) || 1; N[i * 3] = acc[i * 3] / l; N[i * 3 + 1] = acc[i * 3 + 1] / l; N[i * 3 + 2] = acc[i * 3 + 2] / l; } }

// --- 1 bis. mode vc : les coutures d'UV ne servent plus, on soude les sommets de même position et de normale proche ---
let PP = P, NN = N, CC = C, UU = U, nW = nV;
if (vc) {
  const rm = MeshoptSimplifier.generatePositionRemap(new Float32Array(P), 3), cosA = Math.cos((opt.crease || 40) * Math.PI / 180);
  const clusters = new Map(), newOf = new Uint32Array(nV), wP = [], wN = [], wC = [], cnt = [];
  for (let i = 0; i < nV; i++) { const c = rm[i]; let L = clusters.get(c); if (!L) { L = []; clusters.set(c, L); }
    let hit = -1; for (const j of L) { const l = Math.hypot(wN[j * 3], wN[j * 3 + 1], wN[j * 3 + 2]) || 1; if ((wN[j * 3] * N[i * 3] + wN[j * 3 + 1] * N[i * 3 + 1] + wN[j * 3 + 2] * N[i * 3 + 2]) / l > cosA) { hit = j; break; } }
    if (hit < 0) { hit = cnt.length; L.push(hit); wP.push(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]); wN.push(0, 0, 0); wC.push(0, 0, 0); cnt.push(0); }
    for (let k = 0; k < 3; k++) { wN[hit * 3 + k] += N[i * 3 + k]; wC[hit * 3 + k] += C[i * 3 + k]; } cnt[hit]++; newOf[i] = hit; }
  nW = cnt.length; for (let j = 0; j < nW; j++) { const l = Math.hypot(wN[j * 3], wN[j * 3 + 1], wN[j * 3 + 2]) || 1; for (let k = 0; k < 3; k++) { wN[j * 3 + k] /= l; wC[j * 3 + k] /= cnt[j]; } }
  const ni = []; for (let i = 0; i < indices.length; i += 3) { const a = newOf[indices[i]], b = newOf[indices[i + 1]], c = newOf[indices[i + 2]]; if (a !== b && b !== c && a !== c) ni.push(a, b, c); }
  indices = ni; PP = wP; NN = wN; CC = wC; UU = new Array(nW * 2).fill(0);
}
if (vc) { // la suite travaille sur les tableaux soudés
  P.length = 0; N.length = 0; C.length = 0; U.length = 0;
  for (let i = 0; i < PP.length; i++) { P.push(PP[i]); N.push(NN[i]); C.push(CC[i]); } for (let i = 0; i < UU.length; i++) U.push(UU[i]);
}
// --- 1 ter. lissage léger (Taubin) avant l'allègement : le petit relief part dans la texture, le maillage garde la grande forme ---
if (geo && opt.smooth > 0) { const n = P.length / 3, cls = MeshoptSimplifier.generatePositionRemap(new Float32Array(P), 3), nb = new Map();
  const link = (a, b) => { if (a === b) return; let s = nb.get(a); if (!s) { s = new Set(); nb.set(a, s); } s.add(b); };
  for (let i = 0; i < indices.length; i += 3) { const a = cls[indices[i]], b = cls[indices[i + 1]], c = cls[indices[i + 2]]; link(a, b); link(b, a); link(b, c); link(c, b); link(a, c); link(c, a); }
  const X = new Float64Array(P), pass = k => { const D = new Float64Array(n * 3); nb.forEach((S, a) => { let x = 0, y = 0, z = 0; S.forEach(b => { x += X[b * 3]; y += X[b * 3 + 1]; z += X[b * 3 + 2]; }); const m = S.size; D[a * 3] = x / m - X[a * 3]; D[a * 3 + 1] = y / m - X[a * 3 + 1]; D[a * 3 + 2] = z / m - X[a * 3 + 2]; }); nb.forEach((S, a) => { X[a * 3] += k * D[a * 3]; X[a * 3 + 1] += k * D[a * 3 + 1]; X[a * 3 + 2] += k * D[a * 3 + 2]; }); };
  for (let it = 0; it < opt.smooth; it++) { pass(0.5); pass(-0.53); }
  for (let i = 0; i < n; i++) { const c = cls[i]; P[i * 3] = X[c * 3]; P[i * 3 + 1] = X[c * 3 + 1]; P[i * 3 + 2] = X[c * 3 + 2]; } }
const nV2 = P.length / 3;
// --- 2. simplification avec attributs ---
const pos = new Float32Array(P), idx = new Uint32Array(indices);
const stride = vc ? 6 : 5, attr = new Float32Array(nV2 * stride);
for (let i = 0; i < nV2; i++) {
  attr[i * stride] = N[i * 3]; attr[i * stride + 1] = N[i * 3 + 1]; attr[i * stride + 2] = N[i * 3 + 2];
  if (vc) { attr[i * stride + 3] = l2s(C[i * 3]); attr[i * stride + 4] = l2s(C[i * 3 + 1]); attr[i * stride + 5] = l2s(C[i * 3 + 2]); }
  else { attr[i * stride + 3] = U[i * 2]; attr[i * stride + 4] = U[i * 2 + 1]; }
}
const weights = geo ? [opt.nw, opt.nw, opt.nw, 0, 0, 0] : vc ? [opt.nw, opt.nw, opt.nw, opt.cw, opt.cw, opt.cw] : [opt.nw, opt.nw, opt.nw, opt.uw, opt.uw];
const target = Math.min(idx.length, Math.round(opt.tris) * 3);
let simp = idx, errOut = 0;
if (target < idx.length) {
  const flags = opt.prune ? ['Prune'] : [];
  [simp, errOut] = MeshoptSimplifier.simplifyWithAttributes(idx, pos, 3, attr, stride, weights, null, target, opt.err, flags);
  if (simp.length > target * 1.15) { // l'erreur limite a bloqué : on relâche
    [simp, errOut] = MeshoptSimplifier.simplifyWithAttributes(idx, pos, 3, attr, stride, weights, null, target, 0.5, flags);
  }
}
let [remap, unique] = MeshoptSimplifier.compactMesh(simp);
let fP = new Float32Array(unique * 3), fN = new Float32Array(unique * 3), fC = new Float32Array(unique * 3), fU = new Float32Array(unique * 2);
const keepOf = new Int32Array(nV2).fill(-1);
for (let i = 0; i < nV2; i++) { const r = remap[i]; if (r === 0xffffffff) continue; keepOf[i] = r; for (let k = 0; k < 3; k++) { fP[r * 3 + k] = P[i * 3 + k]; fN[r * 3 + k] = N[i * 3 + k]; fC[r * 3 + k] = C[i * 3 + k]; } fU[r * 2] = U[i * 2]; fU[r * 2 + 1] = U[i * 2 + 1]; }

// --- 3. couleur moyenne autour de chaque sommet gardé (lisse le bruit de la texture) ---
if (vc && !geo && opt.blend > 0 && unique < nV2) {
  // grille spatiale des sommets gardés
  let mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9]; for (let i = 0; i < unique; i++) for (let k = 0; k < 3; k++) { mn[k] = Math.min(mn[k], fP[i * 3 + k]); mx[k] = Math.max(mx[k], fP[i * 3 + k]); }
  const diag = Math.hypot(mx[0] - mn[0], mx[1] - mn[1], mx[2] - mn[2]), cell = diag / Math.max(4, Math.cbrt(unique) * 1.5), grid = new Map();
  const key = (x, y, z) => Math.floor((x - mn[0]) / cell) + ',' + Math.floor((y - mn[1]) / cell) + ',' + Math.floor((z - mn[2]) / cell);
  for (let i = 0; i < unique; i++) { const k = key(fP[i * 3], fP[i * 3 + 1], fP[i * 3 + 2]); if (!grid.has(k)) grid.set(k, []); grid.get(k).push(i); }
  const acc = new Float64Array(unique * 4);
  for (let i = 0; i < nV2; i++) { const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2], gx = Math.floor((x - mn[0]) / cell), gy = Math.floor((y - mn[1]) / cell), gz = Math.floor((z - mn[2]) / cell); let best = -1, bd = 1e18;
    for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (let c = -1; c <= 1; c++) { const L = grid.get((gx + a) + ',' + (gy + b) + ',' + (gz + c)); if (!L) continue; for (const j of L) { const dn = N[i * 3] * fN[j * 3] + N[i * 3 + 1] * fN[j * 3 + 1] + N[i * 3 + 2] * fN[j * 3 + 2]; if (dn < 0.3) continue; const d = (x - fP[j * 3]) ** 2 + (y - fP[j * 3 + 1]) ** 2 + (z - fP[j * 3 + 2]) ** 2; if (d < bd) { bd = d; best = j; } } }
    if (best >= 0) { acc[best * 4] += C[i * 3]; acc[best * 4 + 1] += C[i * 3 + 1]; acc[best * 4 + 2] += C[i * 3 + 2]; acc[best * 4 + 3]++; } }
  for (let j = 0; j < unique; j++) { const n = acc[j * 4 + 3]; if (n < 2) continue; for (let k = 0; k < 3; k++) fC[j * 3 + k] = fC[j * 3 + k] * (1 - opt.blend) + (acc[j * 4 + k] / n) * opt.blend; }
}

// --- 3 bis. mode geo : normales recalculées sur le maillage allégé (pondérées par l'aire) ---
if (geo) { fN.fill(0); for (let i = 0; i < simp.length; i += 3) { const a = simp[i], b = simp[i + 1], c = simp[i + 2]; const ux = fP[b * 3] - fP[a * 3], uy = fP[b * 3 + 1] - fP[a * 3 + 1], uz = fP[b * 3 + 2] - fP[a * 3 + 2], vx = fP[c * 3] - fP[a * 3], vy = fP[c * 3 + 1] - fP[a * 3 + 1], vz = fP[c * 3 + 2] - fP[a * 3 + 2]; const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; for (const k of [a, b, c]) { fN[k * 3] += nx; fN[k * 3 + 1] += ny; fN[k * 3 + 2] += nz; } } for (let i = 0; i < unique; i++) { const l = Math.hypot(fN[i * 3], fN[i * 3 + 1], fN[i * 3 + 2]) || 1; fN[i * 3] /= l; fN[i * 3 + 1] /= l; fN[i * 3 + 2] /= l; } }
// --- 3 ter. mode geo, --split degrés : arêtes vives. Autour de chaque sommet, les faces sont regroupées par orientation (écart à la plus grande face du groupe sous l'angle donné) et le sommet est dédoublé par groupe : un panneau plat garde une normale droite au lieu de prendre celle de son chanfrein ---
if (geo && opt.split > 0) {
  const nT = simp.length / 3, fn = new Float32Array(nT * 3), fa = new Float32Array(nT), cosS = Math.cos(opt.split * Math.PI / 180), inc = Array.from({ length: unique }, () => []);
  for (let t = 0; t < nT; t++) { const a = simp[t * 3], b = simp[t * 3 + 1], c = simp[t * 3 + 2]; const ux = fP[b * 3] - fP[a * 3], uy = fP[b * 3 + 1] - fP[a * 3 + 1], uz = fP[b * 3 + 2] - fP[a * 3 + 2], vx = fP[c * 3] - fP[a * 3], vy = fP[c * 3 + 1] - fP[a * 3 + 1], vz = fP[c * 3 + 2] - fP[a * 3 + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz); fa[t] = l / 2; if (l > 0) { fn[t * 3] = nx / l; fn[t * 3 + 1] = ny / l; fn[t * 3 + 2] = nz / l; } else fn[t * 3 + 1] = 1;
    inc[a].push(t); inc[b].push(t); inc[c].push(t); }
  const oP = [], oN = [], oI = new Uint32Array(simp.length);
  for (let v = 0; v < unique; v++) { const L = inc[v].slice().sort((x, y) => fa[y] - fa[x]), used = new Set();
    for (const s of L) { if (used.has(s)) continue; const grp = [];
      for (const t of L) if (!used.has(t) && fn[s * 3] * fn[t * 3] + fn[s * 3 + 1] * fn[t * 3 + 1] + fn[s * 3 + 2] * fn[t * 3 + 2] >= cosS) { grp.push(t); used.add(t); }
      let nx = 0, ny = 0, nz = 0; for (const t of grp) { nx += fn[t * 3] * fa[t]; ny += fn[t * 3 + 1] * fa[t]; nz += fn[t * 3 + 2] * fa[t]; }
      let l = Math.hypot(nx, ny, nz); if (!(l > 0)) { nx = fn[s * 3]; ny = fn[s * 3 + 1]; nz = fn[s * 3 + 2]; l = 1; }
      const id = oP.length / 3; oP.push(fP[v * 3], fP[v * 3 + 1], fP[v * 3 + 2]); oN.push(nx / l, ny / l, nz / l);
      for (const t of grp) for (let k = 0; k < 3; k++) if (simp[t * 3 + k] === v) oI[t * 3 + k] = id; } }
  simp = oI; fP = new Float32Array(oP); fN = new Float32Array(oN); unique = oP.length / 3;
}
// --- 3 quater. mode geo, --split négatif : faces plates. Seules les grandes zones planes (faces voisines à moins de --plantol degrés de la plus grande, aire d'au moins --plan % du modèle) prennent leur normale exacte.
// Autour d'un sommet, une face voisine se fond dans la zone plane (elle prend sa normale à ce sommet) si elle penche de moins de --fondu degrés (35), ou de moins de |split| degrés quand elle est petite (un dixième de la zone au plus : chanfrein). Les autres gardent une normale lisse à part. Hors des zones planes, rien ne change : les parties rondes ou bosselées restent lisses. ---
if (geo && opt.split < 0) {
  const nT = simp.length / 3, fn = new Float32Array(nT * 3), fa = new Float32Array(nT), cosS = Math.cos(-opt.split * Math.PI / 180), cosF = Math.cos((opt.fondu ?? 35) * Math.PI / 180), cosT = Math.cos((opt.plantol ?? 5) * Math.PI / 180), inc = Array.from({ length: unique }, () => []);
  const E = new Map(); let total = 0;
  for (let t = 0; t < nT; t++) { const a = simp[t * 3], b = simp[t * 3 + 1], c = simp[t * 3 + 2]; const ux = fP[b * 3] - fP[a * 3], uy = fP[b * 3 + 1] - fP[a * 3 + 1], uz = fP[b * 3 + 2] - fP[a * 3 + 2], vx = fP[c * 3] - fP[a * 3], vy = fP[c * 3 + 1] - fP[a * 3 + 1], vz = fP[c * 3 + 2] - fP[a * 3 + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz); fa[t] = l / 2; total += l / 2; if (l > 0) { fn[t * 3] = nx / l; fn[t * 3 + 1] = ny / l; fn[t * 3 + 2] = nz / l; } else fn[t * 3 + 1] = 1;
    inc[a].push(t); inc[b].push(t); inc[c].push(t);
    for (const [x, y] of [[a, b], [b, c], [c, a]]) { const k = x < y ? x * unique + y : y * unique + x; const L = E.get(k); if (L) L.push(t); else E.set(k, [t]); } }
  const adj = Array.from({ length: nT }, () => []); for (const L of E.values()) for (const x of L) for (const y of L) if (x !== y) adj[x].push(y);
  const dot = (i, j) => fn[i * 3] * fn[j * 3] + fn[i * 3 + 1] * fn[j * 3 + 1] + fn[i * 3 + 2] * fn[j * 3 + 2];
  const reg = new Int32Array(nT).fill(-1), mark = new Int32Array(nT).fill(-1), regN = [], regA = [], minA = (opt.plan ?? 1) / 100 * total; let aire = 0;
  for (const s of Array.from({ length: nT }, (_, i) => i).sort((x, y) => fa[y] - fa[x])) { if (reg[s] >= 0 || !(fa[s] > 0)) continue;
    const q = [s], mem = []; mark[s] = s; let A = 0;
    while (q.length) { const t = q.pop(); mem.push(t); A += fa[t]; for (const u of adj[t]) if (reg[u] < 0 && mark[u] !== s && dot(s, u) >= cosT) { mark[u] = s; q.push(u); } }
    if (A < minA) continue;
    let nx = 0, ny = 0, nz = 0; for (const t of mem) { nx += fn[t * 3] * fa[t]; ny += fn[t * 3 + 1] * fa[t]; nz += fn[t * 3 + 2] * fa[t]; } const l = Math.hypot(nx, ny, nz) || 1, id = regN.length / 3; regN.push(nx / l, ny / l, nz / l); regA.push(A); for (const t of mem) reg[t] = id; }
  // deux zones planes voisines à moins de --courbe degrés : une surface courbe à facettes, pas deux panneaux. De taille comparable (rapport sous 4), les deux redeviennent lisses, sinon la petite seule (chanfrein)
  const cosC = Math.cos((opt.courbe ?? 70) * Math.PI / 180), hors = new Set(), vus = new Set();
  // anneau : les faces hors zone autour des sommets de la zone. Si celles qui penchent doucement (de --plantol à --doux degrés, 60) pèsent au moins --anneau fois l'aire de la zone (0,4), la zone est un morceau de surface courbe ou bosselée : elle redevient lisse
  const cosD = Math.cos((opt.doux ?? 60) * Math.PI / 180), ring = regA.map(() => 0), compte = new Set(); let nAnneau = 0;
  for (let v = 0; v < unique; v++) { const rs = new Set(); for (const t of inc[v]) if (reg[t] >= 0) rs.add(reg[t]); if (!rs.size) continue;
    for (const r of rs) for (const t of inc[v]) { if (reg[t] === r) continue; const k = r * nT + t; if (compte.has(k)) continue; compte.add(k); const d = fn[t * 3] * regN[r * 3] + fn[t * 3 + 1] * regN[r * 3 + 1] + fn[t * 3 + 2] * regN[r * 3 + 2]; if (d >= cosD && d < cosT) ring[r] += fa[t]; } }
  for (let r = 0; r < regA.length; r++) if (ring[r] >= (opt.anneau ?? 0.4) * regA[r]) { hors.add(r); nAnneau++; }
  for (const L of E.values()) for (const x of L) for (const y of L) { const r1 = reg[x], r2 = reg[y]; if (r1 < 0 || r2 < 0 || r1 >= r2 || hors.has(r1) || hors.has(r2)) continue; const k = r1 * 65536 + r2; if (vus.has(k)) continue; vus.add(k);
    if (regN[r1 * 3] * regN[r2 * 3] + regN[r1 * 3 + 1] * regN[r2 * 3 + 1] + regN[r1 * 3 + 2] * regN[r2 * 3 + 2] < cosC) continue;
    const g = regA[r1] >= regA[r2] ? r1 : r2, m = g === r1 ? r2 : r1; hors.add(m); if (regA[g] < 4 * regA[m]) hors.add(g); }
  for (let t = 0; t < nT; t++) if (reg[t] >= 0) { if (hors.has(reg[t])) reg[t] = -1; else aire += fa[t]; }
  const oP = [], oN = [], oI = new Uint32Array(simp.length); let nEclat = 0;
  const pose = (v, nx, ny, nz) => { const id = oP.length / 3; oP.push(fP[v * 3], fP[v * 3 + 1], fP[v * 3 + 2]); oN.push(nx, ny, nz); return id; };
  const lie = (t, v, id) => { for (let k = 0; k < 3; k++) if (simp[t * 3 + k] === v) oI[t * 3 + k] = id; };
  for (let v = 0; v < unique; v++) { const L = inc[v], regs = [...new Set(L.map(t => reg[t]).filter(r => r >= 0))];
    if (!regs.length) { const id = pose(v, fN[v * 3], fN[v * 3 + 1], fN[v * 3 + 2]); for (const t of L) lie(t, v, id); continue; }
    const ids = new Map(regs.map(r => [r, pose(v, regN[r * 3], regN[r * 3 + 1], regN[r * 3 + 2])])), rest = [];
    for (const t of L) { let r = reg[t];
      if (r < 0) { let bd = -2; for (const c of regs) { const d = fn[t * 3] * regN[c * 3] + fn[t * 3 + 1] * regN[c * 3 + 1] + fn[t * 3 + 2] * regN[c * 3 + 2]; if (d > bd && (d >= cosF || (d >= cosS && fa[t] <= 0.1 * regA[c]))) { bd = d; r = c; } } }
      if (r < 0) rest.push(t); else lie(t, v, ids.get(r)); }
    if (rest.length) { let ar = 0, gr = regs[0]; for (const t of rest) ar += fa[t]; for (const c of regs) if (regA[c] > regA[gr]) gr = c;
      if (ar <= (opt.eclat ?? 0) * total / nT) { // option --eclat (0 = coupée, essai à 0,15 sans effet visible le 23.12.2026) : un éclat plus petit que cette part de l'aire moyenne d'un triangle se fond dans la zone plane la plus proche de son orientation
        for (const t of rest) { let bd = -2, r = regs[0]; for (const c of regs) { const d = fn[t * 3] * regN[c * 3] + fn[t * 3 + 1] * regN[c * 3 + 1] + fn[t * 3 + 2] * regN[c * 3 + 2]; if (d > bd) { bd = d; r = c; } } lie(t, v, ids.get(r)); } nEclat++; rest.length = 0; } }
    if (rest.length) { let nx = 0, ny = 0, nz = 0; for (const t of rest) { nx += fn[t * 3] * fa[t]; ny += fn[t * 3 + 1] * fa[t]; nz += fn[t * 3 + 2] * fa[t]; } let l = Math.hypot(nx, ny, nz); if (!(l > 0)) { nx = fn[rest[0] * 3]; ny = fn[rest[0] * 3 + 1]; nz = fn[rest[0] * 3 + 2]; l = 1; }
      const id = pose(v, nx / l, ny / l, nz / l); for (const t of rest) lie(t, v, id); } }
  console.error(JSON.stringify({ zones: regA.map((A, r) => [+(100 * A / total).toFixed(1), +(ring[r] / A).toFixed(2), hors.has(r) ? 0 : 1]), faces_plates: regN.length / 3 - hors.size, lisses_par_anneau: nAnneau, lisses_par_voisine: hors.size - nAnneau, eclats_fondus: nEclat, part_aire: +(aire / total).toFixed(3), sommets: [unique, oP.length / 3] }));
  simp = oI; fP = new Float32Array(oP); fN = new Float32Array(oN); unique = oP.length / 3;
}
// --- 4. recentrage : milieu en x et z, base à y = 0 ---
let mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9]; for (let i = 0; i < unique; i++) for (let k = 0; k < 3; k++) { mn[k] = Math.min(mn[k], fP[i * 3 + k]); mx[k] = Math.max(mx[k], fP[i * 3 + k]); }
const cx = (mn[0] + mx[0]) / 2, cz = (mn[2] + mx[2]) / 2; if (!geo) for (let i = 0; i < unique; i++) { fP[i * 3] -= cx; fP[i * 3 + 1] -= mn[1]; fP[i * 3 + 2] -= cz; }

// --- 5. document de sortie ---
const d2 = new Document(); const buf = d2.createBuffer();
const prim = d2.createPrimitive()
  .setIndices(d2.createAccessor().setType('SCALAR').setArray(unique > 65535 ? new Uint32Array(simp) : new Uint16Array(simp)).setBuffer(buf))
  .setAttribute('POSITION', d2.createAccessor().setType('VEC3').setArray(fP).setBuffer(buf))
  .setAttribute('NORMAL', d2.createAccessor().setType('VEC3').setArray(fN).setBuffer(buf));
const mat = d2.createMaterial(vc ? 'peinture' : (matName || 'matiere')).setRoughnessFactor(0.8).setMetallicFactor(0);
if (vc && !geo) prim.setAttribute('COLOR_0', d2.createAccessor().setType('VEC3').setArray(fC).setBuffer(buf));
else if (!geo) { prim.setAttribute('TEXCOORD_0', d2.createAccessor().setType('VEC2').setArray(fU).setBuffer(buf));
  if (srcTex) { const webp = String(opt.fmt) === 'webp'; const im = sharp(srcTex.raw).resize(opt.tex, opt.tex, { fit: 'fill' }).removeAlpha(); const bin = webp ? await im.webp({ quality: opt.q, effort: 6, smartSubsample: true }).toBuffer() : await im.jpeg({ quality: opt.q, mozjpeg: true }).toBuffer(); if (webp) d2.createExtension(EXTTextureWebP).setRequired(true); /* même format que les modèles déjà dans le jeu (EXT_texture_webp) */
    mat.setBaseColorTexture(d2.createTexture('couleur').setImage(new Uint8Array(bin)).setMimeType(webp ? 'image/webp' : 'image/jpeg')); } }
prim.setMaterial(mat);
d2.createScene('scene').addChild(d2.createNode('modele').setMesh(d2.createMesh('modele').addPrimitive(prim)));
if (geo) await d2.transform(prune()); else await d2.transform(prune(), quantize({ quantizePosition: 14, quantizeNormal: 8, quantizeTexcoord: 12, quantizeColor: opt.cbits }), meshopt({ encoder: MeshoptEncoder, level: 'high' }));
const io2 = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const glb = await io2.writeBinary(d2); fs.writeFileSync(out, glb);
console.log(JSON.stringify({ entree: inp.split('/').pop(), triangles_brut: Math.round(srcTris), sommets_brut: nV, sommets_soudes: nV2, primitives: stats.prims, matieres: stats.mats.size, texture: anyTex, mode: opt.mode, triangles: simp.length / 3, sommets: unique, erreur: +errOut.toFixed(4), taille: [+(mx[0] - mn[0]).toFixed(3), +(mx[1] - mn[1]).toFixed(3), +(mx[2] - mn[2]).toFixed(3)], octets: glb.byteLength }));
