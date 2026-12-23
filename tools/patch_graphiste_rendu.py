#!/usr/bin/env python3
# • Graphiste · Rendu [LG1 étalonnage · LG3 route détaillée · LG5 profondeur de l'air]
# Pose la couche de rendu tools/graphiste_rendu.js dans index.html, par-dessus le crochet de la neige (non modifié).
# 0 dessin en plus, 0 triangle en plus. Chaque lot se coupe par l'URL (?lg1=0 ?lg3=0 ?lg5=0, ?gfx=0 pour tout couper).
#
#   python3 tools/patch_graphiste_rendu.py index.html                → les trois lots actifs par défaut
#   python3 tools/patch_graphiste_rendu.py index.html lg3            → seul LG3 actif par défaut (les autres restent posés, coupés)
#   python3 tools/patch_graphiste_rendu.py index.html lg1 lg5        → LG1 et LG5 actifs par défaut
#   python3 tools/patch_graphiste_rendu.py index.html aucun          → tout posé, tout coupé (activable par ?lg1=1 ?lg3=1 ?lg5=1)
#
# Le script se relance sans risque : il remplace son bloc s'il est déjà posé.
import os, re, sys

if len(sys.argv) < 2:
    sys.exit(__doc__ or "usage : patch_graphiste_rendu.py index.html [lg1] [lg3] [lg5] [aucun]")
path = sys.argv[1]
lots = [a.lower() for a in sys.argv[2:]]
on = {k: 1 for k in ("lg1", "lg3", "lg5")} if not lots else {k: int(k in lots) for k in ("lg1", "lg3", "lg5")}

here = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(here, "graphiste_rendu.js"), encoding="utf-8").read().rstrip("\n")
dflt = "on: { lg1: 1, lg3: 1, lg5: 1 }"
assert dflt in js, "réglage par défaut introuvable dans graphiste_rendu.js"
js = js.replace(dflt, "on: { lg1: %d, lg3: %d, lg5: %d }" % (on["lg1"], on["lg3"], on["lg5"]))

s = open(path, encoding="utf-8").read()
B0, B1 = "/* GFX:debut */", "/* GFX:fin */"
block = B0 + "\n" + js + "\n" + B1 + "\n"

# 1) le bloc, juste après le crochet de la neige (même portée : scene, camera, nightK, FX)
if B0 in s and B1 in s:
    s = s[:s.index(B0)] + block + s[s.index(B1) + len(B1) + 1:]
    etat = "bloc remplacé"
else:
    anchor = 'console.warn("neige", e); } })();\n'
    assert s.count(anchor) == 1, "ancre du crochet de la neige introuvable (ou en double)"
    k = s.index(anchor) + len(anchor)
    s = s[:k] + block + s[k:]
    etat = "bloc posé"

# 2) l'appel par image, dans le tronc commun de renderFrame0x (avant le rendu, avec ou sans lueur)
call = "try { gfxTick(); } catch (e) {} "
if call not in s:
    anchor2 = "camShield(); /* V310.249b */ "
    assert s.count(anchor2) == 1, "ancre de renderFrame0x introuvable (ou en double)"
    s = s.replace(anchor2, anchor2 + call)
    etat += ", appel posé"

open(path, "w", encoding="utf-8").write(s)
print("graphiste_rendu : %s · par défaut LG1=%d LG3=%d LG5=%d · %d caractères ajoutés" % (etat, on["lg1"], on["lg3"], on["lg5"], len(block) + len(call)))
