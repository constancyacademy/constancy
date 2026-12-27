#!/usr/bin/env python3
"""• Développeur · Multijoueur, 27.12.2026 · ENVERS1, tout le monde roule à droite, ponts et routes hors ville compris.
Thomas, 27.12 à 17h53 : Voitures qui roulent encore à l'envers.
Cause : en ville, les voitures roulent à droite. Sur les ponts (DK.cars) et les routes hors ville (RDX.cars), le côté était calculé à l'opposé : elles roulaient à gauche dans les deux sens, donc de face pour le joueur. La correction V310.8 des routes avait mis le mauvais signe, celle des ponts n'avait réglé que le sens du nez.
· Le côté change de signe aux deux endroits. Trajets, vitesses, nombre de voitures et modèles : inchangés.
· Au bout d'un pont, le demi-tour se fait toujours par la gauche (avant : une fois sur deux, la voiture pivotait à droite en glissant à gauche).
· Au bout d'une route hors ville, la voiture se retournait sur place en une image, en sautant d'une voie à l'autre. Elle fait maintenant un vrai demi-tour par la gauche, en 1,8 s.
?envers=0 pour revenir. Usage : python3 tools/patch_v310_325_envers.py index.html · rejouable, se pose sur 67f231a comme sur telephone-325."""
MARQUE = "const DROITE = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function updateDecks(dt) {", """/* V310.324 · ENVERS1 : on roule à droite partout, comme en ville. Droite du sens de marche (dx, dz) = (-dz, dx) · ?envers=0 */
const DROITE = /[?&]envers=0\\b/.test(location.search) ? -1 : 1;
function updateDecks(dt) {""")
rep("c.m.position.set(x + ox * c.lv, y + 0.12, z + oz * c.lv);", "c.m.position.set(x - ox * c.lv * DROITE, y + 0.12, z - oz * c.lv * DROITE);")
rep("while (dy > Math.PI) dy -= 2 * Math.PI; while (dy < -Math.PI) dy += 2 * Math.PI; c.yw += dy", "while (dy > Math.PI) dy -= 2 * Math.PI; while (dy < -Math.PI + (DROITE > 0 ? 0.05 : 0)) dy += 2 * Math.PI; c.yw += dy")
rep("side = -(c.Q.w / 4) * c.dir /* V310.8 : on roule à droite, comme en France (avant : à gauche, d'où les voitures « à l'envers ») */", "side = (c.Q.w / 4) * c.dir * DROITE")

# bout d'une route hors ville : demi-tour en 1,8 s au lieu d'un retournement sur place en une image
rep("c.u += c.dir * c.sp * dt / 4; if (c.u > n) { c.u = n; c.dir = -1; } if (c.u < 0) { c.u = 0; c.dir = 1; }",
    "c.dm = Math.max(0, (c.dm || 0) - dt / 1.8); c.u += c.dir * c.sp * (c.dm > 0 ? 0.4 : 1) * dt / 4; if (c.u > n) { c.u = n; c.dir = -1; c.dm = DROITE > 0 ? 1 : 0; } if (c.u < 0) { c.u = 0; c.dir = 1; c.dm = DROITE > 0 ? 1 : 0; } const dmt = c.dm > 0 ? c.dm * c.dm * (3 - 2 * c.dm) : 0;")
rep("side = (c.Q.w / 4) * c.dir * DROITE", "side = (c.Q.w / 4) * c.dir * DROITE * (1 - 2 * dmt)")
rep("Math.atan2(tx, tz) + (c.dir < 0 ? Math.PI : 0), 0, \"YXZ\"); } if (typeof spinWheels", "Math.atan2(tx, tz) + (c.dir < 0 ? Math.PI : 0) - Math.PI * dmt, 0, \"YXZ\"); } if (typeof spinWheels")

open(f, "w", encoding="utf-8").write(s)
print("envers posé")
