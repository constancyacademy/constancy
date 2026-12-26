#!/usr/bin/env python3
# • Graphiste · Modèles 3D · PN1 Père Noël dans le ciel [Traîneau, 5 rennes, banderole « CONSTANCY »]
# Du 1er au 25 décembre, ordinateur et téléphone, 1 dessin pendant le passage, 0 le reste du temps. ?pn1=0 coupe tout, ?pn1=1 le fait voler tout de suite.
#
#   python3 tools/patch_graphiste_pn1.py index.html
#
# Fichier à fournir avec la version : assets/3d/pn1_pere_noel.glb (chargé après l'entrée en jeu).
# Deux points touchés : le bloc PN1 après /* LG6:fin */ (sinon /* GFX:fin */) et l'appel pn1Tick(dt) juste après updateBanner(dt). Rejoué : « déjà posé ».
import os, sys

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_pn1.py index.html")
path, here = sys.argv[1], os.path.dirname(os.path.abspath(__file__))
s = s0 = open(path, encoding="utf-8").read()
b0, b1 = "/* PN1:debut */", "/* PN1:fin */"
bloc = b0 + "\n" + open(os.path.join(here, "graphiste_pn1.js"), encoding="utf-8").read().rstrip("\n") + "\n" + b1 + "\n"
if b0 in s:
    assert s.count(b0) == 1 and s.count(b1) == 1, "bloc PN1 en double ou incomplet"
    a, b = s.index(b0), s.index(b1) + len(b1) + 1
    e1 = "déjà posé" if s[a:b] == bloc else "remplacé"
    s = s[:a] + bloc + s[b:]
else:
    anc = next((x for x in ("/* LG6:fin */\n", "/* GFX:fin */\n") if s.count(x) == 1), None)
    assert anc, "ancre du bloc PN1 introuvable"
    k = s.index(anc) + len(anc)
    s, e1 = s[:k] + bloc + s[k:], "posé"
appel, a = " pn1Tick(dt);", "updateBanner(dt);"
if a + appel in s:
    assert s.count("pn1Tick(dt);") == 1, "appel pn1Tick en double"
    e2 = "déjà posé"
else:
    assert s.count(a) == 1, "ancre updateBanner(dt); introuvable (ou en double)"
    s, e2 = s.replace(a, a + appel), "posé"
if s != s0:
    open(path, "w", encoding="utf-8").write(s)
f = os.path.join(os.path.dirname(os.path.abspath(path)), "assets/3d/pn1_pere_noel.glb")
print("PN1 : bloc %s · appel %s · %s" % (e1, e2, "%d Ko" % round(os.path.getsize(f) / 1024) if os.path.isfile(f) else "FICHIER MANQUANT : assets/3d/pn1_pere_noel.glb"))
