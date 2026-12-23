# V310.318 · 60 i/s, 2e passe de dessins · ACCESSOIRES DES PERSONNAGES SOUDÉS
#   Mesure du 23.12 (vue du banc, de jour) : les êtres animés coûtent 321 dessins sur 1 130 et 133 des 155 dessins de la passe d'ombre.
#   Détail pièce par pièce : un bonnet d'hiver (porté par un passant sur deux depuis la version de Noël) est fait de 31 pièces séparées
#   (28 côtes en petites boîtes, chacune avec sa propre matière), soit 31 dessins + 31 dans la passe d'ombre pour UN passant proche.
#   Même chose pour le joueur : chaîne 41 pièces, tresses 34, taches de rousseur 64, serre-tête bois de renne 13, talkie à la ceinture 11.
#   Correction : à la fabrication, les pièces d'un même accessoire qui ont la même matière sont soudées en une seule géométrie.
#   Pour les couvre-chefs et les écharpes, les matières identiques à la couleur près sont réunies (la couleur passe dans les sommets).
#   Image gardée : seules les pièces posées sans déformation (déplacement, rotation, échelle égale sur les 3 axes) sont soudées.
#   Une pièce étirée (calotte, revers) reste telle quelle : la lumière et la neige posée s'y calculent sur sa forme d'origine.
#   Bonnet 31 → 3 dessins, chaîne 41 → 1, tresses 34 → 4, taches 64 → 1, bois de renne 13 → 1, casquette 4 → 2, écharpe 2 → 1.
#   Témoin : ?accweld=0 rend les pièces d'origine.
# usage : python3 tools/patch_v310_318_soudure.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
assert s.count("function accWeld(") == 0

