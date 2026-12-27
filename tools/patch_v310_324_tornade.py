#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · TORNADE1 (retour de Thomas du 27.12, défaut trouvé par le • Testeur) : la tornade au loin disparaissait en 2 s dès que le jeu passait sous 42 images par seconde, et ne revenait plus de la partie.
Elle reste maintenant jusqu'à sa vraie fin (92 s, puis 9 s pour se défaire). Aucun dessin en plus, même image, même durée. Témoin : ?menacebas=1 (ancien comportement).
Usage : python3 tools/patch_v310_324_tornade.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "HOR.coupe" in s:
    print("déjà posé"); sys.exit(0)
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
r("HOR.make = () => {", "HOR.coupe = /[?&]menacebas=1/.test(location.search); /* V310.324 (TORNADE1, 27.12) : une baisse d'images par seconde ne fait plus disparaître la tornade */\nHOR.make = () => {")
r("HOR.t += dt; if (HOR.f < 42) HOR.bas += dt;", "HOR.t += dt; if (HOR.coupe && HOR.f < 42) HOR.bas += dt;")
open(f, "w", encoding="utf-8").write(s); print("posé")
