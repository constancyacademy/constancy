#!/usr/bin/env python3
# • Graphiste · Modèles 3D · LX6 coverings holographique et Miami (g05, g06), aileron (g22), fumée de pneus (g09)
# Prix, couleurs, textes et achats inchangés.
#   python3 tools/patch_graphiste_lx6.py index.html
# Aucun fichier à fournir. Témoin : ?lx6=0 remet les anciens. Rejoué, le script ne change rien (« déjà posé »).
import os, sys
if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_lx6.py index.html")
p = sys.argv[1]
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "graphiste_lx6.js"), encoding="utf-8").read().rstrip("\n")
s = open(p, encoding="utf-8").read()
b0, b1 = "/* LX6:debut */\n", "/* LX6:fin */\n"
bloc = b0 + js + "\n" + b1
for besoin in ("function gadgetOnCar(id, car, tk, ctx) {", "function wrapMaterial(src, geo, kind) {", "function bodyMesh(m) {", "function carBox(m) {"):
    assert s.count(besoin) == 1, "fonction attendue absente ou en double : " + besoin
if b0 in s or b1 in s:
    assert s.count(b0) == 1 and s.count(b1) == 1, "bloc LX6 en double ou incomplet"
    a, b = s.index(b0), s.index(b1) + len(b1)
    if s[a:b] == bloc:
        print("LX6 : déjà posé")
        sys.exit(0)
    s = s[:a] + bloc + s[b:]
    etat = "remplacé"
else:
    anc = "function shopApply(which) {"
    assert s.count(anc) == 1, "ancre shopApply introuvable ou en double"
    k = s.index(anc)
    s = s[:k] + bloc + s[k:]
    etat = "posé"
open(p, "w", encoding="utf-8").write(s)
print("LX6 : " + etat)