rep("function accMat(c, shiny) {",
    "/* V310.318 · ACCESSOIRES SOUDÉS (60 i/s, 2e passe) : un bonnet d'hiver comptait 31 dessins (28 côtes en boîtes séparées, chacune avec sa matière), une chaîne 41, des tresses 34, des taches de rousseur 64, et autant dans la passe d'ombre pour ce qui est éclairé · à la fabrication, les pièces d'un même accessoire qui partagent la même matière deviennent une seule géométrie · mode 1 : les matières identiques à la couleur près sont réunies, la couleur passe dans les sommets (couvre-chefs, écharpes, sapin) · mode 2 : les pièces transparentes qui n'écrivent pas la profondeur et partagent la même matière sont soudées aussi (taches de rousseur) · un personnage posé dans le groupe garde toutes ses pièces (elles suivent ses os) · image gardée : seules les pièces posées sans déformation (déplacement, rotation, échelle égale sur les 3 axes) sont soudées, une pièce étirée (calotte, revers) reste telle quelle car la lumière et la neige s'y calculent sur sa forme d'origine · ?accweld=0 : pièces d'origine */\n"
    "const ACCW = { on: !/[?&]accweld=0/.test(location.search), n: 0, k: 0 };\n"
    "function accSig(m) { if (!m || Array.isArray(m) || !(m.isMeshLambertMaterial || m.isMeshPhongMaterial) || !m.color || m.map || m.alphaMap || m.envMap || m.emissiveMap || m.lightMap || m.aoMap || m.specularMap || m.normalMap || m.bumpMap || m.vertexColors || m.transparent || m.skinning || m.morphTargets || m.wireframe || m.alphaTest || !m.visible || m.__obc || Object.keys(m.userData || {}).length) return null;\n"
    "  return [m.type, m.side, m.flatShading ? 1 : 0, m.fog ? 1 : 0, m.emissive.getHex(), m.emissiveIntensity, m.isMeshPhongMaterial ? m.shininess + \"/\" + m.specular.getHex() : \"\", m.reflectivity, m.combine, m.depthTest ? 1 : 0, m.depthWrite ? 1 : 0, m.blending, m.opacity, m.polygonOffset ? 1 : 0, m.toneMapped ? 1 : 0, m.dithering ? 1 : 0, m.colorWrite ? 1 : 0].join(\"|\"); }\n"
    "function accWeld(g, mode) { try { const fold = mode & 1, trOk = mode & 2; if (!ACCW.on || !g || !g.isObject3D || g.userData.accW || !THREE.BufferGeometryUtils) return g; g.userData.accW = 1; g.updateMatrixWorld(true);\n"
    "    const inv = new THREE.Matrix4().copy(g.matrixWorld).invert(), by = new Map(), X = new THREE.Vector3(), Y = new THREE.Vector3(), Z = new THREE.Vector3(), OBR = THREE.Object3D.prototype.onBeforeRender, TEX = [\"map\", \"alphaMap\", \"emissiveMap\", \"normalMap\", \"bumpMap\", \"specularMap\", \"roughnessMap\", \"metalnessMap\", \"lightMap\", \"aoMap\"];\n"
    "    const visit = m => { if (!m.isMesh || m.isSkinnedMesh || m.isInstancedMesh || m.children.length || !m.visible || m.name || m.renderOrder || m.frustumCulled === false || m.onBeforeRender !== OBR || Object.keys(m.userData).length) return; const ge = m.geometry, mt = m.material; if (!ge || !ge.isBufferGeometry || !ge.attributes.position || ge.attributes.position.isInterleavedBufferAttribute || (ge.morphAttributes && Object.keys(ge.morphAttributes).length) || !mt || Array.isArray(mt) || (mt.transparent && !(trOk && !mt.depthWrite))) return;\n"
    "      for (let q = m.parent; q && q !== g; q = q.parent) if (!q.visible) return;\n"
    "      const rel = new THREE.Matrix4().multiplyMatrices(inv, m.matrixWorld); rel.extractBasis(X, Y, Z); const sx = X.length(), e = 1e-5 * sx; if (!(sx > 1e-9) || Math.abs(Y.length() - sx) > e || Math.abs(Z.length() - sx) > e || Math.abs(X.dot(Y)) > e * sx || Math.abs(X.dot(Z)) > e * sx || Math.abs(Y.dot(Z)) > e * sx || rel.determinant() <= 0) return; /* pièce étirée : laissée telle quelle */\n"
    "      const sg = fold ? accSig(mt) : null, key = sg ? sg + \"|\" + (m.castShadow ? 1 : 0) + (m.receiveShadow ? 1 : 0) : mt; let L = by.get(key); if (!L) by.set(key, L = []); L.push([m, rel]); };\n"
    "    const walk = o => { for (const m of o.children.slice()) { const u = m.userData || {}; if (m.isBone || m.isSkinnedMesh || u.q || u.lodOne || u.mixer || u.rig) continue; /* un personnage : ses pièces suivent ses os */ visit(m); walk(m); } }; walk(g);\n"
    "    for (const L of by.values()) { if (L.length < 2) continue; const mats = [...new Set(L.map(q => q[0].material))], c0 = mats[0].color, same = mats.length === 1 || mats.every(q => q.color.equals(c0)), idx = L.every(q => !!q[0].geometry.index), uv = L.every(q => !!q[0].geometry.attributes.uv), nor = L.every(q => !!q[0].geometry.attributes.normal);\n"
    "      if (!uv && mats.some(q => TEX.some(t => q[t]))) continue; /* une image a besoin de ses coordonnées */ if (!nor && !L.every(q => !q[0].geometry.attributes.normal)) continue;\n"
    "      const gs = L.map(([m, rel]) => { let x = m.geometry; x = idx || !x.index ? x.clone() : x.toNonIndexed(); for (const k of Object.keys(x.attributes)) if (k !== \"position\" && !(k === \"normal\" && nor) && !(k === \"uv\" && uv)) x.deleteAttribute(k); x.morphAttributes = {}; x.groups = []; x.applyMatrix4(rel);\n"
    "        if (!same) { const n = x.attributes.position.count, a = new Float32Array(n * 3), c = m.material.color; for (let i = 0; i < n; i++) { a[i * 3] = c.r; a[i * 3 + 1] = c.g; a[i * 3 + 2] = c.b; } x.setAttribute(\"color\", new THREE.BufferAttribute(a, 3)); } return x; });\n"
    "      const mg = THREE.BufferGeometryUtils.mergeBufferGeometries(gs); gs.forEach(x => x.dispose()); if (!mg) continue; let mat = mats[0]; if (!same) { mat = mats[0].clone(); mat.color.setRGB(1, 1, 1); mat.vertexColors = true; }\n"
    "      const m0 = L[0][0], nm = new THREE.Mesh(mg, mat); nm.castShadow = m0.castShadow; nm.receiveShadow = m0.receiveShadow; nm.userData.accN = L.length; g.add(nm); for (const q of L) q[0].parent.remove(q[0]); ACCW.n += L.length; ACCW.k++; }\n"
    "  } catch (e) {} return g; }\n"
    "function accMat(c, shiny) {")

rep("function headAcc(h, obj) { const F = faceFrame(h); if (!F) return null; attachToHead(F, obj); return obj; }",
    "function headAcc(h, obj) { const F = faceFrame(h); if (!F) return null; attachToHead(F, accWeld(obj)); return obj; }")
rep("function boneAcc(h, re, obj, wpos) { let bone = null;", "function boneAcc(h, re, obj, wpos) { accWeld(obj); /* V310.318 */ let bone = null;")
rep("  return headAcc(h, g); }\nfunction addFaceHair(", "  return headAcc(h, accWeld(g, 1)); }\nfunction addFaceHair(")
rep("return boneAcc(h, /^neck_01$/, g, V(nk.x, nk.y - 0.02, nk.z)); }", "return boneAcc(h, /^neck_01$/, accWeld(g, 1), V(nk.x, nk.y - 0.02, nk.z)); }")
rep("F.c.addScaledVector(F.fwd, 0.03); attachToHead(F, gl); return gl; }", "F.c.addScaledVector(F.fwd, 0.03); attachToHead(F, accWeld(gl)); return gl; }")
rep("F.c.addScaledVector(F.fwd, 0.022); attachToHead(F, g); return g; }", "F.c.addScaledVector(F.fwd, 0.022); attachToHead(F, accWeld(g, 2)); return g; }")
open(p, "w", encoding="utf-8").write(s); print("ok soudure")
