#!/usr/bin/env python3
"""• Développeur, 26.12.2026 · Refus du • Testeur sur 70039d2 : la première entrée dans la vue du siège figeait l'image (650 puis 230 ms sur l'iMac).
· L'habitacle se fabrique 3 fois plus vite (tools/habitacles/habitacles.js, mêmes calculs, mêmes octets) et à l'avance, 2 ms par image, pour la voiture conduite (runtime.js, habPre).
· Ses programmes sont préparés pendant le chargement, avec ceux de la ville (habGerme).
Usage : python3 tools/patch_v310_324_siege.py index.html (après patch_producteur_habitacles.py, qui remet les sources à jour) · rejouable · ?habpre=0 coupe la préparation."""
import os, subprocess, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
subprocess.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_producteur_habitacles.py"), f])
s = open(f, encoding="utf-8").read()
a = "fxInit(); resize(); bwp(0.85, 0.86); await bwYield(); try { await compileSliced(); }"
b = "fxInit(); resize(); try { habGerme(); } catch (e) { console.warn(\"habitacles\", e); } bwp(0.85, 0.86); await bwYield(); try { await compileSliced(); }"
if b in s:
    print("déjà posé"); sys.exit(0)
assert s.count(a) == 1, s.count(a)
open(f, "w", encoding="utf-8").write(s.replace(a, b)); print("posé")
