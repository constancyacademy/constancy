#!/usr/bin/env python3
# • Graphiste · Modèles 3D · LX4 veste holographique (g12) et baskets lumineuses (g15) en vrai volume
# À poser après LX2 (tools/patch_graphiste_lx2.py), dont elle reprend les reflets. Prix, textes et achats inchangés.
#   python3 tools/patch_graphiste_lx4.py index.html
# Aucun fichier à fournir. Témoin : ?lx4=0 remet les anciennes. Rejoué, le script ne change rien (« déjà posé »).
import os, sys
if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_lx4.py index.html")
p = sys.argv[1]
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "graphiste_lx4.js"), encoding="utf-8").read().rstrip("\n")
s = open(p, encoding="utf-8").read()
b0, b1 = "/* LX4:debut */\n", "/* LX4:fin */\n"
bloc = b0 + js + "\n" + b1
for besoin in ("function gadgetOnMe(id, h, tk, ctx) {", "LX2.shine = function () {"):
    assert s.count(besoin) == 1, "fonction attendue absente ou en double : " + besoin
if b0 in s or b1 in s:
    assert s.count(b0) == 1 and s.count(b1) == 1, "bloc LX4 en double ou incomplet"
    a, b = s.index(b0), s.index(b1) + len(b1)
    if s[a:b] == bloc:
        print("LX4 : déjà posé")
        sys.exit(0)
    s = s[:a] + bloc + s[b:]
    etat = "remplacé"
else:
    anc = "function shopApply(which) {"
    assert s.count(anc) == 1, "ancre shopApply introuvable ou en double"
    k = s.index(anc)
    assert s.index("LX2.shine = function () {") < k, "LX2 doit être posé avant"
    s = s[:k] + bloc + s[k:]
    etat = "posé"
open(p, "w", encoding="utf-8").write(s)
print("LX4 : " + etat)
