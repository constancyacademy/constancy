# V310.309.5 · 60 i/s sans changement visuel (refus 309.4 : profil iMac = rendu 20 ms + logique 13 ms par image, la taille de l'image ne change rien → coût par dessin)
#   1) décor fixe sur ordinateur : les lots d'un même matériau sont fusionnés par 2 000 morceaux au lieu de 400 (mesuré : 27 dessins pour le seul matériau uni principal du centre, coupés par la limite de 400)
#      même géométrie, mêmes matériaux · si une fusion échoue, retour aux paquets de 400
#   2) passants hors champ (cachés par le tri de l'image précédente) : leur squelette n'est plus recalculé (syncAllRigs = 2,9 ms par image sur l'iMac)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('''    for (let i = 0; i < list.length; i += 400) {
      unifyGeos(list.slice(i, i + 400), mat); const merged = THREE.BufferGeometryUtils.mergeBufferGeometries(list.slice(i, i + 400)); for (let k = i; k < Math.min(list.length, i + 400); k++) list[k] = null;''',
'''    const FB = TOUCH_DEV() || mat.transparent || /[?&]fb400=1/.test(location.search) ? 400 : 2000; /* V310.309.5 */
    for (let i = 0; i < list.length; i += FB) {
      if (FB > 400 && list.length - i > 400) { const sl = list.slice(i, i + FB); let big = null; try { unifyGeos(sl, mat); big = THREE.BufferGeometryUtils.mergeBufferGeometries(sl); } catch (e) { big = null; } if (big) { for (let k = i; k < Math.min(list.length, i + FB); k++) list[k] = null; big.computeBoundingSphere(); packNormals(big); freeOnUpload(big, null, mat); const me = new THREE.Mesh(big, mat); scene.add(me); CHUNKS.push(me); continue; }
        for (let j = i; j < Math.min(list.length, i + FB); j += 400) { const s2 = list.slice(j, Math.min(j + 400, i + FB)); unifyGeos(s2, mat); const m2 = THREE.BufferGeometryUtils.mergeBufferGeometries(s2); for (let k = j; k < Math.min(list.length, j + 400, i + FB); k++) list[k] = null; if (m2) { m2.computeBoundingSphere(); packNormals(m2); freeOnUpload(m2, null, mat); const me = new THREE.Mesh(m2, mat); scene.add(me); CHUNKS.push(me); } } continue; }
      unifyGeos(list.slice(i, i + FB), mat); const merged = THREE.BufferGeometryUtils.mergeBufferGeometries(list.slice(i, i + FB)); for (let k = i; k < Math.min(list.length, i + FB); k++) list[k] = null;''')
rep('if ((!hi && d > far) || !OFFH.F.intersectsSphere(OFFH.S)) { o.visible = false; OFFH.hid.push(o); } } OFFH.n = OFFH.hid.length; }',
    'if ((!hi && d > far) || !OFFH.F.intersectsSphere(OFFH.S)) { o.visible = false; o.__offF = OFFH.fr; OFFH.hid.push(o); } } OFFH.n = OFFH.hid.length; window.__offFr = OFFH.fr; }')
rep('function offHide() { OFFH.hid.length = 0;', 'function offHide() { OFFH.fr = (OFFH.fr || 0) + 1; OFFH.hid.length = 0;')
rep('const g = HQ.rigged[i]; if (g.visible && g.parent &&', 'const g = HQ.rigged[i]; if (window.__offFr && g !== meMesh) { let t = g; while (t.parent && !t.parent.isScene) t = t.parent; if (t.__offF === window.__offFr && t !== meMesh && t !== carMesh) continue; } /* V310.309.5 : hors champ à l\\u2019image précédente */ if (g.visible && g.parent &&')
# contrôle de test (window.__offChk) : distingue caché hors champ / caché au-delà du brouillard (invisible lui aussi)
rep('o.visible = true; o.updateMatrixWorld(true); B.setFromObject(o); o.visible = false; if (!B.isEmpty() && OFFH.F.intersectsBox(B)) {', 'o.visible = true; o.updateMatrixWorld(true); B.setFromObject(o); o.visible = false; const cpk = camera.position, dk = B.isEmpty() ? 0 : B.distanceToPoint(cpk); if (!B.isEmpty() && OFFH.F.intersectsBox(B) && (cpk.y > 60 || dk < fogCullFar() * 1.06 + 20)) {')
rep('const GAME_V = "310.309.4";', 'const GAME_V = "310.309.5";')
open(p, "w", encoding="utf-8").write(s); print("ok")
