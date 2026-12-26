#!/usr/bin/env python3
# V310.324 · DEB (• Développeur · Réalisme, suite de LE3) · la tornade emporte de vrais objets en 3D (modèles du • Graphiste · Modèles 3D), un seul dessin comme avant.
# Usage : python3 tools/patch_realisme_debris.py index.html      (après patch_realisme_tornade.py, rejouable : « déjà posé »)
# Fichier : assets/3d/deb1_tornade.glb (182 Ko, demandé seulement quand une tornade se forme). Témoin : ?debris=0. Essai : ?cyclone=1.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const DEB = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre introuvable ou en double"
assert s.count("const TORN = {") == 1, "poser patch_realisme_tornade.py d'abord"
assert s.count("function dqGeo(g) {") == 1, "attendu absent : dqGeo"

BLOC = r"""/* ---------- V310.324 · DEB · la tornade emporte de vrais objets : tôles, panneaux, poubelles et caddies à la place des lambeaux plats, toujours en un seul dessin. Témoin : ?debris=0 */
const DEB = { on: !/[?&]debris=0/.test(location.search) && typeof TORN !== "undefined" && TORN.on, p: 0, me: null, g: new THREE.Vector3(1.35, 1.35, 1.35) };
// quatre modèles de • Graphiste · Modèles 3D réunis dans une seule géométrie · chaque sommet sait à quel débris il appartient, la place de chaque débris est lue dans un tableau
DEB.pose = g => { const N = PHONE ? 18 : 30, src = {}; g.scene.updateMatrixWorld(true); g.scene.traverse(o => { if (!o.isMesh) return; const q = o.geometry; dqGeo(q); q.applyMatrix4(o.matrixWorld); src[o.name] = q; DEB.map = DEB.map || o.material.map; });
  const S = ["tole", "panneau", "poubelle"].map(k => src[k]), K = []; if (S.includes(undefined) || !src.caddie) return; for (let i = 0; i < N; i++) K.push(i % (PHONE ? 16 : 10) === 5 ? src.caddie : S[i % 3]); /* le caddie est le plus lourd : 3 sur ordinateur, 1 sur téléphone */
  let nv = 0, ni = 0; K.forEach(q => { nv += q.attributes.position.count; ni += q.index.count; }); const P0 = new Float32Array(nv * 3), N0 = new Float32Array(nv * 3), T0 = new Float32Array(nv * 2), D0 = new Float32Array(nv), I0 = nv > 65535 ? new Uint32Array(ni) : new Uint16Array(ni); let v = 0, t = 0;
  K.forEach((q, i) => { const a = q.attributes, n = a.position.count; for (let j = 0; j < n; j++) { const w = v + j; P0[w * 3] = a.position.getX(j); P0[w * 3 + 1] = a.position.getY(j); P0[w * 3 + 2] = a.position.getZ(j); N0[w * 3] = a.normal.getX(j); N0[w * 3 + 1] = a.normal.getY(j); N0[w * 3 + 2] = a.normal.getZ(j); T0[w * 2] = a.uv.getX(j); T0[w * 2 + 1] = a.uv.getY(j); D0[w] = i; } for (let j = 0; j < q.index.count; j++) I0[t++] = v + q.index.getX(j); v += n; });
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(P0, 3)); geo.setAttribute("normal", new THREE.BufferAttribute(N0, 3)); geo.setAttribute("uv", new THREE.BufferAttribute(T0, 2)); geo.setAttribute("aD", new THREE.BufferAttribute(D0, 1)); geo.setIndex(new THREE.BufferAttribute(I0, 1));
  const u = { value: Array.from({ length: N }, () => new THREE.Matrix4().makeScale(0, 0, 0)) }, m = new THREE.MeshLambertMaterial({ map: DEB.map, side: THREE.DoubleSide, color: new THREE.Color(1.6, 1.6, 1.6), emissive: 0x3a3a40, emissiveMap: DEB.map }) /* éclaircis : sous le nuage, ils passaient pour des taches noires */;
  m.onBeforeCompile = sh => { sh.uniforms.uDeb = u; sh.vertexShader = "attribute float aD;\nuniform mat4 uDeb[" + N + "];\n" + sh.vertexShader.replace("#include <beginnormal_vertex>", "#include <beginnormal_vertex>\nobjectNormal = normalize(mat3(uDeb[int(aD + 0.5)]) * objectNormal + vec3(1e-6));").replace("#include <begin_vertex>", "#include <begin_vertex>\ntransformed = (uDeb[int(aD + 0.5)] * vec4(transformed, 1.0)).xyz;"); }; m.customProgramCacheKey = () => "debris" + N;
  const me = new THREE.Mesh(geo, m); me.frustumCulled = false; me.count = N; me.instanceMatrix = {}; me.setMatrixAt = (i, q) => { if (u.value[i]) u.value[i].copy(q).scale(DEB.g); }; DEB.me = me; DEB.place(); };
// les lambeaux plats restent jusqu'à l'arrivée des modèles, puis l'échange se fait sur place
DEB.place = () => { const a = TORN.deb, b = DEB.me; if (!a || !b || a === b) return; const q = a.parent; if (q) { q.remove(a); q.add(b); } b.visible = a.visible; TORN.deb = b; };
if (DEB.on) { const cs1 = cyBuild; cyBuild = function () { if (!DEB.p && THREE.GLTFLoader) { DEB.p = 1; try { new THREE.GLTFLoader().load("assets/3d/deb1_tornade.glb", g => { try { DEB.pose(g); } catch (e) { console.warn("débris", e); } }, undefined, () => {}); } catch (e) {} } return cs1.apply(this, arguments); }; }
/* DEB:fin */
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("DEB posé : débris 3D de la tornade (témoin ?debris=0)")
