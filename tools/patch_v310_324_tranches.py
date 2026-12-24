#!/usr/bin/env python3
"""V310.324 · Le tour de l'île dessiné par tranches (24.12.2026)
Mesuré au cloud sur téléphone : le sable (124 200 triangles), les vagues du rivage (34 560) et la mousse (19 800) partaient en entier à chaque image, partout, même au centre-ville sans plage en vue, soit 13 % des triangles.
- Les triangles sont rangés par direction autour de l'île (64 tranches), et une seule plage de tranches est envoyée : celles du champ de la caméra. Toujours un seul dessin par pièce.
- Le sable caché sous la chaussée de la ville (à plus de 15 m de son bord) n'est plus construit.
- Téléphone : les gros lots du décor fixe (30 000 sommets et plus : maisons de campagne, buissons, abribus) sont envoyés du premier au dernier morceau en vue, au lieu du lot entier. Les gros modèles (1 500 sommets et plus par pièce) sont d'abord rangés d'un bout à l'autre du lot.
Même image. Témoin : ?tranche=0. Usage : python3 tools/patch_v310_324_tranches.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const TRC = " in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("const SHOREW = { u: null };", r"""const SHOREW = { u: null };
/* V310.324 : pièces qui font le tour de l'île (sable, vagues, mousse) · triangles rangés par direction autour du centre, index écrit deux fois de suite pour qu'une plage de tranches puisse passer par la fin · avant chaque dessin, seule la plus courte plage qui contient toutes les tranches du champ est envoyée · ?tranche=0 : tout, comme avant */
const TRC = { on: !/[?&]tranche=0(&|$)/.test(location.search), n: 64, L: [] };
function tranches(me, cache) { if (!TRC.on) return; try { me.updateMatrixWorld(); const N = TRC.n, g = me.geometry, I = g.index.array, P = g.attributes.position, e = me.matrixWorld.elements, nt = I.length / 3, W = new Float32Array(P.count * 3);
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i); W[i * 3] = e[0] * x + e[4] * y + e[8] * z + e[12]; W[i * 3 + 1] = e[1] * x + e[5] * y + e[9] * z + e[13]; W[i * 3 + 2] = e[2] * x + e[6] * y + e[10] * z + e[14]; }
    const S = new Uint8Array(nt), C = new Int32Array(N + 1), B = Array.from({ length: N }, () => new THREE.Box3()), v = new THREE.Vector3();
    for (let t = 0; t < nt; t++) { const a = I[t * 3] * 3, b = I[t * 3 + 1] * 3, c = I[t * 3 + 2] * 3; if (cache && cache(W[a], W[a + 2]) && cache(W[b], W[b + 2]) && cache(W[c], W[c + 2])) { S[t] = 255; continue; }
      const q = Math.min(N - 1, Math.floor((Math.atan2(W[a + 2] + W[b + 2] + W[c + 2], W[a] + W[b] + W[c]) / Math.PI + 1) / 2 * N)); S[t] = q; C[q + 1]++; for (const k of [a, b, c]) B[q].expandByPoint(v.set(W[k], W[k + 1], W[k + 2])); }
    for (let q = 0; q < N; q++) C[q + 1] += C[q]; const M = C[N] * 3, J = new I.constructor(M * 2), at = C.slice(); for (let t = 0; t < nt; t++) { if (S[t] === 255) continue; const o = at[S[t]]++ * 3; J[o] = I[t * 3]; J[o + 1] = I[t * 3 + 1]; J[o + 2] = I[t * 3 + 2]; } J.copyWithin(M, 0, M);
    g.setIndex(new THREE.BufferAttribute(J, 1)); g.setDrawRange(0, M); TRC.L.push({ me, B, C, N, M }); const T = TRC.L[TRC.L.length - 1], F = new THREE.Frustum(), X = new THREE.Matrix4();
    me.onBeforeRender = (r, sc, cam) => { if (!TRC.on) { g.setDrawRange(0, M); return; } F.setFromProjectionMatrix(X.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); /* plus long trou de tranches hors champ, en tournant */ let run = 0, best = 0, end = 0; for (let k = 0; k < N * 2; k++) { const q = k % N; if (C[q + 1] === C[q] || !F.intersectsBox(B[q])) { if (++run > best) { best = run; end = k; } } else run = 0; if (run >= N) break; }
      if (best >= N) { g.setDrawRange(0, 0); return; } if (!best) { g.setDrawRange(0, M); return; } const q0 = (end + 1) % N, q1 = q0 + N - best, a = C[q0] * 3, b = q1 <= N ? C[q1] * 3 : M + C[q1 - N] * 3; g.setDrawRange(a, b - a); }; } catch (err) { console.warn("tranches", err); } }
