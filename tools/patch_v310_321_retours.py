#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""V310.321 · retours de Thomas du 23.12.2026 (9h56, lien d'essai de la 320 sur iPhone)

1. Écran de départ à l'horizontale sur téléphone (« Tout se chevauche ») : sous 471 px de haut, le bouton ▶ (fixé à 14 % du bas)
   remontait sur le titre (centré), « Le jeu » s'écrivait sur « Touchez pour entrer ». Même défaut sur la 307 en ligne.
   À l'horizontale et jusqu'à 540 px de haut, tout se règle sur la hauteur : le titre se centre dans l'espace libre au-dessus du
   bouton, le bouton garde une hauteur fixe (attente ou prêt), ses effets (trait, onde) le suivent. Rien ne change en portrait ni
   sur un écran de plus de 540 px de haut.
2. Neige dans l'appartement au réveil : la chambre du réveil et le miroir se jouent caméra dans l'appartement mais joueur « dehors »
   (G.inside vide), donc flocons et neige posée y tombaient. La caméra dans l'appartement compte maintenant comme un intérieur,
   pour les flocons comme pour la neige posée, sans fondu (aucune image blanche dans la chambre, ville blanche dès la sortie).

usage : python3 tools/patch_v310_321_retours.py index.html index.html
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)


# ---------------------------------------------------------------------------------------------------------------------
# 1 · écran de départ à l'horizontale
# ---------------------------------------------------------------------------------------------------------------------
CSS = (
    "/* V310.321 (Thomas, 23.12 9h56 : « quand on met en horizontal… tout se chevauche ») : à l'horizontale sur téléphone, l'écran de départ se règle sur la hauteur · "
    "--bC rond, --bG écarts du bouton, --bO marge du bas, --bB hauteur du bouton (la même en attente et prêt) · le titre se centre dans l'espace libre au-dessus du bouton */"
    "@media (orientation:landscape) and (max-height:540px){"
    ".panel.boot{--bC:clamp(36px,13vh,54px);--bG:clamp(5px,2.2vh,14px);--bO:clamp(8px,5vh,40px);--bB:calc(var(--bC) + 3*var(--bG) + 29px);gap:0!important}"
    ".panel.boot .bootlogo,.panel.boot .bootline,.panel.boot .bootsub{top:calc(-.5*(var(--bO) + var(--bB)))}"
    ".panel.boot .bootlogo{font-size:clamp(40px,min(15vw,22vh),108px)}"
    ".panel.boot .bootline{margin-top:clamp(6px,3vh,20px)!important}"
    ".panel.boot .bootsub{margin-top:clamp(8px,4.2vh,28px)!important;line-height:16px}"
    ".panel.boot .bootgo{bottom:calc(var(--bO) + env(safe-area-inset-bottom,0px));gap:var(--bG)}"
    ".panel.boot .bootgo i{box-sizing:border-box;width:var(--bC);height:var(--bC);display:flex;align-items:center;justify-content:center}"
    ".panel.boot .bootgo i::after{margin:0 0 0 calc(var(--bC)*.055);border-left-width:calc(var(--bC)*.24);border-top-width:calc(var(--bC)*.167);border-bottom-width:calc(var(--bC)*.167)}"
    ".panel.boot .bootgo b.bgT{line-height:15px}.panel.boot .bootgo small{line-height:12px}"
    ".panel.boot .bgW{display:block;visibility:hidden}.panel.boot.wait .bgW{visibility:visible}"
    ".panel.boot .bgLine{bottom:calc(var(--bO) + env(safe-area-inset-bottom,0px) + var(--bG) + 12px)}"
    ".panel.boot .bgBoom{bottom:calc(var(--bO) + env(safe-area-inset-bottom,0px) + 3*var(--bG) + 24px)}"
    "}"
)
rep(".bootgo small{padding-left:.3em}.bootgo{text-align:center}</style>",
    ".bootgo small{padding-left:.3em}.bootgo{text-align:center}" + CSS + "</style>")

# ---------------------------------------------------------------------------------------------------------------------
# 2 · pas de neige dans l'appartement (réveil, miroir)
# ---------------------------------------------------------------------------------------------------------------------
rep("function snowFallTick(dt) { if (!(XM.day >= 1) || !camera || !renderer) return;",
    "/* V310.321 (Thomas, 23.12 9h56 : « il y a de la neige dans l'appartement au début quand on se réveille ») : le réveil et le miroir se jouent caméra dans l'appartement, joueur « dehors » · la caméra dans l'appartement compte comme un intérieur */\n"
    "function snowHome() { try { const cp = camera.position; return Math.abs(cp.x - HX) < HRW + 1.5 && Math.abs(cp.z - HZ) < HD + 1.5 && cp.y < 14; } catch (e) { return false; } }\n"
    "function snowFallTick(dt) { if (!(XM.day >= 1) || !camera || !renderer) return;")
rep("sn.visible = !G.inside && !G.map3d && !hi; if (!sn.visible) return; const U = XM.snowU;",
    "sn.visible = !G.inside && !G.map3d && !hi && !snowHome() /* V310.321 */; if (!sn.visible) return; const U = XM.snowU;")
rep("on = SNOW.ok && d >= 20 && d <= 37, inside = !!G.inside; /* V310.307.1 : bloquée tant que le 60 i/s pur n'est pas mesuré */\n    const t = on && !inside ? 1 : 0; if (!SNOW.i0) { SNOW.i0 = 1; SNOW.k = t; }",
    "on = SNOW.ok && d >= 20 && d <= 37, cin = !G.inside && snowHome(), inside = !!G.inside || cin; /* V310.307.1 : bloquée tant que le 60 i/s pur n'est pas mesuré */\n    const t = on && !inside ? 1 : 0; if (!SNOW.i0) { SNOW.i0 = 1; SNOW.k = t; } if (cin) { SNOW.k = 0; SNOW.cin = 1; } else if (SNOW.cin) { SNOW.cin = 0; if (!inside) SNOW.k = t; } /* V310.321 : réveil et miroir dans l'appartement, sans fondu à l'entrée ni à la sortie */")

open(dst, "w", encoding="utf-8").write(s)
print("ok")
