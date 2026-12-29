#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Ce qu'un immeuble cache en entier n'est plus envoyé à la carte graphique (suite de la passe V310.319).
Mesuré au cloud, téléphone couché, réglage haut : 430 à 460 dessins sur 750 et 60 à 70 % des triangles ne donnent aucun point à l'écran.
  1. Morceaux de ville (?lots=0) : Un morceau de 300 m n'était caché que si sa boîte entière l'était. Il est maintenant découpé en boîtes de 24 m et plus, et retiré quand toutes celles du champ sont derrière un immeuble.
  2. Matières retouchées qui ne déplacent aucun sommet (?mret=0) : Acceptées par ce tri, comme les autres.
Mêmes gardes que la passe d'origine : Rien n'est retiré qui aurait donné un point.
Usage : python3 tools/patch_v310_325_caches.py index.html (après patch_v310_325_calcul.py) · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const LOTB" in s:
    print("déjà posé"); sys.exit(0)
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
r("function occMat1(o, m, it) {", r'''/* V310.325 (Thomas, 26.12.2026 22h57 : fluidité et chauffe au téléphone) · BOÎTES FINES DES MORCEAUX DE VILLE : un morceau réunit des façades sur 100 à 500 m, sa boîte entière dépasse toujours d'un immeuble · ses triangles sont rangés une fois, juste avant que sa copie soit libérée, dans des cases de 24 m et plus (48 au plus), chacune avec sa boîte exacte · ?lots=0 */
const LOTB = { on: !/[?&]lots=0(&|$)/.test(location.search), mr: !/[?&]mret=0(&|$)/.test(location.search), n: 0, t: 0, L: [], pl: new Float64Array(20), mv: new Float64Array(12) };
function lotBoxes(g) { if (!LOTB.on || g.__cb !== undefined) return; g.__cb = null; const P = g.attributes.position; if (!P || P.isInterleavedBufferAttribute || P.isInstancedBufferAttribute || P.itemSize !== 3 || !P.array || P.count < 200 || !g.boundingBox) return; const b = g.boundingBox, k = occDen(P), ex = (b.max.x - b.min.x), ez = (b.max.z - b.min.z); if (!(ex + ez > 60) || !isFinite(ex + ez)) return;
  const t0 = performance.now(), c = Math.max(24, Math.sqrt(ex * ez / 48), Math.max(ex, ez) / 48), nx = Math.max(1, Math.ceil(ex / c)), nz = Math.max(1, Math.ceil(ez / c)), A = P.array, I = g.index ? g.index.array : null, n = I ? I.length : P.count, x0 = b.min.x, z0 = b.min.z, B = new Float32Array(nx * nz * 6); if (nx * nz > 160) return; for (let i = 0; i < B.length; i += 6) { B[i] = B[i + 1] = B[i + 2] = Infinity; B[i + 3] = B[i + 4] = B[i + 5] = -Infinity; }
  for (let i = 0; i + 2 < n; i += 3) { const p = (I ? I[i] : i) * 3, q = (I ? I[i + 1] : i + 1) * 3, w = (I ? I[i + 2] : i + 2) * 3, ax = A[p] * k, bx = A[q] * k, cx = A[w] * k, az = A[p + 2] * k, bz = A[q + 2] * k, cz = A[w + 2] * k, ay = A[p + 1] * k, by = A[q + 1] * k, cy = A[w + 1] * k; let ix = ((ax + bx + cx) / 3 - x0) / c | 0, iz = ((az + bz + cz) / 3 - z0) / c | 0; if (!(ix >= 0)) ix = 0; else if (ix >= nx) ix = nx - 1; if (!(iz >= 0)) iz = 0; else if (iz >= nz) iz = nz - 1; const o = (iz * nx + ix) * 6;
    const lx = ax < bx ? (ax < cx ? ax : cx) : (bx < cx ? bx : cx), hx = ax > bx ? (ax > cx ? ax : cx) : (bx > cx ? bx : cx), ly = ay < by ? (ay < cy ? ay : cy) : (by < cy ? by : cy), hy = ay > by ? (ay > cy ? ay : cy) : (by > cy ? by : cy), lz = az < bz ? (az < cz ? az : cz) : (bz < cz ? bz : cz), hz = az > bz ? (az > cz ? az : cz) : (bz > cz ? bz : cz);
    if (lx < B[o]) B[o] = lx; if (ly < B[o + 1]) B[o + 1] = ly; if (lz < B[o + 2]) B[o + 2] = lz; if (hx > B[o + 3]) B[o + 3] = hx; if (hy > B[o + 4]) B[o + 4] = hy; if (hz > B[o + 5]) B[o + 5] = hz; }
  let m = 0; for (let i = 0; i < B.length; i += 6) if (B[i] <= B[i + 3]) { for (let q = 0; q < 6; q++) B[m + q] = B[i + q]; m += 6; } if (m > 0) g.__cb = B.slice(0, m); LOTB.n++; LOTB.t += performance.now() - t0; }
function occMat1(o, m, it) {''')
r("if (h !== OBC0 && h !== farFogShader) return false;\n  if (o.isSprite) {", "if (h !== OBC0 && h !== farFogShader && !(LOTB.mr && m.__vs === 0)) return false;\n  if (o.isSprite) {")
r("function vuqSh(m, v) { if (m) try { ", r"function vuqSh(m, v) { if (m) try { m.__vs = /\btransformed(\.\w+)?\s*[-+*\/]?=(?!=)|mvPosition(\.\w+)?\s*[-+*\/]?=(?!=)|gl_Position|\bposition\s*[-+*\/]=|worldPosition(\.\w+)?\s*[-+*\/]?=(?!=)/.test(v) ? 1 : 0; ")
r("if (!g.boundingBox) g.computeBoundingBox();\n  const fr = FREE_E.fr;", "if (!g.boundingBox) g.computeBoundingBox(); try { lotBoxes(g); } catch (e) {}\n  const fr = FREE_E.fr;")
r("else it.h = 0; } hot.length = w; ", "else it.h = 0; } hot.length = w; LOTB.L = LOTB.on ? L.filter(it => it.t === 0 && !it.ln && it.g.__cb && it.g.__cb.length > 6) : []; ")
r("  hot.length = nw;\n  OCC.n = n;", r'''  hot.length = nw;
  /* morceaux de ville : chaque boîte fine est hors du champ, ou derrière un pavé (mêmes gardes que les pièces) · la boîte qui se voyait à l'image d'avant est essayée en premier : un morceau visible coûte un seul essai */
  { const T = LOTB.L, pl = LOTB.pl, mv = LOTB.mv, rc = OCC.rc, zlim = near * 1.05 + 0.06; let k2 = 0;
    for (let i = 0; i < T.length; i++) { const it = T[i], o = it.o; if (it.ly.mask !== 1 || o.visible !== true) continue; const g = o.geometry, e = it.e, C = g.__cb; if (g !== it.g || !C || o.matrixWorld.elements !== e || o.layers !== it.ly || !g.attributes.position || g.attributes.position !== it.pa || it.pa.version !== it.pv) continue;
      for (let q = 0; q < 3; q++) { const a = vi[q], b2 = vi[4 + q], c = vi[8 + q], w = q * 4; mv[w] = a * e[0] + b2 * e[1] + c * e[2]; mv[w + 1] = a * e[4] + b2 * e[5] + c * e[6]; mv[w + 2] = a * e[8] + b2 * e[9] + c * e[10]; mv[w + 3] = a * e[12] + b2 * e[13] + c * e[14] + vi[12 + q]; }
      for (let q = 0; q < 4; q++) { const D = -mv[8 + q]; pl[q] = D * (1 + P8) + P0 * mv[q]; pl[4 + q] = D * (1 - P8) - P0 * mv[q]; pl[8 + q] = D * (1 + P9) + P5 * mv[4 + q]; pl[12 + q] = D * (1 - P9) - P5 * mv[4 + q]; pl[16 + q] = D; } pl[19] -= near;
      const N = C.length; let s0 = it.vu | 0; if (s0 >= N) s0 = 0; let vis = false, inn = false;
      for (let j0 = -6; j0 < N && !vis; j0 += 6) { const j = j0 < 0 ? s0 : j0; if (j0 === s0) continue; const hx = (C[j + 3] - C[j]) / 2 + 0.05, hy = (C[j + 4] - C[j + 1]) / 2 + 0.05, hz = (C[j + 5] - C[j + 2]) / 2 + 0.05, x = (C[j] + C[j + 3]) / 2, y = (C[j + 1] + C[j + 4]) / 2, z = (C[j + 2] + C[j + 5]) / 2; let out = false;
        for (let q = 0; q < 20; q += 4) { const a = pl[q], b2 = pl[q + 1], c = pl[q + 2]; if (a * x + b2 * y + c * z + pl[q + 3] + (a < 0 ? -a : a) * hx + (b2 < 0 ? -b2 : b2) * hy + (c < 0 ? -c : c) * hz < 0) { out = true; break; } } if (out) continue; inn = true;
        if (!occRect(mv, x - hx, y - hy, z - hz, x + hx, y + hy, z + hz, P0, P5, zlim)) { vis = true; it.vu = j; break; }
        const ua = (rc[0] - P8 + 1) * hW - px, ub = (rc[1] - P8 + 1) * hW + px, va = (rc[2] - P9 + 1) * hH - py, vb = (rc[3] - P9 + 1) * hH + py, qo = 1.00001 / rc[4] + dq; if (!(ub >= 0) || !(ua < W) || !(vb >= 0) || !(va < H)) continue; if (!(ub >= ua) || !(vb >= va)) { vis = true; break; }
        const i0 = ua > 0 ? Math.floor(ua) : 0, i1 = ub < W ? Math.floor(ub) : W - 1, j0b = va > 0 ? Math.floor(va) : 0, j1 = vb < H ? Math.floor(vb) : H - 1;
        for (let jj = j1; jj >= j0b && !vis; jj--) { const lo = jj === j0b, hi = jj === j1; for (let ii = i0, k = jj * W + i0; ii <= i1; ii++, k++) { if (Q[k] > qo) continue; if (lo && QL[k] > qo && VL[k] <= va) continue; if (hi && QH[k] > qo && VH[k] >= vb) continue; vis = true; break; } } if (vis) it.vu = j; }
      if (vis || !inn) continue; const m = o.material; if (m !== it.m) { it.m = m; it.mok = occMatOk(o, m, it); } if (!it.mok || it.pad || (it.one && (m.depthTest !== true || m.depthFunc !== LE || m.polygonOffset === true))) { it.vu = 0; continue; }
      if (shOn && o.castShadow) { if (!shF) { sun.shadow.updateMatrices(sun); shF = sun.shadow.getFrustum(); } if (shF.intersectsObject(o)) continue; } o.layers.mask = 0; it.qo = VUQ.fr; hid.push(o); n++; k2++; } LOTB.h = k2; }
  OCC.n = n;''')
