# V310.267 · Finitions boutique (Expert jeu 15/12 3h40)
# · Jantes chromées : c'étaient des disques blancs pleins (disque clair + rayons clairs = rien ne se détache). Fond de jante sombre, rebord chrome, 6 rayons chrome bien visibles, éclats plus grands
# · Traînée lumineuse : plus large, et remise à zéro si la voiture saute de plus de 6 m (téléportation, livraison, changement de véhicule) : sinon un ruban multicolore pouvait relier l'ancienne et la nouvelle position (l'« arc » vu par l'Expert)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('else { const d = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.82, R * 0.82, 0.02, 28), mat); d.rotation.x = Math.PI / 2; g.add(d); for (let k = 0; k < 6; k++) { const sp = new THREE.Mesh(new THREE.BoxGeometry(R * 0.12, R * 0.62, 0.03), hub);',
    'else { const d = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.8, R * 0.8, 0.02, 28), RIM_DARK()); d.rotation.x = Math.PI / 2; g.add(d); const lip = new THREE.Mesh(new THREE.TorusGeometry(R * 0.8, R * 0.055, 8, 36), mat); lip.position.z = 0.02; g.add(lip); /* V310.267 : fond sombre + rebord chrome, les rayons se détachent */ for (let k = 0; k < 6; k++) { const sp = new THREE.Mesh(new THREE.BoxGeometry(R * 0.1, R * 0.66, 0.035), hub);')
rep('[[R * 0.95, R * 0.07], [R * 0.07, R * 0.95]].forEach(([sx, sy]) => { const sp = new THREE.Sprite(gm);',
    '[[R * 1.35, R * 0.06], [R * 0.06, R * 1.35]].forEach(([sx, sy]) => { const sp = new THREE.Sprite(gm);')
rep('sp.position.set(Math.cos(a) * R * 0.74, Math.sin(a) * R * 0.74, 0.05);', 'sp.position.set(Math.cos(a) * R * 0.8, Math.sin(a) * R * 0.8, 0.07);')
rep('function gTex() {', 'let RIM_D = null; function RIM_DARK() { return RIM_D || (RIM_D = new THREE.MeshPhongMaterial({ color: 0x23272d, shininess: 90, specular: 0x8a93a0 })); } /* V310.267 : fond de jante */\nfunction gTex() {')
rep('if (push || !H.length) { H.unshift([wp.x, wp.y, wp.z]);',
    'if (H.length && Math.hypot(wp.x - H[0][0], wp.y - H[0][1], wp.z - H[0][2]) > 6) H.length = 0; /* V310.267 : saut de la voiture = pas de ruban entre les deux endroits */ if (push || !H.length) { H.unshift([wp.x, wp.y, wp.z]);')
rep('f = 1 - i / (N - 1), w = 0.025 + 0.11 * f * f, k = i * 6;', 'f = 1 - i / (N - 1), w = 0.018 + 0.05 * f, k = i * 6; /* V310.267 : fin filet de néon (avant : large bande pâle qui ressemblait à la peinture de la route) */')
rep('c1.setHSL((0.83 + i * 0.01 + t * 0.05) % 1, 1, 0.5 + 0.35 * f * f).multiplyScalar(0.25 + 0.95 * f);', 'c1.setHSL((0.92 - i * 0.022 + 1) % 1, 1, 0.55).multiplyScalar(1.15 * f * f); /* V310.267 : rose → violet → cyan, s\'éteint vers la queue */')
# longueur fixe d'environ 4 m quelle que soit la vitesse (avant : ~9 m à 60 km/h, le ruban passait sous la caméra et s'étalait en grandes bandes au premier plan)
rep('car.updateMatrixWorld(); acc += dt; const push = acc > 0.028; if (push) acc = 0;', 'car.updateMatrixWorld(); acc += dt; let push = false; /* V310.267 : un point tous les 0,28 m */')
rep('if (push || !H.length) { H.unshift([wp.x, wp.y, wp.z]);', 'if (!H.length) R.a = null; push = !R.a || Math.hypot(wp.x - R.a[0], wp.z - R.a[2]) > 0.28; if (push) R.a = [wp.x, wp.y, wp.z]; if (push || !H.length) { H.unshift([wp.x, wp.y, wp.z]);')
open(dst, "w", encoding="utf-8").write(s); print("ok")
