# V310.315 · base V310.314 (fumée liée à la voiture cassée gardée), rien d'autre du validé ne change
#   · véhicules garés (locations : voitures, voiturettes, deux-roues) dessinés en un morceau par matériau tant que personne ne les prend · mêmes géométries, mêmes matériaux, image identique · ?rmerge=0 coupe
#   · banc ?diag=1 : « sansvehicules » et « sanspietons » cachés juste avant chaque rendu (le jeu les remontrait pendant sa mise à jour)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

rep("const rentals = [];\n",
    "const rentals = [];\n"
    "/* V310.315 · 60 i/s (banc de Thomas 22.12 18h27 : 953 dessins en ville = 92 % d'images lentes, 346 = 60 i/s) : un véhicule garé est dessiné en un morceau par matériau tant que personne ne le prend (12 dessins → 3 à 4 pour une voiture), mêmes géométries et matériaux, image identique · défait dès qu'on monte dedans */\n"
    "const RMG = { on: !/[?&]rmerge=0/.test(location.search), i: 0, n: 0, kinds: { voiture: 1, golfette: 1, trottinette: 1, velo: 1, scooter: 1, moto: 1 } };\n"
    "function rmPlain(g) { const out = new THREE.BufferGeometry(); for (const k in g.attributes) { const a = g.attributes[k]; if (a.isInterleavedBufferAttribute) { const n = a.count, s = a.itemSize, arr = new Float32Array(n * s); for (let i = 0; i < n; i++) for (let j = 0; j < s; j++) arr[i * s + j] = j === 0 ? a.getX(i) : j === 1 ? a.getY(i) : j === 2 ? a.getZ(i) : a.getW(i); out.setAttribute(k, new THREE.BufferAttribute(arr, s, a.normalized)); } else out.setAttribute(k, a.clone()); } if (g.index) out.setIndex(g.index.clone()); return out; }\n"
    "function rmMerge(r) { const m = r.mesh; if (!m || m.userData.rmG || m === carMesh || !RMG.kinds[r.kind]) return; const U = { made: [], hid: [] }; m.userData.rmG = U;\n"
    "  try { m.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(m.matrixWorld).invert(), G0 = new Map(), M = new THREE.Matrix4(), OBR = THREE.Object3D.prototype.onBeforeRender;\n"
    "    m.traverse(o => { if (!o.isMesh || o.isSkinnedMesh || o.isInstancedMesh || !o.visible || Array.isArray(o.material) || !o.geometry || o.morphTargetInfluences || o.userData.rmNew) return; for (let q = o.parent; q && q !== m; q = q.parent) if (!q.visible) return;\n"
    "      const mt = o.material, g = o.geometry, pa = g.attributes && g.attributes.position; if (!mt || mt.transparent || mt.isShaderMaterial || mt.isPointsMaterial || !pa || !pa.count || (pa.array && !pa.array.length) || o.onBeforeRender !== OBR || o.frustumCulled === false || o.renderOrder || (g.morphAttributes && Object.keys(g.morphAttributes).length) || g.groups && g.groups.length > 1) return;\n"
    "      M.multiplyMatrices(inv, o.matrixWorld); if (M.determinant() <= 0) return; /* pièce en miroir : gardée telle quelle */\n"
    "      const k = mt.uuid + \"|\" + Object.keys(g.attributes).sort().map(a => a + g.attributes[a].itemSize).join(\",\") + \"|\" + (g.index ? 1 : 0) + \"|\" + (o.castShadow ? 1 : 0) + (o.receiveShadow ? 1 : 0) + \"|\" + o.layers.mask; (G0.get(k) || G0.set(k, []).get(k)).push([o, M.clone()]); });\n"
    "    for (const L of G0.values()) { if (L.length < 2) continue; const gs = L.map(([o, Mo]) => { const g = rmPlain(o.geometry); g.applyMatrix4(Mo); return g; }); let mg = null; try { mg = THREE.BufferGeometryUtils.mergeBufferGeometries(gs); } catch (e) {} gs.forEach(g => g.dispose()); if (!mg) continue;\n"
    "      const o0 = L[0][0], nm = new THREE.Mesh(mg, o0.material); nm.userData.rmNew = 1; nm.castShadow = o0.castShadow; nm.receiveShadow = o0.receiveShadow; nm.layers.mask = o0.layers.mask; m.add(nm); nm.updateMatrixWorld(true); U.made.push(nm); L.forEach(([o]) => { o.visible = false; U.hid.push(o); }); }\n"
    "    if (U.made.length) RMG.n++; } catch (e) { rmUnmerge(m); m.userData.rmG = { made: [], hid: [] }; } }\n"
    "function rmUnmerge(m) { const U = m && m.userData.rmG; if (!U) return; U.made.forEach(x => { m.remove(x); x.geometry.dispose(); }); U.hid.forEach(o => { o.visible = true; }); delete m.userData.rmG; }\n"
    "function rmTick() { if (!RMG.on || !rentals.length) return; for (let k = 0; k < 4; k++) { RMG.i = (RMG.i + 1) % rentals.length; const r = rentals[RMG.i]; if (r && r.mesh && !r.mesh.userData.rmG && r.mesh !== carMesh && r.mesh.parent) rmMerge(r); } }\n")
# on monte dedans : le véhicule redevient fait de ses pièces (roues, conducteur, sirène…)
rep("    carMesh = n.r.mesh; carMesh.visible = true; [...carMesh.children].forEach(ch => { if (ch.material === DRIVER_M) carMesh.remove(ch); }); // le conducteur descend",
    "    try { rmUnmerge(n.r.mesh); } catch (e) {} /* V310.315 */ carMesh = n.r.mesh; carMesh.visible = true; [...carMesh.children].forEach(ch => { if (ch.material === DRIVER_M) carMesh.remove(ch); }); // le conducteur descend")
rep("try { updateBuee(dt); } catch (e) {}", "try { updateBuee(dt); } catch (e) {} try { rmTick(); } catch (e) {}")
# banc : cacher juste avant le rendu
rep("renderer.render = function (a, b) { const t0 = performance.now(); R0.call(this, a, b);",
    "renderer.render = function (a, b) { const t0 = performance.now(); if (DIAG.hid.length) for (const h of DIAG.hid) h[0].visible = false; /* V310.315 */ R0.call(this, a, b);")
rep('const GAME_V = "310.314";', 'const GAME_V = "310.315";')
open(p, "w", encoding="utf-8").write(s); print("ok")
