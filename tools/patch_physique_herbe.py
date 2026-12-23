#!/usr/bin/env python3
# • Développeur · Physique · V310.323 · HERBE : PLUS DE NAISSANCE PRÈS DE LA VOITURE (Thomas, 23.12.2026 17h36 : « les herbes dans la campagne […] apparaissent au fur et à mesure »)
# à poser APRÈS tools/patch_v310_323_apparitions.py (• Développeur) · usage : python3 tools/patch_physique_herbe.py index.html   (rejouable)   témoin : ?herbe=0
# 1. téléphone : les petites touffes proches montent sur 11 m au lieu de 4 m, elles ne surgissent plus à 15 m du capot · 2. les grosses touffes ne disparaissent plus à 13 m du joueur, elles restent posées jusqu'à lui, plus basses de près (elles laissaient un cercle vide autour de la voiture, visible sous la neige)
# aucune touffe ni aucun dessin en plus
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "HERBE323" in s: print("déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
rep("function updateGrassFieldPop(dt) {", "const HERBE323 = !/[?&]herbe=0\\b/.test(location.search); /* V310.323 · ?herbe=0 : réglage précédent */\nfunction updateGrassFieldPop(dt) {")
rep("U.gn.value.set(1.3, 2, rn, touch ? 0.25 : 1 / 6); U.gf.value.set(Math.max(0, rn - 6), 1 / 3,", "U.gn.value.set(1.3, 2, rn, HERBE323 ? 1 / Math.max(4, Math.min(touch ? 11 : 12, rn * 0.6)) : touch ? 0.25 : 1 / 6); U.gf.value.set(HERBE323 ? 0.8 : Math.max(0, rn - 6), HERBE323 ? -1 : 1 / 3,")
rep("transformed *= clamp((gfd - uGfR.x) * uGfR.y, 0.0, 1.0) *", "transformed *= (uGfR.y < 0.0 ? clamp((gfd - uGfR.x) * 2.0, 0.0, 1.0) * mix(0.4, 1.0, clamp((gfd - 4.0) * 0.055, 0.0, 1.0)) : clamp((gfd - uGfR.x) * uGfR.y, 0.0, 1.0)) *") # grosses touffes : 40 % de leur taille près du joueur, taille entière à 22 m, jamais zéro
rep("c.on = Math.hypot(qx, qz) < (small ? U.rs : U.rt) + 40; return true; }", "c.on = Math.hypot(qx, qz) < (small ? U.rs : U.rt) + (HERBE323 && small ? 12 : 40); return true; }") # une cellule de buissons n'est plus dessinée 40 m trop tôt (tout y est encore à taille zéro)
rep("U.rs = touch ? Math.max(130, far - 700)", "U.rs = touch ? Math.max(HERBE323 ? 115 : 130, far - 700)")
# une dalle de terrain construite en roulant remet les centres à 1e9 : toute l'herbe retombait à zéro puis repoussait · les rayons gardent le dernier vrai centre, seule la repose est refaite
rep("  let rn = Math.min(Math.max(0, Math.min(RB - 1 - GFIELD.pm, RB - 1 - dn)),", "  if (HERBE323) { if (GFIELD.cx < 1e8) { GFIELD.lcx = GFIELD.cx; GFIELD.lcz = GFIELD.cz; } if (GFIELD.fx < 1e8) { GFIELD.lfx = GFIELD.fx; GFIELD.lfz = GFIELD.fz; } }\n  const dnR = HERBE323 && dn > 1e8 && GFIELD.lcx != null ? Math.hypot(o.x - GFIELD.lcx, o.z - GFIELD.lcz) : dn, dfR = HERBE323 && df > 1e8 && GFIELD.lfx != null ? Math.hypot(o.x - GFIELD.lfx, o.z - GFIELD.lfz) : df;\n  let rn = Math.min(Math.max(0, Math.min(RB - 1 - GFIELD.pm, RB - 1 - dnR)),")
rep("(GFIELD.frf || 0) - 1 - df)), (GFIELD.r2", "(GFIELD.frf || 0) - 1 - dfR)), (GFIELD.r2")
open(p, "w", encoding="utf-8").write(s); print("ok")
