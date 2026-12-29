#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Arbres et végétation qu'on ne voit pas (retour de Thomas, 27.12 à 17h53 : « trouver ce qui fait chauffer pour rien, surtout ce qu'on ne voit pas à l'écran »).
Mesuré : en ville, 48 arbres proches en version légère (434 000 triangles sur 3 millions) dessinés même derrière la caméra. Végétation de la campagne : 152 000 triangles envoyés pour 18 000 utiles en ville, 1,75 million pour 1,06 en forêt.
1. Arbres proches, copie par copie : versions légères (flamboyants, palmiers royaux, cocotiers) et vrais arbres des forêts entrent dans le tri par le champ qui existait déjà pour les plus proches, et une copie entièrement cachée par un immeuble n'est plus dessinée.
2. Ce tri n'était appelé que sans le halo : il ne servait jamais sur ordinateur, ni au téléphone au réglage haut. Il l'est toujours.
3. Végétation des régions : les cellules de 420 m sont recopiées dans un seul dessin par espèce, avec seulement les copies dans le champ (marge large) et à portée. Les autres étaient réduites à zéro par la carte graphique après tout le calcul.
Même image, aucune distance changée. Témoin : ?series=0
Usage : python3 tools/patch_v310_325_series.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const SERC = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

# 1. arbres proches : inscrits au tri par copie (marge du vent : 12 % de la hauteur du modèle)
rep("function ciReg(im, fixed, zh) {", "function ciReg(im, fixed, zh, mg) {")
rep("gc: g.boundingSphere.center.clone(), gr: g.boundingSphere.radius }; ciSnap(im);", "gc: g.boundingSphere.center.clone(), gr: g.boundingSphere.radius + (mg || 0), arb: null }; if (mg !== undefined) { if (!g.boundingBox) g.computeBoundingBox(); const b = g.boundingBox; im.__ci.arb = [(b.min.x + b.max.x) / 2, (b.min.y + b.max.y) / 2, (b.min.z + b.max.z) / 2, (b.max.x - b.min.x) / 2 + mg, (b.max.y - b.min.y) / 2 + mg, (b.max.z - b.min.z) / 2 + mg]; } ciSnap(im);")
rep("  try { [VEG.flam.near, VEG.royal.near].forEach(im => ciReg(im, false)); } catch (e) {} try { ciReg(PALMX.near, false); } catch (e) {}\n",
    "  if (SERC.on) { try { for (const V of [VEG.flam, VEG.royal, PALMX]) { ciReg(V.near, false, 0, 0.12); ciReg(V.mid, false, 1, 0.12); } for (const k in TREEHI.meshes) ciReg(TREEHI.meshes[k], false, 1, 0.12); } catch (e) {} }\n"
    "  else { try { [VEG.flam.near, VEG.royal.near].forEach(im => ciReg(im, false)); } catch (e) {} try { ciReg(PALMX.near, false); } catch (e) {} }\n")
