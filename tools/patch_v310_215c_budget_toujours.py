# V310.215c · budget de dessin, suite : les objets que le jeu dessine toujours (frustumCulled = false : objets instanciés des zones, nuages de points, cônes de lumière)
# étaient dessinés même à plusieurs kilomètres (351 appels à 60 s sur téléphone, mesure tests/budget_dessin.js) · pendant le budget (215b), ils sont cachés quand ils sont
# entièrement au-delà de la distance du budget (bord le plus proche de leur sphère englobante, calculée une fois sur toutes leurs instances) et réaffichés dès qu'on s'approche
# Aussi quand leur sphère est hors d'un champ de vision élargi (× 1,7, recalculé 2 fois par seconde) · jamais pour ce qui est accroché à la caméra, au joueur ou à sa voiture, ni pour un objet dont les instances bougent souvent (palmiers, végétation proche) · stat budget-caches-<n> (une fois)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "setInterval(budTick, 500);"
assert s.count(a) == 1
s = s.replace(a, """const BUDH = { list: [], t: 0, hid: new Set(), v: new WeakMap(), st: 0 };
function budHide() { try { const on = BUD.on && BUD.c; if (!on) { if (BUDH.hid.size) { BUDH.hid.forEach(o => { if (o.__budH && !o.visible) o.visible = true; o.__budH = 0; }); BUDH.hid.clear(); } return; }
    const now = performance.now(); if (now - BUDH.t > 10000) { BUDH.t = now; const L = []; scene.traverse(o => { if (o.frustumCulled === false && (o.isMesh || o.isPoints) && o.geometry) { let q = o, ok = true; while (q) { if (q === camera || q === carMesh || q === meMesh) { ok = false; break; } q = q.parent; } if (ok) L.push(o); } }); BUDH.list = L; }
    const sp = new THREE.Sphere(), v3 = new THREE.Vector3(), m4 = new THREE.Matrix4(); let n = 0; const wc = BUDH.wc || (BUDH.wc = new THREE.PerspectiveCamera()); wc.position.copy(camera.position); wc.quaternion.copy(camera.quaternion); wc.fov = Math.min(150, camera.fov * 1.7); wc.aspect = camera.aspect; wc.near = 0.1; wc.far = 1e5; wc.updateProjectionMatrix(); wc.updateMatrixWorld(); const wf = BUDH.wf || (BUDH.wf = new THREE.Frustum()); wf.setFromProjectionMatrix(m4.multiplyMatrices(wc.projectionMatrix, wc.matrixWorldInverse));
    for (const o of BUDH.list) { if (!o.parent) continue; const g = o.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); if (!g.boundingSphere) continue;
      let S = null; if (o.isInstancedMesh) { const ver = o.instanceMatrix.version, c = BUDH.v.get(o); if (c && c.ver === ver) S = c.s; else { if (c && c.n > 3) continue; const cnt = o.count; if (!cnt) continue; const ctr = new THREE.Vector3(); for (let i = 0; i < cnt; i++) { o.getMatrixAt(i, m4); ctr.add(v3.setFromMatrixPosition(m4)); } ctr.divideScalar(cnt); let r = 0; for (let i = 0; i < cnt; i++) { o.getMatrixAt(i, m4); r = Math.max(r, v3.setFromMatrixPosition(m4).distanceTo(ctr) + g.boundingSphere.radius * Math.max(1, m4.getMaxScaleOnAxis())); } S = new THREE.Sphere(ctr.applyMatrix4(o.matrixWorld), r * o.matrixWorld.getMaxScaleOnAxis()); BUDH.v.set(o, { ver, s: S, n: c ? c.n + 1 : 0 }); } }
      else S = sp.copy(g.boundingSphere).applyMatrix4(o.matrixWorld);
      const lim = S.radius < 8 ? BUD.s : BUD.l, far = S.center.distanceTo(BUD.c) - S.radius > lim || (S.radius < 400 && !wf.intersectsSphere(S)); /* hors d'un champ de vision élargi (× 1,7) : caché aussi */
      if (far && o.visible) { o.visible = false; o.__budH = 1; BUDH.hid.add(o); n++; } else if (!far && o.__budH) { if (!o.visible) o.visible = true; o.__budH = 0; BUDH.hid.delete(o); } }
    if (!BUDH.st && BUDH.hid.size) { BUDH.st = 1; stat("budget-caches-" + Math.min(200, BUDH.hid.size)); } } catch (e) {} }
setInterval(budHide, 500); /* V310.215c */
""" + a)
open(p, "w", encoding="utf-8").write(s); print("215c ok")
