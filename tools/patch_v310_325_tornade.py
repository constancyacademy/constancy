#!/usr/bin/env python3
"""• Développeur · Multijoueur, 27.12.2026 · TORNADE1, la tornade lointaine s'en va à vue.
Fiche 19 : dire quand et pourquoi elle disparaît, puis elle s'éloigne et se défait à vue, jamais d'un coup.
Cause : Dès que la moyenne passait sous 42 images par seconde pendant 2 s, elle était effacée en 1,2 s et ne revenait plus de la partie. Sinon, au bout de 92 s, elle s'effaçait sur place en 9 s.
· Maintenant, dans tous les cas, elle recule vers l'horizon pendant 13 s : 4 s entière, puis de plus en plus pâle pendant 9 s. Une fois partie, elle ne change plus d'avis.
· Une baisse courte ne la chasse plus : Il faut 5 s sous 42 images par seconde. En reculant, elle occupe moins d'écran, donc coûte moins.
· Son dessin, sa place, sa durée et ses éclairs ne changent pas.
?tornade1=0 pour revenir. Usage : python3 tools/patch_v310_325_tornade.py index.html · rejouable."""
MARQUE = "const TOR1 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("HOR.tick = dt => {", """/* V310.325 · TORNADE1 : la tornade lointaine recule et se défait à vue en 13 s, jamais d'un coup · ?tornade1=0 */
const TOR1 = { on: !/[?&]tornade1=0\\b/.test(location.search), recul: 4, dur: 9, bas: 5, va: 0, L: 0 };
HOR.tick = dt => {""")
rep("HOR.t = 0; HOR.k = 0; HOR.bas = 0; }", "HOR.t = 0; HOR.k = 0; HOR.bas = 0; TOR1.va = 0; }")
rep("const fin = HOR.t > HOR.dur || HOR.bas > 2 || (typeof CY", "const fin = (TOR1.on && TOR1.va > 0) || HOR.t > HOR.dur || HOR.bas > (TOR1.on ? TOR1.bas : 2) || (typeof CY")
rep("(fin ? -dt / (HOR.bas > 2 ? 1.2 : 9) : dt / 7)", "(fin ? TOR1.on ? TOR1.va < TOR1.recul ? 0 : -dt / TOR1.dur : -dt / (HOR.bas > 2 ? 1.2 : 9) : dt / 7)")
rep("if (k !== 1) { HOR.x = cp.x + ex * k; HOR.z = cp.z + ez * k; }",
    "if (TOR1.on && fin) { if (!TOR1.va) TOR1.L = clamp(L, 950, 1400); TOR1.va += dt; TOR1.L = Math.min(2300, TOR1.L + Math.min(95, 15 + TOR1.va * 16) * dt); HOR.x = cp.x + ex / L * TOR1.L; HOR.z = cp.z + ez / L * TOR1.L; } else if (k !== 1) { HOR.x = cp.x + ex * k; HOR.z = cp.z + ez * k; }")
open(f, "w", encoding="utf-8").write(s)
print("tornade posé")
