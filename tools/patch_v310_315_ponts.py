#!/usr/bin/env python3
# V310.315 · lot « Ponts » : moins de dessins par image, image identique · base main-315 (4668ddc)
#   1. Parking 3D : une série de pièces de voiture sans aucune copie à dessiner n'entre plus dans la liste de rendu
#      (calque 7, comme cullSmall et ICUL · son « visible » reste à parkGrpUpdate). Mesuré au départ : 138 entrées vides par image.
#   2. Ponts : les rubans (dessus, flancs, glissières, filets néon : 138 objets) sont soudés par matériau pour toute la carte : 9 objets (7 sans ombres).
#      Même géométrie, mêmes matériaux, même ordre de création. Un ruban soudé est dessiné seulement si au moins un de ses rubans d'origine le serait
#      aujourd'hui (même test de champ par ruban d'origine). Les rubans d'origine que cullSmall retire (brouillard, taille à l'écran) sortent de la liste
#      des triangles du ruban soudé : jamais plus de dessins qu'avant, et aucun triangle dessiné qui ne l'était pas dans le champ.
#      Ombres : le choix « reçoit l'ombre » de sunShadowScan est repris ruban par ruban (un ruban soudé par choix).
#      Normales : chaque ruban garde la précision qu'il avait (compactée à 300 sommets et plus, exacte en dessous).
#   3. Grues : les croisillons et le mât d'une flèche (même parent, même matériau, jamais animés à part) ne font plus qu'un dessin, les 2 haubans aussi.
#   ?dkmerge=0 coupe 2 et 3 · ?dkab=1 (test) garde aussi les pièces d'origine, cachées : window.__dkAB(1) montre l'ancien, __dkAB(0) le nouveau.
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()
assert "p3Zero" not in s and "dkMerge" not in s, "déjà appliqué"


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, "%d au lieu de %d : %r" % (c, n, a[:90])
    s = s.replace(a, b)


# ---------- 1. Parking 3D : séries vides hors de la liste de rendu
rep("function parkSets(P3) {",
    "function p3Zero(im) { const m = im.layers.mask; if (!im.count) { if (m & 1) im.layers.mask = (m & ~1) | 128; } else if (m & 128) im.layers.mask = (m | 1) & ~128; } /* V310.315 : une série sans copie à dessiner passe sur le calque 7 (jamais dessiné), elle revient dès qu'elle a une copie · « visible » n'est pas touché */\n"
    "function parkSets(P3) {")
rep("q.parts.forEach(im => { im.count = cnt[k]; im.instanceMatrix.needsUpdate = true; })); }",
    "q.parts.forEach(im => { im.count = cnt[k]; im.instanceMatrix.needsUpdate = true; p3Zero(im); })); }")
rep("function ciReg(im, fixed) {", "function ciReg(im, fixed, zh) {")
rep("im.__ci = { fixed: !!fixed, src: null,", "im.__ci = { fixed: !!fixed, zh: zh ? 1 : 0, src: null,")
rep("ciReg(P3.box, true); (P3.sets || []).forEach(q => q.parts.forEach(im => ciReg(im, false)));",
    "ciReg(P3.box, true, 1); (P3.sets || []).forEach(q => q.parts.forEach(im => ciReg(im, false, 1)));")
rep("      im.count = k; C.full = 0; tn += n; tk += k; }\n    IM.needsUpdate = true;",
    "      im.count = k; C.full = 0; tn += n; tk += k; }\n    if (C.zh) p3Zero(im); /* V310.315 */\n    IM.needsUpdate = true;")

