#!/usr/bin/env python3
# FILE · I7 · Bonnets de Noël pour les chats et les chiens
# Usage : python3 tools/patch_file_bonnets.py index.html
# Demande : Gameplay de Thomas du 21.12 (« bonnets pour les animaux », comme les passants et le Rex, jusqu'au 6.1).
# Après : Les chats du quartier et les chiens en promenade portent un petit bonnet rouge à pompon, en décembre et jusqu'au 6 janvier.
# Tous les bonnets tiennent dans une seule série : 1 dessin en tout, seulement quand un animal est à moins de 60 m (45 m sur téléphone),
# 0 sinon. Le bonnet suit la tête du chien (os Head), roulade comprise. Témoin : ?bonnets=0. 0 texte neuf.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "FILE · I7" in s:
    print("I7 : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('function meow() {', r'''/* FILE · I7 (Thomas, 21.12 : « bonnets pour les animaux ») : une seule série pour tous les chats et les chiens · ?bonnets=0 pour couper */
const PETH = { on: !/[?&]bonnets=0\b/.test(location.search), im: null, n: 26, loc: null, M: new THREE.Matrix4(), O: new THREE.Matrix4(), v: new THREE.Vector3(), w: new THREE.Vector3(), q: new THREE.Quaternion(), e: new THREE.Euler(), s: new THREE.Vector3() };
function petHatGeo() { const parts = [], add = (g, c) => { const n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = c[0]; a[i * 3 + 1] = c[1]; a[i * 3 + 2] = c[2]; } g.setAttribute("color", new THREE.BufferAttribute(a, 3)); parts.push(g); }, red = [0.8, 0.05, 0.13], wh = [0.97, 0.96, 0.93];
  const cone = new THREE.CylinderGeometry(0.09, 1, 2.1, 16, 6, true), P = cone.attributes.position; for (let i = 0; i < P.count; i++) { const f = Math.max(0, (P.getY(i) + 1.05) / 2.1 - 0.25) / 0.75; P.setX(i, P.getX(i) + f * f * 1.05); P.setZ(i, P.getZ(i) - f * f * 0.35); P.setY(i, P.getY(i) + 1.05 - f * f * f * 0.95); } cone.computeVertexNormals(); add(cone, red);
  const rim = new THREE.TorusGeometry(1, 0.24, 8, 20); rim.rotateX(Math.PI / 2); rim.translate(0, 0.06, 0); add(rim, wh); const pom = new THREE.SphereGeometry(0.36, 10, 8); pom.translate(1.1, 1.12, -0.36); add(pom, wh); /* la pointe retombe sur le côté */
  return THREE.BufferGeometryUtils.mergeBufferGeometries(parts); }
function petHats() { if (!PETH.on) return; const day = XM.off ? 0 : xmasDay(), H = PETH; if (!day) { if (H.im) H.im.visible = false; return; }
  if (!H.im) { if (!THREE.BufferGeometryUtils) return; const m = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide, emissive: 0x1c0a0c }); m.userData.noSnow = true; H.im = new THREE.InstancedMesh(petHatGeo(), m, H.n); H.im.frustumCulled = false; H.im.count = 0; H.im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); scene.add(H.im); }
  const o = target(), R2 = PHONE ? 2025 : 3600; let k = 0; const near = p => (p.x - o.x) ** 2 + (p.z - o.z) ** 2 < R2;
  if (!G.inside) { const c3 = !!MODELS.cat3; for (const c of CATS.list) { if (!c.m.visible || k >= H.n || !near(c.m.position)) continue; const h = c.m.rotation.y; H.v.set(0, c3 ? 0.478 : 0.44, c3 ? 0.27 : 0.32).applyAxisAngle(THREE.Object3D.DefaultUp, h).add(c.m.position); H.e.set(0.12, h, 0, "YXZ"); H.M.compose(H.v, H.q.setFromEuler(H.e), H.s.setScalar(c3 ? 0.088 : 0.07)); H.im.setMatrixAt(k++, H.M); }
    for (const d of life.dogs) { if (!d.mesh.visible || k >= H.n || !near(d.mesh.position)) continue; const b = d.hb === undefined ? (d.hb = d.mesh.getObjectByName("Head") || null) : d.hb; if (!b) continue;
      if (!H.loc) { if (d.mesh.userData.gstA || !(d.hw = (d.hw || 0) + 1) || d.hw < 3) continue; const h = d.mesh.rotation.y; b.getWorldPosition(H.v); H.w.set(0, 0.14, 0.02).applyAxisAngle(THREE.Object3D.DefaultUp, h); H.v.add(H.w); H.e.set(0.1, h, 0, "YXZ"); H.M.compose(H.v, H.q.setFromEuler(H.e), H.s.setScalar(0.1)); H.loc = new THREE.Matrix4().copy(b.matrixWorld).invert().multiply(H.M); }
      b.updateWorldMatrix(true, false); H.im.setMatrixAt(k++, H.M.multiplyMatrices(b.matrixWorld, H.loc)); } }
  H.im.count = k; H.im.visible = k > 0; if (k) H.im.instanceMatrix.needsUpdate = true; }
function meow() {''')
rep('updateCats(dt); updateDispute(dt);', 'updateCats(dt); try { petHats(); } catch (e) { PETH.on = false; console.warn("bonnets", e); } updateDispute(dt);')
open(p, "w", encoding="utf-8").write(s)
print("I7 : posé (2 remplacements) · témoin ?bonnets=0")
