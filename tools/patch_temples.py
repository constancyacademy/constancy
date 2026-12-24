#!/usr/bin/env python3
# V310.324 · TPL (• Développeur · Campagne, R103) · les 9 temples dispersés deviennent une seule Cité des Temples à la source du canal tropical.
# Usage : python3 tools/patch_temples.py index.html      (rejouable : « déjà posé », le module est remis à jour s'il a changé, seul ou après patch_campagne.py)
# Aucun fichier de plus, aucun texte neuf. Témoin : ?temples=0.
import os, sys

p = sys.argv[1]
ICI = os.path.dirname(os.path.abspath(__file__))
s = open(p, encoding="utf-8").read()
JS = open(os.path.join(ICI, "temples.js"), encoding="utf-8").read()
A, Z = "/* TPL:debut */\n", "/* TPL:fin */\n"
assert JS.startswith(A) and JS.endswith(Z)
if A in s:
    assert s.count(A) == 1 and s.count(Z) == 1
    a, z = s.index(A), s.index(Z) + len(Z)
    if s[a:z] == JS:
        print("déjà posé")
    else:
        open(p, "w", encoding="utf-8").write(s[:a] + JS + s[z:])
        print("TPL mis à jour")
    sys.exit(0)
ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre des papiers introuvable ou en double"
for besoin in ("function updateCountry(dt) {", "function templeGeo(kind, seed, ruin) {", "function buildTemples() {", "function GH(x, z) {", "function unstick(dt) {", "function grassBlocked(x, z) {", "function sudBox(x, z, w, d, a) {", "function crowdPerson("):
    assert s.count(besoin) == 1, "attendu absent : " + besoin
s = s.replace(ANCRE, JS + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("TPL posé : la Cité des Temples (témoin ?temples=0)")
