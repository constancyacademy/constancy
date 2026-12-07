#!/usr/bin/env python3
"""V310.209d · CRATÈRE DU MÉTÉORE SANS BLOCS (bug 11 du gameplay de Thomas, 7/12 16h49, 4:28 : « cratère en blocs orange »)
Le modèle Tripo crater3 (27 Ko, quelques dizaines de faces) donnait de grandes lames orange plates. À la place : un vrai cratère lisse
(bord de roche sombre en tour, 48 segments, pente douce vers un fond de lave qui rougeoie), même emplacement, même lueur, même balise.
Le chargement du modèle n'est plus nécessaire. Usage : python3 tools/patch_v310_209d_cratere.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html"); s = p.read_text(encoding="utf-8")
old = 'if (!D.crater && MODELS.crater3 && typeof JW !== "undefined") {'
new = 'if (!D.crater && typeof JW !== "undefined") { /* V310.209d : cratère construit (plus le modèle crater3 en blocs) */'
assert s.count(old) == 1; s = s.replace(old, new)
old2 = 'tripoIM("crater3", [{ x, y: h - 2.2, z, ry: q() * 6.28 }]);'
new2 = '''{ const pr = [[0, -3.2], [5.5, -2.9], [10, -1.9], [13.5, -0.4], [15.5, 1.6], [17, 2.4], [18.6, 1.9], [21, 0.6], [24, -0.4], [26, -1.2]].map(([r, y]) => new THREE.Vector2(r, y)); const geo = new THREE.LatheGeometry(pr, 48); { const P = geo.attributes.position, C = new Float32Array(P.count * 3); for (let i = 0; i < P.count; i++) { const px = P.getX(i), pz = P.getZ(i), py = P.getY(i), r = Math.hypot(px, pz), n = Math.sin(Math.atan2(pz, px) * 7 + r * 0.6) * 0.35; P.setY(i, py + n * Math.min(1, r / 10)); const hot = Math.max(0, 1 - r / 9), k = 0.16 + 0.07 * Math.sin(i * 1.7); C[i * 3] = k + hot * 0.75; C[i * 3 + 1] = k * 0.8 + hot * 0.22; C[i * 3 + 2] = k * 0.7; } geo.setAttribute("color", new THREE.BufferAttribute(C, 3)); geo.computeVertexNormals(); }
        const rim = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95, metalness: 0 })); rim.position.set(x, h - 0.2, z); rim.receiveShadow = true; scene.add(rim);
        const lava = new THREE.Mesh(new THREE.CircleGeometry(6.2, 40), new THREE.MeshBasicMaterial({ color: 0xff5a1a })); lava.rotation.x = -Math.PI / 2; lava.position.set(x, h - 3.25, z); scene.add(lava); SAVANE.cratL = lava; }'''
assert s.count(old2) == 1; s = s.replace(old2, new2)
p.write_text(s, encoding="utf-8"); print("OK V310.209d")
