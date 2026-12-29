#!/usr/bin/env python3
"""V310.325 · Rend au convoyage de la Constancy City sa ligne d'avant la V310.324 (28.12.2026), pour que CONVOI1 (patch_v310_325_convoi.py) pose sa vraie scène. À passer avant lui.
Usage : python3 tools/patch_v310_325_convoyage_retour.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
a = r"const CV = { off: !/[?&](convoyage=1|mission=convoyage)\b/.test(location.search) /* V310.324 : mis de côté jusqu'à sa vraie scène (CONVOI1) */, force:"
b = r"const CV = { off: /[?&]convoyage=0\b/.test(location.search), force:"
if a not in s:
    assert "const CV = {" in s
    print("déjà posé"); sys.exit(0)
open(f, "w", encoding="utf-8").write(s.replace(a, b))
print("posé")