# ---------- 2. Ponts : rubans soudés
JS = r'''/* V310.315 · PONTS : moins de dessins, image identique. Les rubans des ponts (dessus, flancs, glissières, filets néon : 6 par pont, 138 en tout) sont soudés par matériau :
   9 objets pour toute la carte (7 sans ombres). Même géométrie, mêmes matériaux, même ordre.
   Un ruban soudé est dessiné seulement si au moins un de ses rubans d'origine le serait (champ de la caméra qui dessine) ; les rubans d'origine que cullSmall retire
   (brouillard, taille à l'écran) sortent de sa liste de triangles : jamais plus de dessins qu'avant, aucun triangle en plus dans le champ. Le choix « reçoit l'ombre » de sunShadowScan est repris ruban par ruban. ?dkmerge=0 pour couper · ?dkab=1 (test) garde aussi les rubans d'origine, cachés */
const DKM = { on: !/[?&]dkmerge=0/.test(location.search), ab: /[?&]dkab=1/.test(location.search), L: [], o: [], c: [], F: new THREE.Frustum(), M: new THREE.Matrix4(), s: new THREE.Sphere(), hook: false, st: null };
function dkMerge() { const A = DK.acc, G = new Map(), lit = m => /Lambert|Phong|Standard/.test(m.type), split = !(sun && !SUNSH.on), sz = new THREE.Vector3();
  for (let i = 0; i < A.length; i++) { const g = A[i][0], mat = A[i][1]; g.computeBoundingBox(); g.computeBoundingSphere(); g.boundingBox.getSize(sz); const li = lit(mat), rs = split && li && sz.y < 3 && sz.x * sz.z > 60 ? 1 : 0, k = mat.uuid + "|" + rs; let q = G.get(k); if (!q) G.set(k, q = { mat, rs, li, gs: [] }); q.gs.push(g); }
  const out = []; let tri = 0; G.forEach(q => { let nv = 0, ni = 0; q.gs.forEach(g => { nv += g.attributes.position.count; ni += g.index.count; }); tri += ni / 3;
    const P = new Float32Array(nv * 3), N = new Float32Array(nv * 3), U = new Float32Array(nv * 2), I = nv > 65535 ? new Uint32Array(ni) : new Uint16Array(ni), pk = [], sp = new Float32Array(q.gs.length * 4), rg = new Uint32Array(q.gs.length + 1); let v = 0, o = 0;
    q.gs.forEach((g, j) => { const n = g.attributes.position.count, ix = g.index.array, bs = g.boundingSphere; P.set(g.attributes.position.array, v * 3); N.set(g.attributes.normal.array, v * 3); U.set(g.attributes.uv.array, v * 2); for (let t = 0; t < ix.length; t++) I[o + t] = ix[t] + v;
      if (n >= 300) pk.push(v * 3, (v + n) * 3); sp[j * 4] = bs.center.x; sp[j * 4 + 1] = bs.center.y; sp[j * 4 + 2] = bs.center.z; sp[j * 4 + 3] = bs.radius; v += n; o += ix.length; rg[j + 1] = o; });
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(P, 3)); g.setAttribute("normal", new THREE.BufferAttribute(N, 3)); g.setAttribute("uv", new THREE.BufferAttribute(U, 2)); g.setIndex(new THREE.BufferAttribute(I, 1)); g.computeBoundingBox(); g.computeBoundingSphere(); g.userData.dkN = 1; g.userData.dkPk = pk;
    const m = new THREE.Mesh(g, q.mat), ms = q.mat; m.matrixAutoUpdate = false; m.updateMatrix(); m.userData.keepDraw = true; /* hors de cullSmall : le tri se fait ruban par ruban dans dkCsm et dkCull */ if (q.li) m.userData.dkR = q.rs;
    m.__dk = { sp, rg, full: I, w: null, hid: new Uint8Array(q.gs.length), fog: !(ms.fog === false || ms.transparent && ms.blending === THREE.AdditiveBlending), px: !(ms.isMeshBasicMaterial || ms.isShaderMaterial || ms.isPointsMaterial || ms.emissive && ms.emissive.getHex() !== 0 || ms.emissiveMap) }; out.push(m); });
  out.forEach(m => { scene.add(m); DKM.L.push(m); }); DKM.st = { rubans: A.length, soudes: out.length, tri };
  if (!DKM.hook) { DKM.hook = true; const prev = scene.onBeforeRender; scene.onBeforeRender = function (r, sc, cam) { try { dkCull(cam); } catch (e) { DKM.L.forEach(m => { m.layers.mask = (m.layers.mask | 1) & ~128; }); DKM.L = []; } return prev.apply(this, arguments); }; } }
function dkPack(g) { const R = g.userData.dkPk, N = g.attributes.normal; if (!R) return; g.userData.dkPk = null; const a = N.array; if (!a.length || !R.length) return; /* même arrondi que packNormals, seulement pour les rubans d'origine de 300 sommets et plus */
  for (let r = 0; r < R.length; r += 2) for (let i = R[r]; i < R[r + 1]; i++) { const v = a[i] * 127; a[i] = (v >= 127 ? 127 : v <= -127 ? -127 : (v + (v < 0 ? -0.5 : 0.5)) | 0) / 127; } N.needsUpdate = true; }
function dkCsm(cp, lim, kk) { for (const m of DKM.L) { const D = m.__dk, sp = D.sp, H = D.hid; if (!D.fog) continue; let ch = 0; /* même test que cullSmall, ruban d'origine par ruban d'origine */
    for (let j = 0, n = H.length; j < n; j++) { const r = sp[j * 4 + 3]; if (!(r <= 400)) continue; const dc = Math.hypot(sp[j * 4] - cp.x, sp[j * 4 + 1] - cp.y, sp[j * 4 + 2] - cp.z), h = dc - r > lim || (kk && D.px && dc > 1 && 2 * r / dc * kk < CSM.px) ? 1 : 0; if (h !== H[j]) { H[j] = h; ch = 1; } }
    if (ch) { const g = m.geometry, F = D.full, w = D.w || (D.w = new F.constructor(F.length)), rg = D.rg; let n = 0; for (let j = 0; j < H.length; j++) if (!H[j]) { w.set(F.subarray(rg[j], rg[j + 1]), n); n += rg[j + 1] - rg[j]; } g.index.array = w; g.index.needsUpdate = true; g.setDrawRange(0, n); } } } /* les rubans retirés par cullSmall sortent de la liste des triangles (rare : au passage de la limite du brouillard), les autres restent dans leur ordre de création */
function dkCull(cam) { if (!DKM.L.length || !cam || !cam.isCamera) return; const F = DKM.F, S = DKM.s; F.setFromProjectionMatrix(DKM.M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
  for (const m of DKM.L) { const D = m.__dk, sp = D.sp, H = D.hid; let v = 0; for (let j = 0, n = H.length; j < n; j++) { if (H[j]) continue; S.center.set(sp[j * 4], sp[j * 4 + 1], sp[j * 4 + 2]); S.radius = sp[j * 4 + 3]; if (F.intersectsSphere(S)) { v = 1; break; } }
    const k = m.layers.mask; if (!v) { if (k & 1) m.layers.mask = (k & ~1) | 128; } else if (k & 128) m.layers.mask = (k | 1) & ~128; } }
function craneWeld(top, L) { try { if (!DKM.on || L.length < 2 || !THREE.BufferGeometryUtils) return; const gs = L.map(o => { o.updateMatrix(); const g = o.geometry.clone(); g.applyMatrix4(o.matrix); return g; }), g = THREE.BufferGeometryUtils.mergeBufferGeometries(gs); gs.forEach(x => x.dispose()); if (!g) return;
  g.userData.dkN = 1; /* normales gardées exactes, comme les pièces d'origine */ const m = new THREE.Mesh(g, L[0].material); top.add(m); L.forEach(o => { if (DKM.ab) { o.visible = false; DKM.o.push(o); } else { top.remove(o); o.geometry.dispose(); } }); if (DKM.ab) DKM.c.push(m); } catch (e) {} } /* V310.315 : croisillons + mât d'une grue, et ses 2 haubans, en un dessin chacun */
window.__DKM = () => DKM; if (DKM.ab) window.__dkAB = old => { DKM.o.forEach(m => { m.visible = !!old; }); DKM.L.concat(DKM.c).forEach(m => { m.visible = !old; }); return [DKM.o.length, DKM.L.length, DKM.c.length]; };
function deckRibbon('''
rep("function deckRibbon(", JS)
rep("g.setIndex(idx); g.computeVertexNormals(); const m = new THREE.Mesh(g, mat); m.matrixAutoUpdate = false; m.updateMatrix(); scene.add(m); return m; }",
    "g.setIndex(idx); g.computeVertexNormals(); if (DK.acc) { DK.acc.push([g, mat]); if (!DKM.ab) return null; } const m = new THREE.Mesh(g, mat); m.matrixAutoUpdate = false; m.updateMatrix(); if (DK.acc) { m.visible = false; DKM.o.push(m); } scene.add(m); return m; }")
