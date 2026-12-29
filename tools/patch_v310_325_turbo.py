#!/usr/bin/env python3
"""• Développeur · Multijoueur, 27.12.2026 · JOY1 point c, fin du turbo en douceur.
Thomas, 27.12 à 17h53 : « quand j'accélérais avec la voiture, des fois elle ralentissait toute seule ». Constat du • Testeur : jauge de turbo vide, la voiture tombe de 64 à 45 m/s, gaz tenus.
· Jauge vide ou bouton relâché, gaz tenus : la voiture rejoint sa vitesse normale régulièrement, en 2 s au moins (avant : l'essentiel en moins d'une seconde).
· Jauge vide : le bouton TURBO passe au gris avec un bord rouge tant qu'on le tient. Il faut le relâcher pour s'en resservir (avant : petits à-coups tant qu'on le tenait).
Vitesse maximum, avec et sans turbo, accélération, frein et durée de la jauge : inchangés.
?turbo2=0 pour revenir. Usage : python3 tools/patch_v310_325_turbo.py index.html · rejouable."""
MARQUE = "const TBV = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("const GPAD = { prev: [], on: false, nav: 0 };", """/* V310.325 · fin du turbo en douceur · ?turbo2=0 */
const TBV = { on: !/[?&]turbo2=0\\b/.test(location.search), vide: 0, fin: 0 };
const GPAD = { prev: [], on: false, nav: 0 };""")
rep("  const tb = G.turbo && G.nitro > 1 && inp.fwd >= 0; G.nitro = clamp(G.nitro + (tb ? -22 : 9) * dt, 0, 100); G.tbOn = tb;",
    "  if (!G.turbo) TBV.vide = 0; const tb = G.turbo && G.nitro > 1 && inp.fwd >= 0 && !TBV.vide; G.nitro = clamp(G.nitro + (tb ? -22 : 9) * dt, 0, 100); G.tbOn = tb; if (tb) { TBV.fin = 4; if (TBV.on && G.nitro <= 1) TBV.vide = 1; } else if (TBV.fin > 0) TBV.fin -= dt;")
rep("else c.v += (vmax - c.v) * Math.min(1, dt * (BUTTE.on && offRoad && c.z < -470 ? 0.5 : 1.5)); }",
    "else if (TBV.on && !tb && TBV.fin > 0 && !offRoad) c.v = Math.max(vmax, c.v - def.max * 0.24 * dt); /* 60 % de trop perdus en 2,5 s */ else c.v += (vmax - c.v) * Math.min(1, dt * (BUTTE.on && offRoad && c.z < -470 ? 0.5 : 1.5)); }")
rep('tbB.classList.toggle("on", !!G.tbOn);', 'tbB.classList.toggle("on", !!G.tbOn); tbB.classList.toggle("vide", !!(TBV.on && TBV.vide && G.turbo));')
rep(".turbo.on{box-shadow:0 0 22px #ff8a00}", ".turbo.on{box-shadow:0 0 22px #ff8a00}\n#turboBtn.vide{background:#4a4853;box-shadow:inset 0 0 0 2px #ff2d55}")

open(f, "w", encoding="utf-8").write(s)
print("turbo posé")
