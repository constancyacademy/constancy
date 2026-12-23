#!/usr/bin/env python3
# • Graphiste · Rendu [Neige de nuit blanche à bleutée]
# De nuit, la lumière d'ambiance du jeu est rose (ciel 1 · 0,61 · 0,92). La neige la renvoie telle quelle et l'étalonnage LG1
# la pousse au violet franc (sol mesuré 89 · 43 · 189 sur la V310.322 : on lit une route violette, plus de la neige).
# Ce réglage donne à la neige une couleur qui compense cette lumière : à plat, elle sort blanche à bleutée.
# Néons, ciel, brouillard, façades, voitures, passants et sapin de Noël gardent l'ambiance de nuit telle quelle.
#   · aucun shader modifié, aucun programme en plus, aucune passe, aucun dessin, aucune lecture de texture : seule la VALEUR
#     de la couleur de la neige change (un uniforme à moi, GFX.SC, branché à la place de celui du jeu à la compilation)
#   · le crochet de la neige, snowTick et SNOW.c ne sont pas touchés
#   · de jour rien ne change (le réglage arrive avec le crépuscule), et hors de l'image du jeu dehors non plus
#     (intérieurs, carte 3D, miroir, rêve, carte satellite, reflets : couleur du jeu)
#   · le sapin de Noël (objet « sapin ») garde la couleur de neige du jeu : son image validée ne bouge pas
#   · la neige suit toujours la force de la lumière (éclairs, feux d'artifice) : seule sa teinte est neutralisée
# Couper : ?neigenuit=0 (ou ?gfx=0) · en direct : GFX.snow = 0 · bouton « Night snow » avec ?gfxab=1
# Régler : GFX.snA = [rouge, vert, bleu], blancheur de la neige à plat en pleine nuit · GFX.snR, appoint de la chaussée.
#
#   python3 tools/patch_graphiste_neige_nuit.py index.html            → posé, actif par défaut
#   python3 tools/patch_graphiste_neige_nuit.py index.html coupe      → posé, coupé par défaut (activable par ?neigenuit=1)
#
# À jouer APRÈS tools/patch_graphiste_rendu.py (et après tools/patch_v310_322_rendu.py si présent). Se relance sans risque.
import sys

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_neige_nuit.py index.html [coupe]")
path = sys.argv[1]
on = 0 if (len(sys.argv) > 2 and sys.argv[2].lower() in ("coupe", "0", "off")) else 1
s = open(path, encoding="utf-8").read()
assert "/* GFX:debut */" in s and "function gfxTick()" in s, "jouer d'abord tools/patch_graphiste_rendu.py"
if "function gfxNeige(" in s:
    print("neige de nuit : déjà posée, rien à faire"); sys.exit(0)


def rep(a, b):
    global s
    c = s.count(a)
    assert c == 1, (c, a[:90])
    s = s.replace(a, b)


# 1) réglages
rep("  R: { value: new THREE.Vector4(1, 0, 1, 1) } };",
    "  R: { value: new THREE.Vector4(1, 0, 1, 1) },\n"
    "  snow: %d,                                                 /* neige de nuit · 1 = blanche à bleutée (0 : teinte du jeu, sans recompiler) · ?neigenuit=0 */\n"
    "  snA: [0.74, 0.76, 0.75],                                 /* neige de nuit · blancheur de la neige à plat en pleine nuit (rouge, vert, bleu), par rapport au canal le plus fort de la lumière */\n"
    "  snR: 0.06,                                               /* neige de nuit · appoint de la neige de la chaussée (LG3) */\n"
    "  snK: 1.6,                                                /* neige de nuit · le réglage arrive en entier avant la nuit noire (1 = il suit la nuit pas à pas) */\n"
    "  SC: { value: new THREE.Color(0.92, 0.94, 0.97) }, L: [1, 1, 1], tk: null, tn: 0 };   /* neige de nuit · couleur de la neige donnée aux matériaux, lumière reçue par un sol à plat, sapin trouvé */" % on)

# 2) drapeau d'URL et bouton d'essai
rep('for (const k of ["lg1", "lg3", "lg5"]) {',
    'if (has("gfx", 0) || has("neigenuit", 0)) GFX.snow = 0; else if (has("neigenuit", 1)) GFX.snow = 1;\n  for (const k of ["lg1", "lg3", "lg5"]) {')
rep('["road", "LG3 road"], ["haze", "LG5 air"]]', '["road", "LG3 road"], ["haze", "LG5 air"], ["snow", "Night snow"]]')

