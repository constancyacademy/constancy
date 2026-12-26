#!/usr/bin/env python3
# • Graphiste · LR2 fenêtres en relief [De vraies pièces en profondeur derrière les fenêtres de tous les immeubles et de toutes les tours, de jour comme de nuit]
# Pose le bloc tools/graphiste_lr2.js dans index.html. Actif par défaut sur ordinateur (WebGL2), coupé par défaut sur téléphone (?lr2tel=1 pour l'y allumer), ?lr2=0 coupe tout : rien n'est alors posé.
# 0 dessin, 0 triangle, 0 texture, 0 fichier en plus : tout se passe dans le shader des matériaux de fenêtres (winMats).
#
#   python3 tools/patch_graphiste_lr2.py index.html
#
# Deux points touchés, rien d'autre :
#   1. le bloc entre /* LR2:debut */ et /* LR2:fin */, après le bloc LR3 s'il est posé, sinon après LR1, sinon après LG6, sinon après le bloc du rendu, sinon après le crochet de la neige
#   2. l'appel try { lr2Tick(); } catch (e) {} dans renderFrame0x, juste après l'appel de LR1 (ou après camShield())
# Le script se relance sans risque : « déjà posé » si rien n'a changé, sinon il remplace son bloc.
import os, sys

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_lr2.py index.html")
path = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(here, "graphiste_lr2.js"), encoding="utf-8").read().rstrip("\n")
s = open(path, encoding="utf-8").read()
B0, B1 = "/* LR2:debut */", "/* LR2:fin */"
block = B0 + "\n" + js + "\n" + B1 + "\n"

call = "try { lr2Tick(); } catch (e) {} "
if B0 in s and B1 in s:
    if block in s and call.rstrip() in s:
        print("LR2 : déjà posé")
        sys.exit(0)
    s = s[:s.index(B0)] + block + s[s.index(B1) + len(B1) + 1:]
    etat = "bloc remplacé"
else:
    anchor = None
    for a in ("/* LR3:fin */\n", "/* LR1:fin */\n", "/* LG6:fin */\n", "/* GFX:fin */\n", 'console.warn("neige", e); } })();\n'):
        if s.count(a) == 1:
            anchor = a
            break
    assert anchor, "ancre introuvable (ou en double)"
    k = s.index(anchor) + len(anchor)
    s = s[:k] + block + s[k:]
    etat = "bloc posé"

if call.rstrip() not in s:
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
print("LR2 :", etat, "·", len(js), "caractères")
