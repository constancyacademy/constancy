#!/usr/bin/env python3
# • Graphiste · Modèles 3D · LX2 objets de la Boutique néon refaits, et leur pose (LX1)
# Lunettes, casquette, chaîne, drone, jantes chrome, jantes néon. Bonnet de Noël : pose seulement. Prix, textes et achats inchangés.
#   python3 tools/patch_graphiste_lx2.py index.html
# Aucun fichier à fournir. Témoin : ?lx2=0 remet les anciens objets. Rejoué, le script ne change rien (« déjà posé »).
import os, sys
if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_lx2.py index.html")
p = sys.argv[1]
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "graphiste_lx2.js"), encoding="utf-8").read().rstrip("\n")
s = open(p, encoding="utf-8").read()
b0, b1 = "/* LX2:debut */\n", "/* LX2:fin */\n"
bloc = b0 + js + "\n" + b1
for besoin in ("function gadgetOnMe(id, h, tk, ctx) {", "function gadgetOnCar(id, car, tk, ctx) {", "function makeDrone() {", "function nyHeadFix(h, obj) {", "function nyRestBone(h, bone) {", "function faceFrame(h) {", "function attachToHead(F, obj) {", "function carWheels(m) {", "function hatRadius(o) {"):
    assert s.count(besoin) == 1, "fonction attendue absente ou en double : " + besoin
if b0 in s or b1 in s:
    assert s.count(b0) == 1 and s.count(b1) == 1, "bloc LX2 en double ou incomplet"
    a, b = s.index(b0), s.index(b1) + len(b1)
    if s[a:b] == bloc:
        print("LX2 : déjà posé")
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
print("LX2 : " + etat)
