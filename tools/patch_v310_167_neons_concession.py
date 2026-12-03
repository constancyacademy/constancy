# V310.167 · tâche 9b de l'expert jeu (MODIFICATION 19/11, R116 : « néons de la concession qui tournent et bougent ») :
# les anneaux néon orange des socles de la Concession pulsent doucement, et un éclat de lumière fait le tour de chaque socle (rotation continue)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep("if (!star) { addGeo(metal, new THREE.CylinderGeometry(3.3, 3.4, 0.3, 32), x, 0.6, z); addGeo(ringM, new THREE.TorusGeometry(3.32, 0.06, 6, 40), x, 0.76, z, 0, 1, 1, 1, Math.PI / 2); }",
    "if (!star) { addGeo(metal, new THREE.CylinderGeometry(3.3, 3.4, 0.3, 32), x, 0.6, z); addGeo(ringM, new THREE.TorusGeometry(3.32, 0.06, 6, 40), x, 0.76, z, 0, 1, 1, 1, Math.PI / 2); /* V310.167 : un éclat qui fait le tour du socle */ SHOWROOM_C.ringM = ringM; const ch = new THREE.Mesh(SHOWROOM_C.chG || (SHOWROOM_C.chG = new THREE.TorusGeometry(3.32, 0.1, 6, 14, Math.PI / 3)), SHOWROOM_C.chM || (SHOWROOM_C.chM = new THREE.MeshBasicMaterial({ color: 0xfff0c8 }))); ch.rotation.x = Math.PI / 2; ch.position.set(x, 0.77, z); scene.add(ch); (SHOWROOM_C.chase = SHOWROOM_C.chase || []).push(ch); }")
rep("  if (SHOWROOM_C.doors) { const o = G.onFoot ? G.me : null, open = o && Math.abs(o.x - SHOWROOM_C.cx) < 5 && Math.abs(o.z - SHOWROOM_C.fz) < 6.5;",
    "  if (SHOWROOM_C.chase) { const t = performance.now() / 1000; SHOWROOM_C.chase.forEach((c, i) => { c.rotation.z = t * 1.7 + i * 1.3; }); if (SHOWROOM_C.ringM) { const k = 0.72 + 0.28 * Math.sin(t * 2.6); SHOWROOM_C.ringM.color.setRGB(k, 0.62 * k, 0.1 * k); } } /* V310.167 : néons qui tournent et pulsent */\n  if (SHOWROOM_C.doors) { const o = G.onFoot ? G.me : null, open = o && Math.abs(o.x - SHOWROOM_C.cx) < 5 && Math.abs(o.z - SHOWROOM_C.fz) < 6.5;")
open(p, "w", encoding="utf-8").write(s); print("OK néons concession", p)
