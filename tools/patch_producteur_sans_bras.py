#!/usr/bin/env python3
"""• Producteur, 23.12.2026 · Thomas 17h15 : plus de bras ni de mains dans les vues du siège, à l'identique dans tous les véhicules.
Usage : python3 tools/patch_producteur_sans_bras.py index.html (après patch_producteur_interieurs.py) · rejouable · ?bras=1 les remet pour comparer."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "VIN.bras" in s:
    print("déjà posé"); sys.exit(0)
R = [
    ("const VIN = { on: !/[?&]interieurs=0/.test(location.search), ",
     "const VIN = { on: !/[?&]interieurs=0/.test(location.search), bras: /[?&]bras=1/.test(location.search) /* Thomas 23.12 17h15 : ni bras ni mains dans les vues du siège */, "),
    ("    hand: (x, y, z, sd, glove, sleeve, ex, ey, ez) => { ",
     "    hand: (x, y, z, sd, glove, sleeve, ex, ey, ez) => { if (!VIN.bras) return; "),
    ("A.visible = k1 > 0 && k2 < 1;", "A.visible = VIN.bras && k1 > 0 && k2 < 1;"),
]
for a, b in R:
    assert s.count(a) == 1, (s.count(a), a[:60])
    s = s.replace(a, b)
open(f, "w", encoding="utf-8").write(s)
print("posé : 3 endroits")
