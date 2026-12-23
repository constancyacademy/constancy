#!/usr/bin/env python3
# • Graphiste · Rendu sans le halo [Même clarté de l'image quand la qualité automatique coupe le halo]
#
# Suite de la demande de Thomas du 23.12.2026 à 15h27 (plus jamais de bascule visible sur téléphone).
# Mesure (7 vues de jour, même image figée avec puis sans halo, V310.322) : de jour sous la neige, le halo ajoute un voile de
# 6 à 12 niveaux sur 255 à toute l'image et 20 à 28 niveaux aux zones claires (la neige passe au blanc pur). De nuit : 2 niveaux,
# rien à compenser. Quand la qualité automatique coupe puis remet le halo (appareils tactiles), l'image change d'autant.
#
# Ce que fait ce script, dans le bloc GFX seulement : quand le halo est coupé (FXR.on faux), l'étalonnage ajoute dans les
# matériaux un voile (0,03 sous la neige) et un appoint des zones claires (0,08 au-dessus de 0,90, nul sous 0,78), fondus en un
# tiers de seconde. Halo allumé : valeurs nulles, image identique. Les deux suivent le jour (nuls la nuit), le voile suit la neige.
# Écart moyen avec l'image au halo, sur les 7 vues : 12,0 niveaux sans appoint, 5,3 avec. Le reste est la lueur autour des zones
# claires, qui demande une passe plein écran. Le ciel n'est pas concerné.
# Témoin : ?gfxhalo=0 coupe l'appoint. En direct : GFX.halo = 0. Réglages : GFX.hA, GFX.hS (voile), GFX.hB (zones claires).
#
# usage : python3 tools/patch_graphiste_rendu_halo.py index.html
# À jouer APRÈS tools/patch_graphiste_rendu_telephone.py. Rejouable.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "uGfxH" in s:
    print("Rendu sans le halo : déjà posé, rien à faire"); sys.exit(0)
assert "ngOff:" in s, "jouer d'abord tools/patch_graphiste_rendu_telephone.py"

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, "ancre trouvée %d fois au lieu de %d : %s" % (c, n, a[:90])
    s = s.replace(a, b)

rep('rev: 4, cut: 0,', 'rev: 5, cut: 0,')
rep('  K: { value: 0 },', '  H: { value: new THREE.Vector2(0, 0) }, halo: 1, hv: 0, hsn: 0, hA: 0.008, hS: 0.022, hB: 0.08,   /* sans le halo · appoint ajouté par l\'étalonnage quand le halo est coupé : voile (hA sans neige, hA + hS sous la neige) et zones claires (hB), nuls la nuit · halo: 0 = aucun appoint (?gfxhalo=0) */\n  K: { value: 0 },')
rep('  for (const k of ["lg1", "lg3", "lg5"]) {', '  if (has("gfxhalo", 0)) GFX.halo = 0;\n  for (const k of ["lg1", "lg3", "lg5"]) {')
rep('gl_FragColor.rgb = gfxGrade(gfxGrade(gl_FragColor.rgb));\\n";', '{ vec3 gq = gfxGrade(gfxGrade(gl_FragColor.rgb)); gl_FragColor.rgb = gq + uGfxH.x + uGfxH.y * smoothstep(0.78, 0.9, dot(gq, vec3(0.2126, 0.7152, 0.0722))); }\\n";')
rep('sh.uniforms.uGfxK = plain || noGrade(this) ? GFX.K0 : GFX.K; head += "uniform vec3 uGfxG;\\nuniform vec3 uGfxA;\\nuniform vec3 uGfxB;\\nuniform float uGfxK;\\n" + GRADE;',
    'sh.uniforms.uGfxK = plain || noGrade(this) ? GFX.K0 : GFX.K; sh.uniforms.uGfxH = GFX.H; head += "uniform vec3 uGfxG;\\nuniform vec3 uGfxA;\\nuniform vec3 uGfxB;\\nuniform float uGfxK;\\nuniform vec2 uGfxH;\\n" + GRADE;')
rep('GFX.R.value.y = GFX.road * w * GFX.rk;', 'GFX.R.value.y = GFX.road * w * GFX.rk; { const hk = w > 0 ? GFX.hv * w : 0; GFX.H.value.set(hk * (GFX.hA + GFX.hS * GFX.hsn), hk * GFX.hB); }')
rep('      const z = 0.34 * nk * GFX.deep, kc = ',
    '      { const fx = typeof FXR !== "undefined" && FXR && FXR.on, sn = typeof SNOW !== "undefined" && SNOW && SNOW.u ? Math.max(0, Math.min(1, SNOW.u.value || 0)) : 0, th = fx || !GFX.halo || !(w > 0) ? 0 : 1 - nk / w; GFX.hsn = sn;\n'
    '        let hv = GFX.hv; hv += (th - hv) * Math.min(1, dt * 9); if (Math.abs(th - hv) < 0.004) hv = th; GFX.hv = hv; }   /* halo coupé par la qualité auto : la clarté qu\'il donnait à l\'image passe par l\'étalonnage, en un tiers de seconde */\n'
    '      const z = 0.34 * nk * GFX.deep, kc = ')

open(p, "w", encoding="utf-8").write(s)
print("Rendu sans le halo : posé · appoint de clarté quand le halo est coupé (?gfxhalo=0 pour le retirer)")
