#!/usr/bin/env python3
"""• Développeur · Multijoueur, 27.12.2026 · ENVERS1, suite : un vrai demi-tour au bout des routes hors ville.
Avant : au bout d'une route, la voiture se retournait sur place en une image et sautait d'une voie à l'autre (jusqu'à 6 m), une façon de plus de la voir « à l'envers ».
· Elle fait maintenant demi-tour par la gauche, en 1,8 s, en ralentissant. Trajets, vitesses et nombre de voitures inchangés.
?envers=0 pour revenir. Usage : python3 tools/patch_v310_325_demitour.py index.html · rejouable, après patch_v310_324_envers.py ou patch_v310_325_envers.py."""
MARQUE = "c.dm = Math.max(0,"
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("c.u += c.dir * c.sp * dt / 4; if (c.u > n) { c.u = n; c.dir = -1; } if (c.u < 0) { c.u = 0; c.dir = 1; }",
    "/* V310.325 : demi-tour en 1,8 s */ c.dm = Math.max(0, (c.dm || 0) - dt / 1.8); c.u += c.dir * c.sp * (c.dm > 0 ? 0.4 : 1) * dt / 4; if (c.u > n) { c.u = n; c.dir = -1; c.dm = DROITE > 0 ? 1 : 0; } if (c.u < 0) { c.u = 0; c.dir = 1; c.dm = DROITE > 0 ? 1 : 0; } const dmt = c.dm > 0 ? c.dm * c.dm * (3 - 2 * c.dm) : 0;")
rep("side = (c.Q.w / 4) * c.dir * DROITE", "side = (c.Q.w / 4) * c.dir * DROITE * (1 - 2 * dmt)")
rep("Math.atan2(tx, tz) + (c.dir < 0 ? Math.PI : 0), 0, \"YXZ\"); } if (typeof spinWheels", "Math.atan2(tx, tz) + (c.dir < 0 ? Math.PI : 0) - Math.PI * dmt, 0, \"YXZ\"); } if (typeof spinWheels")

open(f, "w", encoding="utf-8").write(s)
print("demitour posé")
