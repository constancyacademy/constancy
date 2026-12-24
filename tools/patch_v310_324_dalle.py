#!/usr/bin/env python3
"""V310.324 · Bord de la dalle du Dino Resort : à côté de la rampe, la voiture roulait SOUS le talus qu'on voit, puis montait de 3 m d'un coup (vu le 24.12.2026 à 11h40)
Le sol suit maintenant le talus dessiné (10 m de haut sur 30 m de large) : on monte en pente douce.
Témoin : ?dalle=0 (et ?resort=0). À poser après patch_v310_324_resort.py. Usage : python3 tools/patch_v310_324_dalle.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "RES_TAL" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("/* position dans le passage de l'entrée [côté, distance au centre], ou null */", "const RES_TAL = RES_OK && !/[?&]dalle=0/.test(location.search); /* V310.324 : autour de la dalle, on roule sur le talus qu'on voit */\n/* position dans le passage de l'entrée [côté, distance au centre], ou null */")
rep("const rr = resRampH(x, z); if (rr != null) return Math.max(h, rr); }", "const rr = resRampH(x, z); if (rr != null) return Math.max(h, rr); if (RES_TAL && dr >= R[2] && dr < R[2] + 30 && RES.y != null) { const tl = RES.y + 0.02 - Math.max(0, dr - R[2] - 0.5) * 10 / 29.5; if (tl > h) return tl; } }")
open(f, "w", encoding="utf-8").write(s)
print("posé")
