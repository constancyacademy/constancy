#!/usr/bin/env python3
# V310.323 · • Producteur · La ligne de mesure ?fps=1 dit si le relief des immeubles (LR2) était allumé : « r » après le numéro (iph323r). Demande du coordinateur du 23.12.2026 18h16.
# usage : python3 tools/patch_producteur_mesure_lr2.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if '(typeof LR2 !== "undefined" && LR2.on ? "r" : "")' in s: print("déjà posé"); sys.exit(0)
a = 'return d + String(GAME_V).replace(/^\\d+\\./, "").replace(/[^0-9]+/g, "");'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, a[:-1] + ' + (typeof LR2 !== "undefined" && LR2.on ? "r" : "");')
open(p, "w", encoding="utf-8").write(s); print("posé")
