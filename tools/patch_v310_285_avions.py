# V310.285 · liste D de Thomas (« tous les avions pilotables ») : les 3 avions de tourisme posés au bord de l'Aérodrome du Mont deviennent pilotables (même avion que ceux de la piste, mêmes couleurs)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)
rep('''const m = modelInstance("plane_small", { paint: [0xd9332a, 0x2f6fb5, 0xf2c230][k] }); if (!m) return; m.position.set(x, Math.min(PAD.h, GH(x, z)), z); m.rotation.y = Math.PI / 2 + ry; scene.add(m); (window.PLANE_OBST = window.PLANE_OBST || []).push([x, z, 7]); });''',
    '''const col = [0xd9332a, 0x2f6fb5, 0xf2c230][k], mesh = makeRide("avion"); let done = false; mesh.traverse(o => { if (!done && o.isMesh && /white|lightblue|body|paint|main/i.test(o.material.name || "")) { o.material = o.material.clone(); o.material.color.setHex(col); done = true; } }); const y = Math.min(PAD.h, GH(x, z)), h = ry + Math.PI; mesh.position.set(x, y, z); mesh.rotation.y = h; scene.add(mesh); rentals.push({ kind: "avion", mesh, x, z, h, plane: true }); (window.PLANE_OBST = window.PLANE_OBST || []).push([x, z, 7]); }); /* V310.285 : pilotables (liste D de Thomas) */''')
open(dst, "w", encoding="utf-8").write(s)
print("ok avions")
