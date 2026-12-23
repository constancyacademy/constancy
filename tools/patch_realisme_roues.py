#!/usr/bin/env python3
# V310.323 · ROUE (• Développeur · Réalisme, ligne R134) · les roues tournent sur tous les véhicules : tracteurs et moissonneuses des champs, motos, motocross, jeeps du safari, golfettes, voitures de crew.
# Demande de Thomas : « les roues derrière ne tournent pas. C'est pas normal ».
# Usage : python3 tools/patch_realisme_roues.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Aucun fichier de plus, aucun dessin de plus (tracteur et moissonneuse : 5 dessins -> 1). Témoin : ?roues=0.
# Enveloppe prepModel, modelInstance et spinWheels, sans les réécrire.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const ROUE = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre des papiers introuvable ou en double"
for besoin in ("function prepModel(key, gltf) {", "function modelInstance(key, o = {}) {", "function spinWheels(mesh, v, steer, dt) {", "function carParts(mesh) {", "function obcOwn(m) {", "function packNormals(g) {"):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* V310.323 · ROUE (R134, Thomas : « les roues derrière ne tournent pas. C'est pas normal ») : les grandes roues arrière des tracteurs (seul un petit morceau de pneu tournait), les roues avant des moissonneuses, et celles des motos, motocross, jeeps, golfettes et voitures de crew, qui étaient figées · chaque roue tourne selon le chemin vraiment parcouru, à son propre rayon, les roues avant braquent · tout se passe dans le shader : 1 dessin par véhicule (tracteur et moissonneuse 5 → 1) · témoin ?roues=0 */
const ROUE = { on: !/[?&]roues=0/.test(location.search), A: new THREE.Vector3(),
  /* par modèle, en mètres, avant vers +z : [z, y, rayon, |x| mini, |x| maxi] de l'essieu avant puis de l'essieu arrière · br : les roues avant braquent */
  T: { tractor3: { f: [1.345, 0.78, 0.815, 0.55, 1.4], b: [-1.335, 0.915, 0.955, 0.5, 1.4], br: 1, px: 1 }, combine3: { f: [1.17, 1.22, 1.2, 1.2, 2.5], b: [-2.39, 1.22, 1.23, 1.2, 2.5], br: 0, px: 1 },
    golfcart3: { f: [1.025, 0.25, 0.256, 0.28, 0.7], b: [-0.776, 0.25, 0.252, 0.28, 0.7], br: 1 }, jeep3: { f: [1.58, 0.472, 0.48, 0.45, 1], b: [-1.039, 0.472, 0.48, 0.45, 1], br: 1 }, crewcar: { f: [1.443, 0.446, 0.455, 0.7, 1.3], b: [-1.644, 0.446, 0.455, 0.7, 1.3], br: 1 },
    moto: { f: [0.892, 0.358, 0.364, 0, 0.1], b: [-0.887, 0.358, 0.364, 0, 0.1] }, moto_cross: { f: [0.733, 0.365, 0.375, 0, 0.09], b: [-0.742, 0.37, 0.378, 0, 0.09] }, moto_real: { f: [0.725, 0.293, 0.3, 0, 0.075], b: [-0.695, 0.335, 0.34, 0, 0.095] } } };
// le modèle est remis d'un seul bloc (un maillage par matière) et chaque sommet de roue reçoit le numéro de son essieu
ROUE.prep = key => {
  const D = ROUE.T[key], M = MODELS[key], H = M && M.proto; if (!H || M.roue) return; H.updateMatrixWorld(true);
  const par = new Map(), v = new THREE.Vector3(); H.traverse(o => { if (o.isMesh && o.geometry) { if (!par.has(o.material)) par.set(o.material, []); par.get(o.material).push(o); } });
  const lots = []; for (const [mat, L] of par) {
    if (Array.isArray(mat)) return; const noms = Object.keys(L[0].geometry.attributes).filter(n => L.every(o => o.geometry.attributes[n])), g = new THREE.BufferGeometry();
    const suite = L.map(o => { const G2 = o.geometry, I = G2.index; return { o, N: I ? I.count : G2.attributes.position.count, at: i => (I ? I.getX(i) : i) }; }), tot = suite.reduce((s, q) => s + q.N, 0);
    for (const n of noms) { const a0 = L[0].geometry.attributes[n], k = a0.itemSize, octets = n !== "position" && n !== "normal" && L.every(o => { const a = o.geometry.attributes[n]; return a.array && a.array.constructor === a0.array.constructor && a.normalized === a0.normalized && a.itemSize === k; }), brut = octets && !a0.isInterleavedBufferAttribute, F = new (brut ? a0.array.constructor : Float32Array)(tot * k); let w = 0;
      for (const q of suite) { const a = q.o.geometry.attributes[n]; for (let i = 0; i < q.N; i++, w += k) { const j = q.at(i); if (n === "position") { v.fromBufferAttribute(a, j).applyMatrix4(q.o.matrixWorld); F[w] = v.x; F[w + 1] = v.y; F[w + 2] = v.z; } else if (n === "normal") { const e = a.normalized && !a.isInterleavedBufferAttribute && a.array instanceof Int8Array ? 1 / 127 : 1; v.set(a.getX(j) * e, a.getY(j) * e, a.getZ(j) * e).transformDirection(q.o.matrixWorld); F[w] = v.x; F[w + 1] = v.y; F[w + 2] = v.z; } else if (brut) for (let c = 0; c < k; c++) F[w + c] = a.array[j * k + c]; else { F[w] = a.getX(j); if (k > 1) F[w + 1] = a.getY(j); if (k > 2) F[w + 2] = a.getZ(j); if (k > 3) F[w + 3] = a.getW(j); } } }
      g.setAttribute(n, new THREE.BufferAttribute(F, k, brut ? a0.normalized : false)); }
    const P = g.attributes.position.array, W = new Uint8Array(tot * 4), dans = (i, E) => { const x = Math.abs(P[i * 3]), y = P[i * 3 + 1] - E[1]; return x >= E[3] && x <= E[4] && Math.hypot(P[i * 3 + 2] - E[0], y) <= E[2] * (y < E[2] * 0.35 ? 1.07 : 1); }; // un pneu n'est jamais parfaitement rond : plus de marge en bas, pas sous l'aile
    for (let i = 0; i < tot; i += 3) [D.f, D.b].forEach((E, e) => { if (dans(i, E) && dans(i + 1, E) && dans(i + 2, E)) W[i * 4] = W[i * 4 + 4] = W[i * 4 + 8] = e + 1; });
    g.setAttribute("aWh", new THREE.BufferAttribute(W, 4)); packNormals(g); const m = new THREE.Mesh(g, mat); m.name = L[0].name; m.castShadow = L[0].castShadow; m.receiveShadow = L[0].receiveShadow; lots.push(m); }
  while (H.children.length) H.remove(H.children[0]); lots.forEach(m => H.add(m));
  // repères vides : les anciens réglages (accessoires, tracteurs des champs) retrouvent les 4 roues à leur place
  if (D.px) [[D.f, "wheelF"], [D.b, "wheelB"]].forEach(([E, n]) => [-1, 1].forEach(s => { const w = new THREE.Group(); w.name = n; w.rotation.order = "YXZ"; w.position.set(s * (E[3] + E[4]) / 2, E[1], E[0]); w.userData.r = E[1]; H.add(w); }));
  M.wheelR = D.b[1]; M.roue = D; };
ROUE.mat = (m, S) => { const D = S.D, c = m.clone(), n = x => x.toFixed(4), own = obcOwn(m); c.defines = Object.assign({}, m.defines, { ROUE: Object.keys(ROUE.T).indexOf(S.key) + 1 }); ["c0", "e0", "p0"].forEach(k => { if (m.userData[k] && m.userData[k].isColor) c.userData[k] = m.userData[k].clone(); }); if (Object.prototype.hasOwnProperty.call(m, "customProgramCacheKey")) c.customProgramCacheKey = m.customProgramCacheKey;
  c.onBeforeCompile = function (sh, r) { if (own !== OBC0) own.call(this, sh, r); sh.uniforms.uRou = S.u;
    const tour = (p, centre) => `if (aWh.x > 0.5) { bool av = aWh.x < 1.5; float an = av ? uRou.x : uRou.y, cr = cos(an), sr = sin(an); vec3 q = ${p}${centre ? ` - vec3(0.0, av ? ${n(D.f[1])} : ${n(D.b[1])}, av ? ${n(D.f[0])} : ${n(D.b[0])})` : ""}; q = vec3(q.x, q.y * cr - q.z * sr, q.y * sr + q.z * cr); ${D.br ? `if (av) { float cb = cos(uRou.z), sb = sin(uRou.z), xl = ${centre ? `sign(position.x) * ${n((D.f[3] + Math.min(D.f[4], D.f[3] * 2)) / 2)}` : "0.0"}; q.x -= xl; q = vec3(q.x * cb + q.z * sb + xl, q.y, q.z * cb - q.x * sb); }` : ""} ${p} = q${centre ? ` + vec3(0.0, av ? ${n(D.f[1])} : ${n(D.b[1])}, av ? ${n(D.f[0])} : ${n(D.b[0])})` : ""}; }`;
    sh.vertexShader = "attribute vec4 aWh; uniform vec3 uRou;\n" + sh.vertexShader.replace("#include <beginnormal_vertex>", "#include <beginnormal_vertex>\n" + tour("objectNormal", false)).replace("#include <begin_vertex>", "#include <begin_vertex>\n" + tour("transformed", true)); };
  ROUE.mats.add(c); return c; };
ROUE.mats = new WeakSet();
// chaque véhicule mesure lui-même le chemin parcouru entre deux images : circulation, champs, safari, motocross et joueur, sans rien appeler
ROUE.pose = (g, key) => { const S = { key, D: ROUE.T[key], u: { value: new THREE.Vector3() }, x: 0, y: 0, z: 0, ok: 0, st: 0 }; g.userData.__rou = 1; ROUE.S.set(g, S);
  g.traverse(o => { if (!o.isMesh || !o.geometry.attributes.aWh) return; o.material = ROUE.mat(o.material, S);
    o.onBeforeRender = () => { const e = o.matrixWorld.elements, dx = e[12] - S.x, dy = e[13] - S.y, dz = e[14] - S.z; if (dx || dy || dz) { S.x = e[12]; S.y = e[13]; S.z = e[14]; const L = Math.hypot(e[8], e[9], e[10]) || 1, d = (dx * e[8] + dy * e[9] + dz * e[10]) / L; if (S.ok && Math.abs(d) < 5) { S.u.value.x = (S.u.value.x + d / (S.D.f[1] * L)) % 6.283185; S.u.value.y = (S.u.value.y + d / (S.D.b[1] * L)) % 6.283185; } S.ok = 1; } S.u.value.z = S.st;
      if (!ROUE.mats.has(o.material) && !Array.isArray(o.material)) o.material = ROUE.mat(o.material, S); }; }); };
ROUE.S = new WeakMap();
if (ROUE.on) {
  const pm0 = prepModel; prepModel = function (key, gltf) { const r = pm0(key, gltf); if (ROUE.T[key]) try { ROUE.prep(key); } catch (e) { console.warn("roues", key, e); } return r; };
  const mi0 = modelInstance; modelInstance = function (key, o) { const g = mi0(key, o); if (g && MODELS[key].roue) ROUE.pose(g, key); return g; };
  const sw0 = spinWheels; spinWheels = function (mesh, v, steer, dt) { sw0(mesh, v, steer, dt); const p = carParts(mesh); if (p.rou === undefined) { p.rou = null; mesh.traverse(o => { if (!p.rou && ROUE.S.has(o)) p.rou = ROUE.S.get(o); }); } if (p.rou) p.rou.st = clamp(steer || 0, -0.5, 0.5); };
}
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("ROUE posé : roues qui tournent sur 8 modèles de plus (témoin ?roues=0)")
