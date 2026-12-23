#!/usr/bin/env python3
# • Graphiste · LR3 passants réalistes [De vraies personnes à la place des corps actuels, et des silhouettes réalistes au loin en 1 seul dessin]
# Pose le bloc tools/graphiste_lr3.js dans index.html. Actif par défaut sur ordinateur, ?lr3=0 pour le couper.
# Moins de dessins qu'avant : un passant du jeu coûte 4 à 7 dessins, un passant réaliste 1, et toutes les silhouettes lointaines tiennent en 1 dessin.
#
#   python3 tools/patch_graphiste_lr3.py index.html
#
# Deux points touchés, rien d'autre :
#   1. le bloc entre /* LR3:debut */ et /* LR3:fin */, après le bloc LR1 s'il est posé, sinon après LG6, sinon après le bloc du rendu, sinon après le crochet de la neige
#   2. l'appel try { lr3Tick(); } catch (e) {} dans renderFrame0x, juste après camShield() (ou après l'appel de LR1)
# Fichiers à fournir avec la version : assets/lr3/ (11 modèles .glb et lointains.webp), chargés un par un après l'entrée en jeu.
# Le script se relance sans risque : il remplace son bloc s'il est déjà posé.
import os, sys

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_lr3.py index.html")
path = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(here, "graphiste_lr3.js"), encoding="utf-8").read().rstrip("\n")
s = open(path, encoding="utf-8").read()
B0, B1 = "/* LR3:debut */", "/* LR3:fin */"
block = B0 + "\n" + js + "\n" + B1 + "\n"

if B0 in s and B1 in s:
    s = s[:s.index(B0)] + block + s[s.index(B1) + len(B1) + 1:]
    etat = "bloc remplacé"
else:
    anchor = None
    for a in ("/* LR1:fin */\n", "/* LG6:fin */\n", "/* GFX:fin */\n", 'console.warn("neige", e); } })();\n'):
        if s.count(a) == 1:
            anchor = a
            break
    assert anchor, "ancre introuvable (ou en double)"
    k = s.index(anchor) + len(anchor)
    s = s[:k] + block + s[k:]
    etat = "bloc posé"

call = "try { lr3Tick(); } catch (e) {} "
if call not in s:
    anchor = None
    for a in ("try { lr1Tick(); } catch (e) {}", "camShield(); /* V310.249b */"):
        if s.count(a) == 1:
            anchor = a
            break
    assert anchor, "ancre de renderFrame0x introuvable (ou en double)"
    k = s.index(anchor) + len(anchor)
    s = s[:k] + " " + call.rstrip() + s[k:]
    etat += ", appel posé"
open(path, "w", encoding="utf-8").write(s)
print("LR3 :", etat, "·", len(js), "caractères")
