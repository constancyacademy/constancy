#!/usr/bin/env python3
"""V310.324 · Un des 10 gardes du Constancy Rex se tenait au milieu de l'allée neuve qui mène au Dino Resort et arrêtait la voiture (• Testeur, 24.12.2026 13h47)
Il glisse le long de l'enclos jusqu'à être hors de l'allée. Les 9 autres ne bougent pas, toujours 10 gardes.
À poser après patch_parc_amenagement.py. Témoin : ?amenage=0 (sans allée, garde d'origine). Usage : python3 tools/patch_v310_324_garde.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "gardeAng(" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("function pkaAl(x, z) {", "/* angle le plus proche où un garde de l'enclos (rayon R) se tient à plus de 1,5 m d'une allée */\nfunction gardeAng(a, cx, cz, R) { if (!PKA.on) return a; for (let n = 0; n < 60; n++) { const b = a + (n % 2 ? 1 : -1) * Math.ceil(n / 2) * 0.02; if (pkaAl(cx + Math.cos(b) * R, cz + Math.sin(b) * R) > 1.5) return b; } return a; }\nfunction pkaAl(x, z) {")
rep("for (let k = 0; k < 10; k++) { const a = (k + 0.25) / 10 * Math.PI * 2, x = cx + Math.cos(a) * (R + 6)", "for (let k = 0; k < 10; k++) { const a = gardeAng((k + 0.25) / 10 * Math.PI * 2, cx, cz, R + 6), x = cx + Math.cos(a) * (R + 6)")
open(f, "w", encoding="utf-8").write(s)
print("posé")
