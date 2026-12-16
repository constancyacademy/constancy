# V310.279 · sensation de conduite (liste B de Thomas : portière, bruits de rebond)
# Usage : python3 tools/patch_v310_279_conduite.py entree.html sortie.html
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# 1) portière : elle s'ouvrait VERS l'intérieur de la voiture (rotation dans le mauvais sens), c'était une boîte grise de taille fixe posée à 1,05 m du centre quelle que soit la voiture
#    · elle s'ouvre maintenant vers l'extérieur, à la taille et à la couleur de la voiture (couleur dominante de la carrosserie), collée au flanc gauche, vitre teintée
rep('''function makeDoor(mesh) {
  let paint = 0xcccccc; mesh.traverse(m => { if (m.isMesh && /white|lightblue|body|paint|main/i.test(m.material.name || "")) paint = m.material.color.getHex(); });
  const len = mesh.userData.len || 4.6, hinge = new THREE.Group(); hinge.position.set(1.05, 0.95, len * 0.12); mesh.add(hinge);
  const door = new THREE.Mesh(new THREE.BoxGeometry(0.1, 1.05, 1.5), new THREE.MeshLambertMaterial({ color: paint })); door.position.set(0, 0, -0.75); hinge.add(door);
  const glass = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.45, 1.2), new THREE.MeshPhongMaterial({ color: 0x0c1220, shininess: 90 })); glass.position.set(0, 0.6, -0.75); hinge.add(glass);
  return hinge;
}''', '''function makeDoor(mesh) {
  let paint = 0xcccccc; mesh.traverse(m => { if (m.isMesh && /white|lightblue|body|paint|main/i.test(m.material.name || "")) paint = m.material.color.getHex(); });
  /* V310.279 (liste B de Thomas · « portière ») : couleur dominante de la carrosserie (modèles à couleurs par sommet), taille et place prises sur la voiture elle-même */
  let B = null; try { B = carBox(mesh); } catch (e) {} if (!B) B = new THREE.Box3(new THREE.Vector3(-0.9, 0, -2.3), new THREE.Vector3(0.9, 1.45, 2.3));
  try { const bm = typeof bodyMesh === "function" ? bodyMesh(mesh) : null, ca = bm && bm.geometry.attributes.color, pa = bm && bm.geometry.attributes.position; if (ca) { mesh.updateMatrixWorld(true); const M = new THREE.Matrix4().copy(mesh.matrixWorld).invert().multiply(bm.matrixWorld), v = new THREE.Vector3(), W = B.max.x - B.min.x, Hh0 = B.max.y - B.min.y, L0 = B.max.z - B.min.z; const cn = ca.normalized ? (ca.array instanceof Uint8Array ? 255 : ca.array instanceof Uint16Array ? 65535 : 1) : 1, H = new Map(); for (let i = 0; i < ca.count; i++) { v.fromBufferAttribute(pa, i).applyMatrix4(M); if (v.x < B.max.x - W * 0.2 || v.y < B.min.y + Hh0 * 0.25 || v.y > B.min.y + Hh0 * 0.55 || v.z < B.min.z + L0 * 0.3 || v.z > B.min.z + L0 * 0.6) continue; const r = ca.getX(i) / cn, g = ca.getY(i) / cn, b = ca.getZ(i) / cn, l = r * 0.3 + g * 0.59 + b * 0.11; if (l < 0.04) continue; const k = (Math.round(r * 15) << 8) | (Math.round(g * 15) << 4) | Math.round(b * 15); const sat = Math.max(r, g, b) - Math.min(r, g, b); H.set(k, (H.get(k) || 0) + 0.25 + sat * 3); } let bk = -1, bn = 0; H.forEach((n, k) => { if (n > bn) { bn = n; bk = k; } }); if (bk >= 0) { const c = new THREE.Color(((bk >> 8) & 15) / 15, ((bk >> 4) & 15) / 15, (bk & 15) / 15); if (bm.material && bm.material.color) c.multiply(bm.material.color); paint = c.getHex(); } } } catch (e) {}
  const L = B.max.z - B.min.z, Hh = B.max.y - B.min.y, dl = clamp(L * 0.26, 0.9, 1.5), lo = clamp(Hh * 0.36, 0.4, 0.75), gh = clamp(Hh * 0.22, 0.25, 0.45);
  const hinge = new THREE.Group(); hinge.position.set(B.max.x - 0.04, B.min.y + Hh * 0.2 + lo / 2, B.min.z + L * 0.6); mesh.add(hinge);
  const door = new THREE.Mesh(new THREE.BoxGeometry(0.07, lo, dl), new THREE.MeshPhongMaterial({ color: paint, shininess: 60, specular: 0x333333 })); door.position.set(0.035, 0, -dl / 2); hinge.add(door);
  const glass = new THREE.Mesh(new THREE.BoxGeometry(0.04, gh, dl * 0.86), new THREE.MeshPhongMaterial({ color: 0x0c1220, shininess: 90, transparent: true, opacity: 0.75 })); glass.position.set(0.02, lo / 2 + gh / 2, -dl * 0.5); hinge.add(glass);
  const hd = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.04, 0.18), new THREE.MeshPhongMaterial({ color: 0xc8ccd2, shininess: 120 })); hd.position.set(0.08, lo * 0.25, -dl * 0.82); hinge.add(hd);
  return hinge;
}''')
# sens d'ouverture : vers l'extérieur (flanc gauche = +x, charnière à l'avant)
rep('if (E.door) E.door.rotation.y = Math.min(1.15, E.door.rotation.y + dt * 4.2);', 'if (E.door) E.door.rotation.y = -Math.min(1.15, -E.door.rotation.y + dt * 4.2); /* V310.279 : vers l\'extérieur */')
rep('const dr = makeDoor(carMesh); dr.rotation.y = 1.15;', 'const dr = makeDoor(carMesh); dr.rotation.y = -1.15;')
rep('D.door.rotation.y = clamp(1.15 - Math.max(0, D.t) * 3.5, 0, 1.15);', 'D.door.rotation.y = -clamp(1.15 - Math.max(0, D.t) * 3.5, 0, 1.15);')

# 2) bruits de rebond : les autos tamponneuses de la fête foraine ne s'entendent plus qu'à moins de 18 m (32 avant), au plus un choc toutes les 2,5 s, plus doux
rep('MIR.on || d > 32) return; const nw = performance.now(); if (nw - (bumpSound.t || 0) < 900) return; bumpSound.t = nw; const t = c.currentTime, v = 0.1 * Math.pow(clamp(1 - d / 32, 0, 1), 1.6);',
    'MIR.on || d > 18) return; const nw = performance.now(); if (nw - (bumpSound.t || 0) < 2500) return; bumpSound.t = nw; const t = c.currentTime, v = 0.07 * Math.pow(clamp(1 - d / 18, 0, 1), 1.6); /* V310.279 (liste B : bruits de rebond) */')

open(dst, "w", encoding="utf-8").write(s)
print("ok conduite")