# 3) à la compilation d'un matériau enneigé : même shader, la couleur de la neige vient de GFX.SC (égale à celle du jeu tant que le réglage est à 0)
rep("    if (!sh.fog && this.isShaderMaterial) return;",
    "    if (sh.uniforms.uSnowC && !this.userData.gfxSnowGame) sh.uniforms.uSnowC = GFX.SC;   /* neige de nuit : seule la source de la couleur change, pas le shader */\n"
    "    if (!sh.fog && this.isShaderMaterial) return;")

# 4) à chaque rendu d'une scène : couleur compensée pour l'image du jeu dehors, couleur du jeu partout ailleurs
rep("GFX.K.value = w > 0 && !GFX.ng && GFX.grade ? 1 : 0; GFX.R.value.y = GFX.road * w * GFX.rk;",
    "GFX.K.value = w > 0 && !GFX.ng && GFX.grade ? 1 : 0; GFX.R.value.y = GFX.road * w * GFX.rk; gfxNeige(w);")
rep("function gfxCam(r, sc, cam, rt) {",
    "/* neige de nuit : la couleur de la neige compense la teinte de la lumière d'ambiance (rose la nuit), pour que la neige à plat sorte blanche à bleutée.\n"
    "   Elle garde la force de la lumière (éclairs, feux d'artifice). w = part du nouveau rendu pour cette image (0 : couleur du jeu, à l'identique). */\n"
    "function gfxNeige(w) { const a = GFX.SC.value, S = typeof SNOW !== \"undefined\" && SNOW && SNOW.c && SNOW.c.value; if (!S) return a;\n"
    "  const k = w > 0 && GFX.snow ? Math.min(1, GFX.nk * GFX.snK) : 0; if (!(k > 0)) return a.copy(S);\n"
    "  const L = GFX.L, A = GFX.snA, m = Math.max(L[0], L[1], L[2], 0.001), f = (c, l, t) => c + (Math.min(1.5, t * m / Math.max(0.25 * m, l)) - c) * k;\n"
    "  return a.setRGB(f(S.r, L[0], A[0]), f(S.g, L[1], A[1]), f(S.b, L[2], A[2])); }\n"
    "function gfxCam(r, sc, cam, rt) {")

# 5) une fois par image : lumière reçue par un sol à plat (déjà calculée pour LG3), neige de la chaussée réglée sur la couleur compensée, sapin laissé à la couleur du jeu
rep("    if (on.lg3) { if (!GFX.lights || !GFX.lights.length) GFX.lights = scene.children.filter(o => o.isLight); let lr = 0, lg = 0, lb = 0;",
    "    if (GFX.snow && ++GFX.tn % 10 === 1 && !(GFX.tk && GFX.tk.parent === scene)) { const t = scene.children.find(o => o.name === \"sapin\"); GFX.tk = t || null;   /* le sapin de Noël garde la couleur de neige du jeu (image validée) */\n"
    "      if (t) t.traverse(o => { if (o.material) for (const m of [].concat(o.material)) if (m && m.userData && !m.userData.gfxSnowGame) { m.userData.gfxSnowGame = 1; const mp = typeof renderer !== \"undefined\" && renderer && renderer.properties.get(m); if (mp && mp.uniforms && mp.uniforms.uSnowC && typeof SNOW !== \"undefined\" && SNOW && SNOW.c) mp.uniforms.uSnowC = SNOW.c; } }); }\n"
    "    if (on.lg3 || GFX.snow) { if (!GFX.lights || !GFX.lights.length) GFX.lights = scene.children.filter(o => o.isLight); let lr = 0, lg = 0, lb = 0;")
rep("const sc = typeof SNOW !== \"undefined\" && SNOW && SNOW.c && SNOW.c.value, R = GFX.R.value, f = (l, c) => Math.min(0.94, 1 / Math.max(0.001, l * c));",
    "GFX.L[0] = lr; GFX.L[1] = lg; GFX.L[2] = lb; const sc = gfxNeige(GFX.w), R = GFX.R.value, cap = 0.94 + (GFX.snow ? GFX.snR * Math.min(1, nk * GFX.snK) : 0), f = (l, c) => Math.min(cap, 1 / Math.max(0.001, l * c));")

open(path, "w", encoding="utf-8").write(s)
print("neige de nuit : posée, active par défaut · ?neigenuit=0 pour couper" if on else "neige de nuit : posée, coupée par défaut · ?neigenuit=1 pour l'activer")