/* téléphone · gros lot de décor fixe : morceaux dans l'ordre de fusion, chacun avec sa boîte (1,5 m de marge pour le vent) · avant chaque dessin, du premier au dernier morceau en vue */
function lotTri(L, mat) { if (!TRC.on || !TOUCH_DEV() || mat.transparent || L.length < 2) return null; let nv = 0; for (const g of L) { if (!g || !g.attributes.position) return null; nv += g.attributes.position.count; } if (nv < 30000) return null; const idx = !!L[0].index; if (L.some(g => !!g.index !== idx)) return null;
  const E = L.map(g => { g.computeBoundingBox(); return { g, b: g.boundingBox, n: idx ? g.index.count : g.attributes.position.count }; }); if (nv / L.length >= 1500) { const T = new THREE.Box3(); E.forEach(e => T.union(e.b)); const k = T.max.x - T.min.x > T.max.z - T.min.z ? "x" : "z"; E.sort((p, q) => p.b.min[k] + p.b.max[k] - q.b.min[k] - q.b.max[k]); E.forEach((e, i) => { L[i] = e.g; }); }
  let tot = 0; for (const e of E) tot += e.n; const B = [], C = [0]; let c = 0, box = null; for (const e of E) { if (!box) { box = new THREE.Box3(); B.push(box); C.push(c); } box.union(e.b); c += e.n; C[C.length - 1] = c; if (c - C[C.length - 2] >= tot / 64) box = null; } B.forEach(b => b.expandByScalar(1.5)); return B.length > 1 ? { B, C, tot } : null; }
function lotPose(me, Q) { if (!Q) return; const g = me.geometry, { B, C, tot } = Q, F = new THREE.Frustum(), X = new THREE.Matrix4(); TRC.L.push({ me, lot: 1 });
  me.onBeforeRender = (r, sc, cam) => { if (!TRC.on) { g.setDrawRange(0, tot); return; } F.setFromProjectionMatrix(X.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); let i = 0, j = B.length - 1; while (i <= j && !F.intersectsBox(B[i])) i++; while (j > i && !F.intersectsBox(B[j])) j--; if (i > j) g.setDrawRange(0, 0); else g.setDrawRange(C[i], C[j + 1] - C[i]); }; }
/* sable sous la chaussée de la ville, jamais visible (15 m de marge au bord, rivière gardée) */
const sousVille = (x, z) => Math.abs(x) < HALF - 15 && Math.abs(z) < HALF - 15 && (z < RZ0 - 15 || z > RZ1 + 15);""")
rep("mesh.renderOrder = 2; scene.add(mesh); SHOREW.mesh = mesh;", "mesh.renderOrder = 2; tranches(mesh); scene.add(mesh); SHOREW.mesh = mesh;")
rep("scene.add(sand); AURA.sandM = sand.material;", "tranches(sand, sousVille); scene.add(sand); AURA.sandM = sand.material;")
rep("mesh.renderOrder = 2; mesh.frustumCulled = false; scene.add(mesh);", "mesh.renderOrder = 2; mesh.frustumCulled = false; tranches(mesh); scene.add(mesh);")
rep("      unifyGeos(list.slice(i, i + FB), mat); const merged = THREE.BufferGeometryUtils.mergeBufferGeometries(list.slice(i, i + FB));", "      const lot = list.slice(i, i + FB); unifyGeos(lot, mat); const lotQ = lotTri(lot, mat), merged = THREE.BufferGeometryUtils.mergeBufferGeometries(lot);")
rep("freeOnUpload(merged, null, mat); const me = new THREE.Mesh(merged, mat); scene.add(me); CHUNKS.push(me); }", "freeOnUpload(merged, null, mat); const me = new THREE.Mesh(merged, mat); lotPose(me, lotQ); scene.add(me); CHUNKS.push(me); }")
open(f, "w", encoding="utf-8").write(s)
print("posé")
