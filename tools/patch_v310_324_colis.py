#!/usr/bin/env python3
"""• Développeur, 26.12.2026 · Refus du • Testeur sur 9b2999c : vu du siège, le colis porté sur le toit pendait devant le pare-brise (Minuit, Éclipse).
Le colis du toit ne se voit plus de l'intérieur, comme avant les habitacles. Celui posé sur le siège passager reste visible.
Usage : python3 tools/patch_v310_324_colis.py index.html (après patch_producteur_habitacles.py) · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "surToit" in s:
    print("déjà posé"); sys.exit(0)
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
r("let x, y, z, k = T.sz / S.m;\n", "let x, y, z, k = T.sz / S.m, surToit = false;\n")
r('else if (T.at === "roof") { k =', 'else if (T.at === "roof") { surToit = true; k =')
r("if (room < 0.3 || !f.see) { k =", "if (room < 0.3 || !f.see) { surToit = true; k =")
r('K.mode = "car"; me.visible = true; }\n/* le colis penche', 'K.mode = "car"; me.visible = !(surToit && HAB.id); /* sur le toit, il ne se voit pas du siège */ }\n/* le colis penche')
open(f, "w", encoding="utf-8").write(s); print("posé")
