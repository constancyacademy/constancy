# V310.162 · le volcan plus gros et plus reculé (Thomas 2/12 16h14 : « le volcan, plus gros et plus loin »)
# Île-volcan ×1,8 (230 → 414 m), cherchée à partir de 950 m de la place au lieu de 650 m, en eau libre sur 245 m autour (filet : l'ancien emplacement, ×1,25) ; l'éruption suit la nouvelle hauteur
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
OLD = """for (let d = 650; d <= 1500 && !best; d += 85) for (let k = 0; k < 24 && !best; k++) { const a = k / 24 * 6.28, x = jx + Math.cos(a) * d, z = jz + Math.sin(a) * d; let w = true; for (let j = 0; j < 8 && w; j++) { const b = j / 8 * 6.28; if (!isWater(x + Math.cos(b) * 130, z + Math.sin(b) * 130)) w = false; } if (w && isWater(x, z)) best = [x, z]; }"""
NEW = """for (let d = 950; d <= 1900 && !best; d += 85) for (let k = 0; k < 24 && !best; k++) { const a = k / 24 * 6.28, x = jx + Math.cos(a) * d, z = jz + Math.sin(a) * d; let w = true; for (let j = 0; j < 12 && w; j++) { const b = j / 12 * 6.28; if (!isWater(x + Math.cos(b) * 245, z + Math.sin(b) * 245)) w = false; } if (w && isWater(x, z)) best = [x, z]; } /* V310.162 : plus loin, en haute mer */
    let VS = 1.8; if (!best) { VS = 1.25; """ + OLD + """ } /* filet : l'ancien emplacement si la haute mer manque */"""
rep(OLD, NEW)
rep("""tripoIM("volcano3", [{ x, y: -9, z, ry: 0.7 }]); const top = 230 * 0.646 - 9,""",
    """tripoIM("volcano3", [{ x, y: -16, z, ry: 0.7, s: VS }]); const top = 230 * 0.646 * VS - 16,""")
rep("""sp.position.set(x, top - 34, z); sp.scale.set(90, 90, 1); scene.add(sp); SAVANE.volc = { x, z, sp };""",
    """sp.position.set(x, top - 34 * VS, z); sp.scale.set(90 * VS, 90 * VS, 1); scene.add(sp); SAVANE.volc = { x, z, sp, top, VS };""")
rep("""const top = 230 * 0.646 - 9, grp = new THREE.Group(); grp.name = "eruption";""",
    """const top = v.top || (230 * 0.646 - 9), grp = new THREE.Group(); grp.name = "eruption";""")
rep("""Math.hypot(SAVANE.volc.x - me.x, SAVANE.volc.z - me.z) < 420)""", """Math.hypot(SAVANE.volc.x - me.x, SAVANE.volc.z - me.z) < 650)""")
open(p, 'w').write(s); print('OK volcan', p)
