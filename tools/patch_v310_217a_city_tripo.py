# V310.217a · Visuel a) de l'Expert (8/12 4h55) : la Constancy City de l'accueil devient le modèle Tripo 511f7909 (152 Ko au lieu de 424 Ko, plus léger)
# · car_nacre3 = assets/m_car_nacre3.json (copie de assets/3d/constancy_city.glb, meshopt + webp 512) · roues découpées par prepModel comme Minuit/Éclipse
# · l'ancien car_nacre n'est plus téléchargé (repli : ?nacre=v1) · accueil, voiture du joueur, parking de luxe
import sys, shutil, os
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('car_nacre: { len: 5.0, vc: true }, ', 'car_nacre: { len: 5.0, vc: true }, car_nacre3: { len: 5.0, face: "x" } /* V310.217a */, ')
rep('const rank = k => k === "car_nacre" ? 0 :', 'const rank = k => k === "car_nacre" || k === "car_nacre3" ? 0 :')
rep('DINOL.keys = lazyD ? all.filter(k => rank(k) === 2) : []; let keys = lazyD ? all.filter(k => rank(k) < 2) : all;',
    'DINOL.keys = lazyD ? all.filter(k => rank(k) === 2) : []; let keys = lazyD ? all.filter(k => rank(k) < 2) : all; keys = keys.filter(k => NACV1 ? k !== "car_nacre3" : k !== "car_nacre"); /* V310.217a */')
rep('function loadModels() {', 'const NACV1 = /[?&]nacre=v1\\b/.test(location.search); /* V310.217a */ function NACM() { return MODELS.car_nacre3 || MODELS.car_nacre; }\nfunction loadModels() {')
rep('const R3 = { citadine: "car_city3", coupe: "car_coupe3", suv: "car_suv3" }[def.id];', 'const R3 = { citadine: "car_city3", coupe: "car_coupe3", suv: "car_suv3", nacre: "car_nacre3" }[def.id];')
rep('(def.id === "nacre" && !MODELS.car_nacre))) return makeSupercar(def);', '(def.id === "nacre" && !NACM()))) return makeSupercar(def);')
rep('MODELS.car_nacre && MODELS.car_nacre.proto', 'NACM() && NACM().proto', 3)
rep('lux: ["car_hyper", "car_gt", "car_nacre",', 'lux: ["car_hyper", "car_gt", NACV1 ? "car_nacre" : "car_nacre3",')
open(p, "w", encoding="utf-8").write(s)
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets")
if not os.path.exists(os.path.join(d, "m_car_nacre3.json")): shutil.copyfile(os.path.join(d, "3d", "constancy_city.glb"), os.path.join(d, "m_car_nacre3.json"))
print("217a OK")
# · modèles Tripo compressés (KHR_mesh_quantization : positions, normales, UV en entiers) : three r128 ne les remet pas en flottants avant la fusion (applyMatrix4 tronquait tout, voiture invisible) · on les convertit d'abord (couleurs inchangées)
s = open(p, encoding="utf-8").read()
DQ = '''function dqGeo(g) { /* V310.217a */ ["position", "normal", "uv"].forEach(n => { const a = g.attributes[n]; if (!a) return; const il = !!a.isInterleavedBufferAttribute, A = il ? a.data.array : a.array; if (A instanceof Float32Array) return; const st = il ? a.data.stride : a.itemSize, of = il ? a.offset : 0, k = a.itemSize, N = a.count, d = !a.normalized ? 1 : A instanceof Int8Array ? 127 : A instanceof Uint8Array ? 255 : A instanceof Int16Array ? 32767 : A instanceof Uint16Array ? 65535 : 1, F = new Float32Array(N * k); for (let i = 0; i < N; i++) for (let c = 0; c < k; c++) { const v = A[i * st + of + c]; F[i * k + c] = a.normalized ? Math.max(-1, v / d) : v; } g.setAttribute(n, new THREE.BufferAttribute(F, k)); }); }
function prepModel(key, gltf) {'''
assert s.count('function prepModel(key, gltf) {') == 1; s = s.replace('function prepModel(key, gltf) {', DQ, 1)
a = 'const def = MODEL_DEFS[key], root = gltf.scene; root.updateMatrixWorld(true); fixVC(root);'
assert s.count(a) == 1; s = s.replace(a, a + ' root.traverse(o => { if (o.isMesh && !o.isSkinnedMesh && o.geometry) try { dqGeo(o.geometry); } catch (e) {} }); /* V310.217a */', 1)
open(p, "w", encoding="utf-8").write(s); print("217a dq OK")
