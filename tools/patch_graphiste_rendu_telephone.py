#!/usr/bin/env python3
# • Graphiste · Rendu sur téléphone [Même teinte et même étalonnage à tous les crans de la qualité automatique]
#
# Demande de Thomas du 23.12.2026 à 15h27 (essai sur son iPhone) : « des fois, l'ancienne version du jeu s'affiche. On est sur un
# retour de couleur normale après, donc c'est pas normal. […] Assure-toi que ça soit appliqué à toute la map ».
#
# Cause (lue dans le code de la V310.322) : sur un appareil tactile, le dernier cran de la qualité automatique pose la classe
# « nograde » sur le canvas quand le jeu passe sous 36 i/s. Le rendu du Graphiste coupait alors son étalonnage (GFX.K = 0) et le
# détail de la chaussée (GFX.rk → 0) : image d'origine, sans couleur. Au retour de la fluidité la classe repart, puis se verrouille
# au 2e essai (PF.gradeLock) : la couleur ne revenait plus de la partie.
#
# Ce que fait ce script, dans le bloc GFX seulement (rien dans fpsTick ni dans la qualité automatique) :
#   1. L'étalonnage reste actif sous « nograde ». Il vit dans les matériaux (une dizaine d'opérations par pixel, aucune lecture de
#      texture, aucune passe plein écran) : le retirer ne rendait presque rien, et changeait toute l'image.
#   2. Le détail de la chaussée reste actif sous « nograde ».
#   3. Sur appareil tactile (PHONE), la chaussée se compile en version allégée (GFX_LITE) : même neige, mêmes traces, même
#      exposition, sans la 2e lecture de texture ni les deux sinus (grain large et ondulation des traces). Version fixe par
#      appareil : jamais de bascule en cours de partie.
# Témoins : ?gfxng=1 rend l'ancien comportement (la qualité automatique retire l'étalonnage) · ?gfxlite=1 ou ?gfxlite=0 force la
# chaussée allégée ou complète sur n'importe quel appareil.
#
# usage : python3 tools/patch_graphiste_rendu_telephone.py index.html
# À jouer APRÈS tools/patch_graphiste_rendu.py, tools/patch_v310_322_rendu.py et tools/patch_graphiste_neige_nuit.py. Rejouable.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "ngOff:" in s:
    print("Rendu sur téléphone : déjà posé, rien à faire"); sys.exit(0)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, "ancre trouvée %d fois au lieu de %d : %s" % (c, n, a[:90])
    s = s.replace(a, b)

# 1. réglages
rep('ng: false, rk: 1,', 'ng: false, rk: 1, ngOff: 0, lite: 0,   /* ngOff · 1 = la qualité automatique retire l\'étalonnage (ancien comportement, ?gfxng=1) · lite · 1 = chaussée allégée (appareils tactiles, ?gfxlite=1) */\n ')
rep('  for (const k of ["lg1", "lg3", "lg5"]) {',
    '  if (has("gfxng", 1)) GFX.ngOff = 1;\n'
    '  GFX.lite = has("gfxlite", 1) ? 1 : has("gfxlite", 0) ? 0 : (typeof PHONE !== "undefined" && PHONE ? 1 : 0);   /* fixe pour la partie : jamais de bascule visible */\n'
    '  for (const k of ["lg1", "lg3", "lg5"]) {')

# 2. l'étalonnage et la chaussée ne suivent plus la classe « nograde »
rep('GFX.K.value = w > 0 && !GFX.ng && GFX.grade ? 1 : 0;', 'GFX.K.value = w > 0 && GFX.grade && !(GFX.ng && GFX.ngOff) ? 1 : 0;')
rep('tr = ng ? 0 : 1;', 'tr = ng && GFX.ngOff ? 0 : 1;')
rep('   L\'étalonnage et le détail de la route suivent la classe « nograde » de la qualité auto (machines qui peinent : image et coût d\'avant).',
    '   L\'étalonnage et le détail de la route restent actifs à tous les crans de la qualité auto, classe « nograde » comprise (demande de Thomas du 23.12.2026 :\n'
    '   plus jamais de retour à l\'image d\'origine en cours de partie). Sur appareil tactile, la chaussée est compilée en version allégée (GFX_LITE).')

# 3. chaussée allégée
rep('  float n1 = clamp((texture2D(map, gp * 0.0027).g - 0.3) * 3.6 + 0.5, 0.0, 1.0);\\n',
    '#ifdef GFX_LITE\\n  float n1 = 0.5;\\n#else\\n  float n1 = clamp((texture2D(map, gp * 0.0027).g - 0.3) * 3.6 + 0.5, 0.0, 1.0);\\n#endif\\n')
rep('  float n3 = 0.5 + 0.5 * sin(dot(gp, vec2(0.071, 0.043)) + 2.0 * sin(dot(gp, vec2(-0.031, 0.057))));\\n',
    '#ifdef GFX_LITE\\n  float n3 = 0.5;\\n#else\\n  float n3 = 0.5 + 0.5 * sin(dot(gp, vec2(0.071, 0.043)) + 2.0 * sin(dot(gp, vec2(-0.031, 0.057))));\\n#endif\\n')
a = '#ifdef GFX_DER\\n    float cw = fwidth(n3) * (0.9 + 0.05 / gs);\\n#else\\n    float cw = 0.004;\\n#endif\\n    float crk = (1.0 - smoothstep(0.4 * cw, cw, abs(n3 + (n2 - 0.5) * 0.012 - 0.56))) * step(0.45, n1) * clamp(0.12 / gs, 0.0, 1.0);\\n'
rep(a, '#ifdef GFX_LITE\\n    float crk = 0.0;\\n#else\\n' + a + '#endif\\n')
rep('head += (deriv ? "#define GFX_DER\\n" : "") + "uniform vec4 uGfxR;', 'head += (deriv ? "#define GFX_DER\\n" : "") + (GFX.lite ? "#define GFX_LITE\\n" : "") + "uniform vec4 uGfxR;')
rep('(on.lg3 && isRoad(this) ? "R" : "")', '(on.lg3 && isRoad(this) ? (GFX.lite ? "RL" : "R") : "")')

open(p, "w", encoding="utf-8").write(s)
print("Rendu sur téléphone : posé · étalonnage et chaussée gardés sous « nograde », chaussée allégée sur appareil tactile (?gfxng=1 ancien comportement, ?gfxlite=0 ou 1)")