# 3 · morceaux dessinés par tranches (lotPose) : leur geste ne fait que choisir la tranche, ils passent aussi par ce tri
r("g.setDrawRange(0, 0); else g.setDrawRange(C[i], C[j + 1] - C[i]); }; }", "g.setDrawRange(0, 0); else g.setDrawRange(C[i], C[j + 1] - C[i]); }; me.onBeforeRender.__tr = 1; }")
r("|| (o.frustumCulled === false && !o.isInstancedMesh) || o.onBeforeRender !== OP.onBeforeRender ||", "|| (o.frustumCulled === false && !o.isInstancedMesh) || (o.onBeforeRender !== OP.onBeforeRender && !(LOTB.on && o.onBeforeRender.__tr)) ||")
# 4 · séries que three.js trie déjà par leur sphère : suivies aussi, pour être cachées derrière un immeuble
r("if (!o.isInstancedMesh || o.frustumCulled !== false || !o.geometry", "if (!o.isInstancedMesh || (o.frustumCulled !== false && !LOTB.on) || !o.geometry")
n = s.count("me.onBeforeRender = (r, sc, cam) => { if (!TRC.on) { g.setDrawRange(0, M); return; }"); assert n == 1
i = s.index("me.onBeforeRender = (r, sc, cam) => { if (!TRC.on) { g.setDrawRange(0, M); return; }"); s = s[:i] + "me.onBeforeRender = trcGeste(" + s[i + len("me.onBeforeRender = "):]
# fin de ce geste : l'accolade fermante de la fonction
j = i + len("me.onBeforeRender = trcGeste("); d = 0; k = s.index("=> {", j) + 3
while True:
    c = s[k]
    if c == "{": d += 1
    elif c == "}":
        d -= 1
        if d == 0: break
    k += 1
