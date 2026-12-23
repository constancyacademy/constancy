# V310.322 · Nouveau rendu du • Graphiste (LG1 étalonnage, LG3 route détaillée, LG5 profondeur de l'air, LG6 stores et enseignes de l'avenue), validé par Thomas
#   le 23.12.2026 à 10h04 · raccord avec le correctif 60 i/s de la 321 (L0c) · à jouer APRÈS tools/patch_graphiste_rendu.py et tools/patch_graphiste_lg6.py
#   Dehors, l'étalonnage LG1 est calculé dans les matériaux et pose la classe « gfxg » sur la toile (filtre CSS coupé). Sans raccord, la passe de couleur
#   de la 321 se serait ajoutée par-dessus (couleur comptée deux fois).
#   1. Classe « gfxg » : la dernière passe du rendu à effets reste (halo et image en UNE passe), avec une couleur neutre (saturate 1, contrast 1).
#   2. Classe « gfxg » et halo coupé : rendu direct, sans passe de couleur et sans filtre CSS (rien à ajouter, l'étalonnage est dans les matériaux).
#   3. Intérieurs, carte 3D, miroir, rêve (pas de « gfxg ») : comme la 321.
#   Aucun filtre sur l'image entière, aucun fond flouté ajouté par le nouveau rendu (vérifié dans tools/graphiste_rendu.js et tools/graphiste_lg6.js).
#   Compteur ?fps=1 : « filtre matière » quand l'étalonnage est dans les matériaux.
#   4. L'image validée par Thomas (planches du • Graphiste, base main-315, départ de nuit et de jour) montre l'étalonnage compté DEUX fois : une fois
#      dans les matériaux, une fois par la copie plein écran de la passe du halo (UnrealBloomPass.basic, un MeshBasicMaterial qui recevait lui aussi
#      l'étalonnage). Ce second passage n'existait qu'à l'arrêt, halo allumé : en roulant vite (flou de vitesse en dernier) ou halo coupé, il disparaissait.
#      Mesuré sur la même image figée : planche validée, sol de nuit (92, 45, 194) · deux fois (93, 45, 195) · une fois (110, 70, 176).
#      Pour que l'image validée soit la même partout (arrêt, vitesse, halo coupé, téléphone) : l'étalonnage est appliqué deux fois dans le matériau,
#      la copie plein écran du halo ne le reçoit plus, la dernière passe reste neutre. Écart avec le chemin des planches sur la même image : 3 à 4 niveaux
#      en moyenne (le halo est calculé sur l'image finale).
# usage : python3 tools/patch_v310_322_rendu.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
assert "/* GFX:debut */" in s and "function gfxTick()" in s, "jouer d'abord tools/patch_graphiste_rendu.py"

rep('if (!GR.pass || GR.fail || !FXR.comp || NOIR.fix || G.map3d) return false; const c = renderer.domElement; return !(',
    'if (!GR.pass || GR.fail || !FXR.comp || NOIR.fix || G.map3d) return false; const c = renderer.domElement; GR.nt = c.classList.contains("gfxg") ? 1 : 0; /* V310.322 : dehors, l\'étalonnage du nouveau rendu (LG1) est dans les matériaux, la dernière passe ne retouche pas la couleur */ return !(')
rep('if (!GR.pass) return; const B = FXR.bloom;\n  if (m !== GR.m) { GR.m = m; try {',
    'if (!GR.pass) return; const B = FXR.bloom, nt = m > 0 && GR.nt ? 1 : 0;\n  if (m !== GR.m || nt !== GR.nt0) { GR.m = m; GR.nt0 = nt; { const s = nt ? 1 : GR.s, c = nt ? 1 : GR.c; GR.compo.uniforms.uGr.value.set(s, c); GR.pass.uniforms.uGr.value.set(s, c); GR.s1 = s; GR.c1 = c; } /* V310.322 : couleur neutre quand l\'étalonnage est dans les matériaux */ try {')
rep('if (FXR.rb) FXR.rb.uniforms.uGr.value.set(m === 2 ? GR.s : 1, m === 2 ? GR.c : 1); }',
    'if (FXR.rb) FXR.rb.uniforms.uGr.value.set(m === 2 ? GR.s1 : 1, m === 2 ? GR.c1 : 1); }')
rep('if (gu && !GR.fail && FXR.comp) { try { grSet(3);',
    'if (gu && !GR.fail && FXR.comp && !GR.nt) { try { grSet(3);')
rep('cv.classList.contains("nograde") ? "ôté" : cv.classList.contains("ingr") ? "rendu" : "oui"',
    'cv.classList.contains("nograde") ? "ôté" : cv.classList.contains("gfxg") ? "matière" : cv.classList.contains("ingr") ? "rendu" : "oui"')
# 4. l'image validée, la même partout : deux fois dans le matériau, plus rien dans la copie plein écran du halo
rep('const tail = "if (uGfxK > 0.5) gl_FragColor.rgb = gfxGrade(gl_FragColor.rgb);\\n";',
    'const tail = "if (uGfxK > 0.5) gl_FragColor.rgb = gfxGrade(gfxGrade(gl_FragColor.rgb));\\n"; /* V310.322 (assemblage) : deux fois, comme l\'image validée par Thomas (sur la base 315, le second passage venait de la copie plein écran du halo, à l\'arrêt seulement) */')
rep('FXR.comp.addPass(FXR.bloom);', 'FXR.bloom.basic.userData.noGfx = 1; /* V310.322 : la copie plein écran du halo ne reçoit plus l\'étalonnage du nouveau rendu (il est dans les matériaux) */ FXR.comp.addPass(FXR.bloom);')
# 5. Jumelles de nuit (image verte ou rose) et réveil : leur filtre CSS sur la toile du jeu était annulé dehors par « #game.gfxg{filter:none!important} ».
#    Ces deux moments deviennent des contextes calmes du nouveau rendu (comme les intérieurs, la carte 3D, le miroir et le rêve) : rendu d'origine,
#    classe gfxg retirée, donc filtre CSS des jumelles comme dans la 321. La bascule se fait sans fondu (le filtre CSS apparaît et disparaît d'un coup).
#    Trouvé à l'assemblage le 23.12.2026 (essai de la mini-carte).
rep('const calm = typeof G !== "undefined" && G && (G.inside || G.map3d) || typeof MIR !== "undefined" && MIR && MIR.on || typeof DREAM !== "undefined" && DREAM && DREAM.on;',
    'const scp_ = /(?:^| )(?:waking|scope-nv|scope-pk)(?: |$)/.test(document.body.className); if (scp_ !== !!GFX.scp) { GFX.scp = scp_; GFX.w = -1; } /* V310.322 (assemblage) : jumelles de nuit et réveil gardent leur filtre CSS · bascule sans fondu, comme ce filtre */ const calm = scp_ || typeof G !== "undefined" && G && (G.inside || G.map3d) || typeof MIR !== "undefined" && MIR && MIR.on || typeof DREAM !== "undefined" && DREAM && DREAM.on;')
open(p, "w", encoding="utf-8").write(s)
print("ok")
