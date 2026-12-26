#!/usr/bin/env python3
# V310.322 · Sortie de voiture en marche (Thomas, 23.12.2026 17h36 : « elle reste assise, et je suis en incapacité d'avancer »)
# Cause : les 3 gestes d'assets/anims_gestes.json n'ont pas d'identifiant, three.js les confondait. Après une montée en voiture, « Roll » rejouait « s'asseoir » :
#   le joueur restait assis et la fin de la roulade n'arrivait jamais. Chaque geste a maintenant le sien.
# En plus : une roulade ne peut plus durer plus que ses tours, et le joueur repart dès qu'il pousse le joystick.
# usage : python3 tools/patch_v310_322_sortie.py index.html   (rejouable · ?saut=0 : descente à l'arrêt, sans roulade)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "geste en trop" in s: print("sortie : déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:90]); s = s.replace(a, b)
rep('const c = THREE.AnimationClip.parse(cj), r = (k === "m" ? 0.9491 : 0.9318) / 0.9167;',
    'const c = THREE.AnimationClip.parse(cj), r = (k === "m" ? 0.9491 : 0.9318) / 0.9167; c.uuid = THREE.MathUtils.generateUUID(); /* sans identifiant propre, le lecteur confondait « rouler » et « s\'asseoir » */')
rep('S.t += dt; me.speed = 0; me.v = 0; const a = u.act;',
    'S.t += dt; S.tt = (S.tt || 0) + dt; me.speed = 0; me.v = 0; const a = u.act; if (S.st === "roule" && (S.tt > 1 + S.n * 0.9 || !a || a.paused || u.clip !== "Roll")) { gstMeEnd(); return false; } /* geste en trop : le joueur reprend la main */')
rep('(S.t > 0.45 && (Math.abs(i.fwd) > 0.2 || Math.abs(i.side) > 0.3))', '(S.t > 0.1 && (Math.abs(i.fwd) > 0.2 || Math.abs(i.side) > 0.3))')
open(p, "w", encoding="utf-8").write(s); print("sortie posée", len(s))
