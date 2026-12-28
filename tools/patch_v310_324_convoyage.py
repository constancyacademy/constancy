#!/usr/bin/env python3
"""V310.324 · Le convoyage de la Constancy City (PR11) mis de côté (28.12.2026)
Demande du coordinateur, d'après Thomas, 27.12.2026 : « j'avais la vieille voiture au début et, d'un coup, j'ai eu la Constancy City en conduisant ».
La 2e commande du Jour 1 redevient la livraison ordinaire, exactement comme avec ?convoyage=0. Le code reste en place : La mission revient avec sa vraie scène dans la V310.325 (CONVOI1).
Rouvrir pour un essai : ?convoyage=1 ou ?mission=convoyage. Usage : python3 tools/patch_v310_324_convoyage.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
a = r"const CV = { off: /[?&]convoyage=0\b/.test(location.search), force:"
b = r"const CV = { off: !/[?&](convoyage=1|mission=convoyage)\b/.test(location.search) /* V310.324 : mis de côté jusqu'à sa vraie scène (CONVOI1) */, force:"
if b in s:
    print("déjà posé"); sys.exit(0)
assert s.count(a) == 1, s.count(a)
open(f, "w", encoding="utf-8").write(s.replace(a, b))
print("posé : convoyage coupé par défaut")
