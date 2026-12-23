#!/usr/bin/env python3
# V310.323 · • Producteur · Le coup de pouce revient après 4 s de poussée au même endroit (constat du • Testeur, 23.12.2026 19h05 : à pied vers le cratère, joueur bloqué plus de 20 s depuis patch_physique_murs.py)
#   Contre un mur, il ne part toujours pas tout de suite : 2 refus de 1,4 s, puis il part. Le témoin ?murs=0 reste celui de patch_physique_murs.py.
# usage : python3 tools/patch_producteur_murs_secours.py index.html   (après patch_physique_murs.py, rejouable)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "UNST.r = (UNST.r || 0) + 1" in s: print("déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a); s = s.replace(a, b)
rep("if (!push || moved > 0.02) { UNST.t = 0; return; }", "if (!push || moved > 0.02) { UNST.t = 0; UNST.r = 0; return; }")
rep("if (mursLibre(me)) return;", "UNST.r = (UNST.r || 0) + 1; if (UNST.r < 3 && mursLibre(me)) return; UNST.r = 0;")
open(p, "w", encoding="utf-8").write(s); print("posé")
