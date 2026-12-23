#!/usr/bin/env python3
# V310.323.1 · Tours en relief (LR2 du • Graphiste) allumées par défaut sur téléphone aussi (décision du coordinateur, 23.12.2026 19h40) :
#   Thomas les a essayées par ?lr2tel=1, ce qu'il essaie doit être ce qui est publié. Témoins : ?lr2tel=0 (téléphone seulement), ?lr2=0 (partout).
# usage : python3 tools/patch_v310_323_lr2tel.py index.html   (rejouable)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
A, B = "(!tel || /[?&]lr2tel=1(&|$)/.test(q))", "(!tel || !/[?&]lr2tel=0(&|$)/.test(q))"
if B in s: print("lr2tel : déjà posé"); sys.exit(0)
assert s.count(A) == 1, s.count(A)
open(p, "w", encoding="utf-8").write(s.replace(A, B)); print("lr2tel : posé")
