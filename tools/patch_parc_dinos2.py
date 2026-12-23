#!/usr/bin/env python3
"""• Développeur · Parc : cinq espèces de plus dans le parc des dinosaures (V310.324).
usage : python3 tools/patch_parc_dinos2.py index.html, APRÈS tools/patch_parc_agrandi.py (rejoué à la même version : il porte les points d'accroche).
Fichiers : tools/parc_dinos2.js, assets/3d/pd1_diplo.glb, pd1_amarga.glb, pd1_dimetro.glb, pd1_ovi.glb, pd1_quetz.glb. Témoin : ?dinos2=0. Aucun texte nouveau.
Rejoué sur une page déjà posée : met le module à jour s'il a changé, sinon « déjà posé »."""
import sys, os
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; H = os.path.dirname(os.path.abspath(__file__))
s = o = open(p, encoding="utf-8").read(); J = open(os.path.join(H, "parc_dinos2.js"), encoding="utf-8").read(); END = "const SAFARI = { jeeps: [] };\n"
assert s.count(END) == 1 and "const PK2 = {" in s, "poser d'abord tools/patch_parc_agrandi.py"
assert "pd2Flock" in s[s.index("const PK2 = {"):s.index("window.__PK2")], "parc trop ancien : rejouer tools/patch_parc_agrandi.py"
R = os.path.join(H, "..", "assets", "3d")
for f in ["diplo", "amarga", "dimetro", "ovi", "quetz"]: assert os.path.exists(os.path.join(R, "pd1_" + f + ".glb")), "modèle absent : pd1_" + f
if J[:60] in s: a = s.index(J[:60]); s = s[:a] + s[s.index(END, a):]
s = s.replace(END, J + END)
if s != o: open(p, "w", encoding="utf-8").write(s)
print("cinq espèces posées :" if s != o else "déjà posé :", p)