rep("Object.values(TREEHI.meshes).forEach(im => im.count = 0);", "Object.values(TREEHI.meshes).forEach(im => { im.count = 0; im.instanceMatrix.needsUpdate = true; });")
# copie cachée par un immeuble : mêmes gardes que les pièces, sur la boîte de la copie
rep("  OCC.n = n; if (window.__occChk) window.__occChk(hid, Q, W, H);", r"""  /* V310.325 · arbres proches, copie par copie */ if (SERC.on) { const mv = LOTB.mv, rc = OCC.rc, zlim = near * 1.05 + 0.06; for (let q = 0; q < 3; q++) { const w = q * 4; mv[w] = vi[q]; mv[w + 1] = vi[4 + q]; mv[w + 2] = vi[8 + q]; mv[w + 3] = vi[12 + q]; } let ca = 0;
    for (const im of CULLI.L) { const C = im.__ci, b = C.arb, m = im.material; if (!b || C.full || !im.count || !im.visible || !(im.layers.mask & 1) || im.castShadow || m.depthTest !== true || m.depthFunc !== LE || m.polygonOffset === true) continue; const IM = im.instanceMatrix, A = IM.array, N = im.count; let k = 0;
      for (let i = 0; i < N; i++) { const o = i * 16, x = A[o] * b[0] + A[o + 4] * b[1] + A[o + 8] * b[2] + A[o + 12], y = A[o + 1] * b[0] + A[o + 5] * b[1] + A[o + 9] * b[2] + A[o + 13], z = A[o + 2] * b[0] + A[o + 6] * b[1] + A[o + 10] * b[2] + A[o + 14], hx = Math.abs(A[o]) * b[3] + Math.abs(A[o + 4]) * b[4] + Math.abs(A[o + 8]) * b[5] + 0.05, hy = Math.abs(A[o + 1]) * b[3] + Math.abs(A[o + 5]) * b[4] + Math.abs(A[o + 9]) * b[5] + 0.05, hz = Math.abs(A[o + 2]) * b[3] + Math.abs(A[o + 6]) * b[4] + Math.abs(A[o + 10]) * b[5] + 0.05; let vis = true;
        if (occRect(mv, x - hx, y - hy, z - hz, x + hx, y + hy, z + hz, P0, P5, zlim)) { const ua = (rc[0] - P8 + 1) * hW - px, ub = (rc[1] - P8 + 1) * hW + px, va = (rc[2] - P9 + 1) * hH - py, vb = (rc[3] - P9 + 1) * hH + py, qo = 1.00001 / rc[4] + dq;
          if (ub >= 0 && ua < W && vb >= 0 && va < H) { const i0 = ua > 0 ? Math.floor(ua) : 0, i1 = ub < W ? Math.floor(ub) : W - 1, j0 = va > 0 ? Math.floor(va) : 0, j1 = vb < H ? Math.floor(vb) : H - 1; vis = false; for (let j = j0; j <= j1 && !vis; j++) { const lo = j === j0, hi = j === j1; for (let ii = i0, c = j * W + i0; ii <= i1; ii++, c++) { if (Q[c] > qo) continue; if (lo && QL[c] > qo && VL[c] <= va) continue; if (hi && QH[c] > qo && VH[c] >= vb) continue; vis = true; break; } } } }
        if (!vis) { ca++; continue; } if (k !== i) A.copyWithin(k * 16, o, o + 16); k++; }
      if (k !== N) { im.count = k; IM.needsUpdate = true; C.ver = IM.version; } } SERC.ca = ca; }
  OCC.n = n; if (window.__occChk) window.__occChk(hid, Q, W, H);""")