s = s[:k + 1] + ")" + s[k + 1:]
r("function lotPose(me, Q) {", "function trcGeste(f) { f.__tr = 1; return f; }\nfunction lotPose(me, Q) {")
r("function loinPre(rd, sc, cam) {", "loinPre.__tr = 1; /* version lointaine d'une pièce : sans dessin, rien à échanger */\nfunction loinPre(rd, sc, cam) {")
# arbres et plantes qui bougent au vent (0,2 m au plus) : boîte élargie de 0,7 m
r("m && !m.isShaderMaterial && !m.isRawShaderMaterial && (obcOwn(m) === OBC0 || obcOwn(m) === farFogShader));", "m && !m.isShaderMaterial && !m.isRawShaderMaterial && (obcOwn(m) === OBC0 || obcOwn(m) === farFogShader || (LOTB.mr && (m.__vs === 0 || m.__vd === 0))));")
r("const bs = g.boundingSphere; e.s = null; if (!bs || !isFinite(bs.radius) || !o.count) return;", "const bs = g.boundingSphere; e.s = null; if (!bs || !isFinite(bs.radius) || !o.count) return; const vent = [].concat(o.material).some(m => m && m.__vs === 1) ? 0.7 : 0;")
r("const r = bs.radius * sc; v.copy(bs.center).applyMatrix4(m4); if (!isFinite(v.x + v.y + v.z)) { e.dyn", "const r = bs.radius * sc + vent; v.copy(bs.center).applyMatrix4(m4); if (!isFinite(v.x + v.y + v.z)) { e.dyn")
r("&& h !== farFogShader && !(LOTB.mr && m.__vs === 0)) return false;", "&& h !== farFogShader && !(LOTB.mr && (m.__vs === 0 || (it.t === 3 && m.__vd === 0)))) return false;")
open(f, "w", encoding="utf-8").write(s); print("posé")
