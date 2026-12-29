#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Une ligne courte modèle + images par seconde, Android seulement (demande du 27.12 à 16h48).
mod-tel-f39-m40-sm-s721b : f = moyenne, m = médiane, puis le modèle donné par le téléphone. Envoyée une fois, avec la mesure de 60 s, comme mat-. La page de confidentialité cite déjà le modèle et la fluidité.
?modele=0 pour revenir. Usage : python3 tools/patch_v310_325_modele.py index.html · rejouable."""
MARQUE = "function modLigne("
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function fpsDetail(f, fine) {", """/* V310.325 · Android : modèle et images par seconde · ?modele=0 */
function modLigne(d, f, m) { try { if (/[?&]modele=0\\b/.test(location.search) || DEV.os !== "android" || !DEV.md) return ""; const n = DEV.md.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, ""); return n ? "mod-" + d + "-f" + Math.round(f) + "-m" + m + "-" + n : ""; } catch (e) { return ""; } }
function fpsDetail(f, fine) {""")
rep('+ "-" + fpsGpu().n); }\n', '+ "-" + fpsGpu().n); const mo = modLigne(d, f, i7(0.5)); if (mo) L.push(mo); }\n')
open(f, "w", encoding="utf-8").write(s); print("posé")