# 2. végétation des régions : un dessin par espèce, seulement les copies utiles
rep("window.__CULLI = () => CULLI;", r"""window.__CULLI = () => CULLI;
/* V310.325 · VÉGÉTATION UTILE : les copies hors du champ ou hors de portée étaient envoyées puis réduites à zéro par la carte graphique · ici, juste avant l'image, chaque espèce est recopiée dans un seul dessin avec ses copies utiles · refait quand la vue a tourné ou avancé (marge large : rien n'entre dans l'image avant d'être là) ou dès qu'une cellule change · les cellules d'origine restent intactes, seulement non dessinées · ?series=0 */
const SERC = { on: !/[?&]series=0\b/.test(location.search), P: new Map(), up: new Set(), F: new THREE.Frustum(), M: new THREE.Matrix4(), N: new Float64Array(16), nid: 1, n: 0, ca: 0, np: 0, act: false };
function serRend() { if (!SERC.act) return; SERC.act = false; for (const p of SERC.P.values()) if (p.im) p.im.visible = false; for (const c of RGN.cells) if (c.vu) c.im.visible = true; }
function serPool(c) { const im = c.im, k = im.geometry.uuid + im.material.uuid + (im.receiveShadow ? 1 : 0); let p = SERC.P.get(k); if (!p) { p = { g: im.geometry, m: im.material, rs: im.receiveShadow, im: null, cap: 0, x: 0, y: 0, z: 0, N: new Float64Array(16), R: 0, gen: 0, sale: true, vus: 0 }; SERC.P.set(k, p); } if (c.sp && c.sp !== p) c.sp.sale = true; c.sp = p; c.sg = im.geometry; c.sm = im.material; p.sale = true; return p; }
function serSnap(c) { const im = c.im, A = im.instanceMatrix.array, n = im.count, g = im.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); const b = g.boundingSphere, S = c.sd && c.sd.length === n * 4 ? c.sd : (c.sd = new Float32Array(n * 4)), l = b.center;
  for (let i = 0; i < n; i++) { const o = i * 16, a = A[o] * A[o] + A[o + 1] * A[o + 1] + A[o + 2] * A[o + 2], d = A[o + 4] * A[o + 4] + A[o + 5] * A[o + 5] + A[o + 6] * A[o + 6], e = A[o + 8] * A[o + 8] + A[o + 9] * A[o + 9] + A[o + 10] * A[o + 10], r = Math.sqrt(Math.max(a, d, e)); S[i * 4] = A[o + 12]; S[i * 4 + 1] = A[o + 13]; S[i * 4 + 2] = A[o + 14]; S[i * 4 + 3] = r > 1e-6 ? r * (b.radius + Math.sqrt(l.x * l.x + l.y * l.y + l.z * l.z)) + 1 : -1; }
  c.sdv = im.instanceMatrix.version; c.sdg = g; }
function serMesh(p, cap) { const o = p.im, im = new THREE.InstancedMesh(p.g, p.m, cap); im.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(cap * 3), 3); im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); im.instanceColor.setUsage(THREE.DynamicDrawUsage); if (o) { im.instanceMatrix.array.set(o.instanceMatrix.array); im.instanceColor.array.set(o.instanceColor.array); scene.remove(o); o.dispose(); }
  im.frustumCulled = false; im.matrixAutoUpdate = false; im.receiveShadow = p.rs; im.userData.dyn = 1; im.userData.keepDraw = 1; im.userData.noSolid = 1; im.name = "vegetation"; im.count = 0; scene.add(im); p.im = im; p.cap = cap; return im; }
function serFait(p, cp, N, R) { p.x = cp.x; p.y = cp.y; p.z = cp.z; p.N.set(N); p.R = R; p.sale = false; p.gen = SERC.nid++; const far2 = R > 1e8 ? 1e30 : (R + 24) * (R + 24); let im = p.im || serMesh(p, 512), A = im.instanceMatrix.array, K = im.instanceColor.array, n = 0;
  for (const c of RGN.cells) { if (!c.vu || c.sp !== p) continue; const o = c.im, S = o.instanceMatrix.array, J = o.instanceColor ? o.instanceColor.array : null; if (c.sdv !== o.instanceMatrix.version || c.sdg !== o.geometry || c.sd.length !== o.count * 4) serSnap(c); c.sgen = p.gen; c.sv = o.instanceMatrix.version; c.sk = J ? o.instanceColor.version : 0; const D = c.sd;
    for (let i = 0, j = 0, l = o.count; i < l; i++, j += 4) { const r = D[j + 3]; if (r < 0) continue; const x = D[j], y = D[j + 1], z = D[j + 2], dx = x - cp.x, dy = y - cp.y, dz = z - cp.z, h = dx * dx + dz * dz; if (h > far2) continue; const g = -(r + 15 + 0.2 * Math.sqrt(h + dy * dy));
      if (N[0] * x + N[1] * y + N[2] * z + N[3] < g || N[4] * x + N[5] * y + N[6] * z + N[7] < g || N[8] * x + N[9] * y + N[10] * z + N[11] < g || N[12] * x + N[13] * y + N[14] * z + N[15] < g) continue;
      if (n === p.cap) { im = serMesh(p, p.cap * 2); A = im.instanceMatrix.array; K = im.instanceColor.array; } for (let q = 0, a = n * 16, b = i * 16; q < 16; q++) A[a + q] = S[b + q]; if (J) { K[n * 3] = J[i * 3]; K[n * 3 + 1] = J[i * 3 + 1]; K[n * 3 + 2] = J[i * 3 + 2]; } else K[n * 3] = K[n * 3 + 1] = K[n * 3 + 2] = 1; n++; } }
  im.count = n; p.n = n; if (n) { im.instanceMatrix.updateRange.count = n * 16; im.instanceColor.updateRange.count = n * 3; im.instanceMatrix.needsUpdate = im.instanceColor.needsUpdate = true; } SERC.np++; }
function serPack(cam) { if (!SERC.on || typeof RGN === "undefined" || !RGN.cells.length) return; const U = popU(); if (!cam || cam !== camera || !cam.isPerspectiveCamera || window.__noOpt || (typeof MIR !== "undefined" && (MIR.on || (MIR.g && MIR.g.visible && Math.hypot(cam.position.x - MIR.g.position.x, cam.position.z - MIR.g.position.z) < 30)))) { serRend(); return; }
  cam.updateMatrixWorld(); SERC.M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); SERC.F.setFromProjectionMatrix(SERC.M); const N = SERC.N, cp = cam.position; for (let q = 0; q < 4; q++) { const P = SERC.F.planes[q]; N[q * 4] = P.normal.x; N[q * 4 + 1] = P.normal.y; N[q * 4 + 2] = P.normal.z; N[q * 4 + 3] = P.constant; }
  SERC.act = true; for (const p of SERC.P.values()) p.vus = 0;
  for (const c of RGN.cells) { const im = c.im; if (im.visible) { im.visible = false; c.vu = 1; } if (!c.vu) continue; if (im.parent !== scene) { c.vu = 0; continue; } const p = c.sp && c.sg === im.geometry && c.sm === im.material ? c.sp : serPool(c); p.vus++; if (c.sgen !== p.gen || c.sv !== im.instanceMatrix.version || (im.instanceColor && c.sk !== im.instanceColor.version)) p.sale = true; }
  const tel = loinTouch() && LOIN.w; let doux = null, pire = 0, tot = 0;
  for (const p of SERC.P.values()) { if (!p.vus) { if (p.im) p.im.visible = false; p.sale = true; continue; } let R = 1e9; if (U.on) { if (p.m === U.ms) R = U.vs.value.x; else if (p.m === RGN.mat || p.m === RGN.matD) R = U.vt.value.x; } if (tel && (p.m === RGN.mat || p.m === RGN.matD) && LOIN.uR.value < R) R = LOIN.uR.value;
    const dep = Math.hypot(cp.x - p.x, cp.y - p.y, cp.z - p.z); let t = 0; for (let q = 0; q < 16; q += 4) { const a = N[q] - p.N[q], b = N[q + 1] - p.N[q + 1], d = N[q + 2] - p.N[q + 2], v = a * a + b * b + d * d; if (v > t) t = v; } t = Math.sqrt(t);
    if (p.sale || dep > 14 || t > 0.2 || R > p.R + 10) serFait(p, cp, N, R); else { const u = Math.max(dep / 7, t / 0.09, (R - p.R) / 5, R < 1e8 ? (p.R - R) / 60 : 0); if (u > 1 && u > pire) { pire = u; doux = p; doux.vR = R; } } }
  if (doux) serFait(doux, cp, N, doux.vR); for (const p of SERC.P.values()) if (p.im && p.vus) { p.im.visible = p.n > 0; tot += p.n; } SERC.n = tot; }""")
