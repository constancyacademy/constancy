#!/usr/bin/env python3
# V310.323 · ROUP (• Développeur · Réalisme, ligne R134, suite) · plus aucun morceau de caisse ne tourne avec les roues, sous les voitures.
# Usage : python3 tools/patch_realisme_roues_nettes.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Aucun fichier de plus, aucun dessin de plus. Témoin : ?rouesnet=0.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const ROUP = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre des papiers introuvable ou en double"
for besoin in ("function prepModel(key, gltf) {",):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* V310.323 · ROUP (R134, suite) : derrière les voitures, des bouts de passage de roue et de suspension restés collés aux roues découpées tournaient avec elles et pendaient sous la caisse (bien visibles sur la citadine du début, blancs de neige) · chaque roue ne garde que son pneu et sa jante · un peu moins de triangles, aucun dessin de plus · témoin ?rouesnet=0 */
const ROUP = { on: !/[?&]rouesnet=0/.test(location.search), n: {} };
ROUP.net = key => { const H = MODELS[key] && MODELS[key].proto; if (!H) return; H.updateMatrixWorld(true); const v = new THREE.Vector3(), c = new THREE.Vector3(), a = new THREE.Vector3(), b = new THREE.Vector3(), d = new THREE.Vector3(), faits = [];
  H.traverse(w => { if ((w.name !== "wheelF" && w.name !== "wheelB") || !w.children.length || !w.userData.rr) return; const R = w.userData.rr; c.setFromMatrixPosition(w.matrixWorld); v.set(1, 0, 0).transformDirection(w.matrixWorld); const dehors = Math.sign(c.x) * Math.sign(v.x) || 1;
    w.children.forEach(m => { if (!m.isMesh || m.geometry.index) return; const G2 = m.geometry, P = G2.attributes.position, nt = Math.floor(P.count / 3), X = P.array, ote = new Uint8Array(nt), L = []; if (P.itemSize !== 3 || nt < 40) return;
      // un passage de roue regarde vers l'axe, une bande de roulement regarde dehors
      for (let t = 0; t < nt; t++) { const i = t * 9; a.set(X[i], X[i + 1], X[i + 2]); b.set(X[i + 3], X[i + 4], X[i + 5]); d.set(X[i + 6], X[i + 7], X[i + 8]); const r = Math.min(Math.hypot(a.y, a.z), Math.hypot(b.y, b.z), Math.hypot(d.y, d.z)) / R, my = (a.y + b.y + d.y) / 3, mz = (a.z + b.z + d.z) / 3, mx = (a.x + b.x + d.x) / 3 * dehors; b.sub(a); d.sub(a); b.cross(d); const s = (b.y * my + b.z * mz) / ((b.length() || 1) * (Math.hypot(my, mz) || 1)); if (r > 0.9 && s > 0.5) L.push(mx); else if (r > 0.93 && s < -0.25) ote[t] = 1; }
      // rien de plus profond que le pneu
      if (L.length > 30) { L.sort((p, q) => p - q); const q = k => L[Math.floor((L.length - 1) * k)], large = q(0.97) - q(0.03), dedans = q(0.03) - Math.max(large * 0.16, R * 0.04), T = []; if (large > R * 0.18) { for (let t = 0; t < nt; t++) if (!ote[t] && Math.max(X[t * 9] * dehors, X[t * 9 + 3] * dehors, X[t * 9 + 6] * dehors) < dedans) T.push(t); if (T.length < nt * 0.14) T.forEach(t => { ote[t] = 1; }); } }
      // morceaux isolés qui dépassent du pneu
      const id = new Map(), par = new Int32Array(nt), f = i => { while (par[i] !== i) i = par[i] = par[par[i]]; return i; }, e = R * 0.004; for (let t = 0; t < nt; t++) par[t] = t; for (let t = 0; t < nt; t++) if (!ote[t]) for (let k = 0; k < 3; k++) { const i = t * 9 + k * 3, K = Math.round(X[i] / e) + "_" + Math.round(X[i + 1] / e) + "_" + Math.round(X[i + 2] / e); if (id.has(K)) par[f(t)] = f(id.get(K)); else id.set(K, t); }
      const N = new Map(); let gros = 0; for (let t = 0; t < nt; t++) if (!ote[t]) { const g = f(t), o = N.get(g) || { n: 0, r: 0 }; o.n++; for (let k = 0; k < 3; k++) o.r = Math.max(o.r, Math.hypot(X[t * 9 + k * 3 + 1], X[t * 9 + k * 3 + 2]) / R); N.set(g, o); gros = Math.max(gros, o.n); } for (let t = 0; t < nt; t++) if (!ote[t]) { const o = N.get(f(t)); if (o.n < gros * 0.4 && o.r > 0.8) ote[t] = 1; }
      let nb = 0; for (let t = 0; t < nt; t++) nb += ote[t]; if (nb && nb < nt * 0.35) faits.push([m, ote, nt - nb, nb]); }); });
  let s = 0; faits.forEach(([m, ote, reste, nb]) => { const G2 = m.geometry, g2 = new THREE.BufferGeometry(); for (const n in G2.attributes) { const at = G2.attributes[n], k = at.itemSize * 3, A = new at.array.constructor(reste * k); let j = 0; for (let t = 0; t < ote.length; t++) if (!ote[t]) { for (let q = 0; q < k; q++) A[j + q] = at.array[t * k + q]; j += k; } g2.setAttribute(n, new THREE.BufferAttribute(A, at.itemSize, at.normalized)); } Object.assign(g2.userData, G2.userData); m.geometry = g2; s += nb; }); if (s) ROUP.n[key] = s; };
if (ROUP.on) { const pn0 = prepModel; prepModel = function (key, gltf) { const r = pn0(key, gltf); if (/^(car_(?!.*pickup)|ambulance)/.test(key)) /* les pneus à crampons des pick-up sont déjà propres */ try { ROUP.net(key); } catch (e) { console.warn("roues nettes", key, e); } return r; }; }
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("ROUP posé : roues nettes (témoin ?rouesnet=0)")
