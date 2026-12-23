#!/usr/bin/env python3
# • Graphiste · LG6 façades vivantes [Avenue du départ : stores en relief et enseignes néon]
# Pose le bloc tools/graphiste_lg6.js dans index.html. ACCEPTÉ PAR THOMAS LE 23.12.2026 À 10h04 : actif par défaut sur ordinateur, ?lg6=0 pour le couper.
# Coupé (ou sur téléphone), rien n'est chargé, rien n'est créé, rien n'est parcouru (un test par image, rien d'autre).
#
#   python3 tools/patch_graphiste_lg6.py index.html
#
# Deux points touchés, rien d'autre :
#   1. le bloc entre /* LG6:debut */ et /* LG6:fin */, après le bloc du rendu s'il est posé, sinon après le crochet de la neige
#   2. l'appel try { lg6Tick(); } catch (e) {} dans renderFrame0x, juste après camShield()
# Fichiers à fournir avec la version, dans assets/3d/ : lg6_store.glb, lg6_neon_flamant.glb, lg6_neon_palmier.glb, lg6_neon_glace.glb (copies dans tools/graphiste_lg6/).
# Le script se relance sans risque : il remplace son bloc s'il est déjà posé.
import os, sys

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_lg6.py index.html")
path = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(here, "graphiste_lg6.js"), encoding="utf-8").read().rstrip("\n")
s = open(path, encoding="utf-8").read()
B0, B1 = "/* LG6:debut */", "/* LG6:fin */"
block = B0 + "\n" + js + "\n" + B1 + "\n"

if B0 in s and B1 in s:
    s = s[:s.index(B0)] + block + s[s.index(B1) + len(B1) + 1:]
    etat = "bloc remplacé"
else:
    gfx = "/* GFX:fin */\n"
    anchor = gfx if s.count(gfx) == 1 else 'console.warn("neige", e); } })();\n'
    assert s.count(anchor) == 1, "ancre introuvable (ou en double) : " + anchor.strip()
    k = s.index(anchor) + len(anchor)
    s = s[:k] + block + s[k:]
    etat = "bloc posé"

call = "try { lg6Tick(); } catch (e) {} "
if call not in s:
    a = "camShield(); /* V310.249b */"
    assert s.count(a) == 1, "ancre de renderFrame0x introuvable (ou en double)"
    k = s.index(a) + len(a)
    s = s[:k] + " " + call.rstrip() + s[k:]
    etat += ", appel posé"
open(path, "w", encoding="utf-8").write(s)
print("LG6 :", etat, "·", len(js), "caractères")