rep("  defs.forEach((def, di) => { def.K.forEach(k => {",
    "  DK.acc = DKM.on ? [] : null; /* V310.315 */\n  defs.forEach((def, di) => { def.K.forEach(k => {")
rep("  DK.ready = true; }",
    "  if (DK.acc) { try { dkMerge(); } catch (e) { console.warn(\"ponts\", e); if (DKM.ab) DKM.o.forEach(m => { m.visible = true; }); else DK.acc.forEach(([g, mat]) => { const m = new THREE.Mesh(g, mat); m.matrixAutoUpdate = false; m.updateMatrix(); scene.add(m); }); } DK.acc = null; }\n  DK.ready = true; }")
rep("function packNormals(g) { const N = g && g.attributes && g.attributes.normal;",
    "function packNormals(g) { if (g && g.userData && g.userData.dkN) { dkPack(g); return; } /* V310.315 */ const N = g && g.attributes && g.attributes.normal;")
rep("  CSM.cam = { x: cp.x, y: cp.y, z: cp.z }; }", "  try { dkCsm(cp, lim, kk); } catch (e) {} /* V310.315 */\n  CSM.cam = { x: cp.x, y: cp.y, z: cp.z }; }")
rep("  for (const o of scene.children) { const u = o.userData || {}; if (u.shS) continue;\n",
    "  for (const o of scene.children) { const u = o.userData || {}; if (u.shS) continue; if (u.dkR != null) { if (u.dkR) o.receiveShadow = true; u.shS = 1; continue; } /* V310.315 : ruban de pont soudé, choix repris de ses rubans d'origine */\n")

# ---------- 3. Grues
rep("const add = (m, g, px, py, pz) => { const o = new THREE.Mesh(g, m); o.position.set(px, py, pz); top.add(o); return o; };",
    "const add = (m, g, px, py, pz) => { const o = new THREE.Mesh(g, m); o.position.set(px, py, pz); top.add(o); return o; }; const crB = [], crS = [];")
rep("br.rotation.z = 0.8; top.add(br); }", "br.rotation.z = 0.8; top.add(br); crB.push(br); }")
rep("add(M, new THREE.BoxGeometry(1, 6, 1), 0, 3.5, 0);", "crB.push(add(M, new THREE.BoxGeometry(1, 6, 1), 0, 3.5, 0));")
rep("c.rotation.z = Math.atan2(ex, 6.5 - ey); top.add(c); });", "c.rotation.z = Math.atan2(ex, 6.5 - ey); top.add(c); crS.push(c); });")
rep("  const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.25, 8, 6),", "  craneWeld(top, crB); craneWeld(top, crS);\n  const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.25, 8, 6),")

open(P, "w", encoding="utf-8").write(s)
print("OK", P)