rep("function cullInst(cam) { if (!CULLI.on) cam = null; try { ciScan(); } catch (e) {}", "function cullInst(cam) { if (!CULLI.on) cam = null; try { serPack(cam); } catch (e) { SERC.act = true; try { serRend(); } catch (e2) {} SERC.on = false; console.warn(\"series\", e); } try { ciScan(); } catch (e) {}")
# 3. le tri par le champ (V310.273) n'était pas appelé quand le halo est allumé, donc jamais sur un ordinateur : arbres proches et parc dessinés aussi derrière la caméra
rep("try { grSet(gu ? (FXR.rb && FXR.rb.enabled ? 2 : 1) : 0); FXR.comp.render(); mmglDraw(); noirTest(); return; }", "try { if (SERC.on) try { cullInst(camera); } catch (e) {} grSet(gu ? (FXR.rb && FXR.rb.enabled ? 2 : 1) : 0); FXR.comp.render(); mmglDraw(); noirTest(); return; }")
rep("for (const c of RGN.cells) { if (!c.on) { if (c.im.visible) c.im.visible = false; continue; } S.center.set", "for (const c of RGN.cells) { c.vu = 0; if (!c.on) { if (c.im.visible) c.im.visible = false; continue; } S.center.set")
# préparation au chargement : une seule cellule par modèle, les autres ne sont plus envoyées à la carte graphique (mémoire)
rep("for (const c of RGN.cells) { if (c.__up || n >= 3) continue; c.__up = 1; n++;", "for (const c of RGN.cells) { if (c.__up || n >= 3) continue; c.__up = 1; if (SERC.on) { const q = c.im.geometry.uuid + c.im.material.uuid; if (SERC.up.has(q)) continue; SERC.up.add(q); } n++;")
open(f, "w", encoding="utf-8").write(s); print("posé")
