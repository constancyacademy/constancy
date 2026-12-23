#!/usr/bin/env python3
# • Graphiste · LR1 vitrines en relief [Bandes de boutiques au pied des immeubles : vitre en retrait, pièce en volume, objets détachés du fond, personnes qui marchent]
# Pose le bloc tools/graphiste_lr1.js dans index.html. Actif par défaut sur ordinateur (WebGL2), ?lr1=0 pour le couper.
# 0 dessin en plus, 0 triangle en plus : seuls les shaders de DM.shopRow et DM.shopRow2 changent, après le chargement de 5 textures (assets/lr1/, 313 Ko, après l'entrée en jeu).
#
#   python3 tools/patch_graphiste_lr1.py index.html
#
# Deux points touchés, rien d'autre :
#   1. le bloc entre /* LR1:debut */ et /* LR1:fin */, après le bloc LG6 s'il est posé, sinon après le bloc du rendu, sinon après le crochet de la neige
#   2. l'appel try { lr1Tick(); } catch (e) {} dans renderFrame0x, juste après camShield()
# Fichiers à fournir avec la version : assets/lr1/vitrine1_relief.webp, vitrine1_fond.jpg, vitrine2_relief.webp, vitrine2_fond.jpg, passants.webp.
# Le script se relance sans risque : il remplace son bloc s'il est déjà posé.
import os, sys

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_lr1.py index.html")
path = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(here, "graphiste_lr1.js"), encoding="utf-8").read().rstrip("\n")
s = open(path, encoding="utf-8").read()
B0, B1 = "/* LR1:debut */", "/* LR1:fin */"
block = B0 + "\n" + js + "\n" + B1 + "\n"

if B0 in s and B1 in s:
    s = s[:s.index(B0)] + block + s[s.index(B1) + len(B1) + 1:]
    etat = "bloc remplacé"
else:
    anchor = None
    for a in ("/* LG6:fin */\n", "/* GFX:fin */\n", 'console.warn("neige", e); } })();\n'):
        if s.count(a) == 1:
            anchor = a
            break
    assert anchor, "ancre introuvable (ou en double)"
    k = s.index(anchor) + len(anchor)
    s = s[:k] + block + s[k:]
    etat = "bloc posé"

call = "try { lr1Tick(); } catch (e) {} "
if call not in s:
    a = "camShield(); /* V310.249b */"
    assert s.count(a) == 1, "ancre de renderFrame0x introuvable (ou en double)"
    k = s.index(a) + len(a)
    s = s[:k] + " " + call.rstrip() + s[k:]
    etat += ", appel posé"
open(path, "w", encoding="utf-8").write(s)
print("LR1 :", etat, "·", len(js), "caractères")
