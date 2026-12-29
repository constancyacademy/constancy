#!/usr/bin/env python3
# • Graphiste · PEAU1 : la peau du joueur garde sa couleur la nuit. python3 tools/patch_graphiste_peau.py index.html
# ALLUMÉ avec --actif, à utiliser pour la pose : python3 tools/patch_graphiste_peau.py index.html --actif (rejouable, change aussi un index déjà posé). Témoin : ?peau1=0.
# Choix technique (coordinateur, 27.12.2026) : n'attend plus Thomas. Contrôle du • Testeur avant toute mise en ligne.
# La lumière magenta de la nuit garde sa force sur la peau du joueur et perd 85 % de sa teinte. Vêtements, passants, clients et décor inchangés.
# 0 dessin, 0 triangle, 0 texture en plus : tout est dans hqCloth, le shader du corps habillé.
import sys
path = sys.argv[1]; on = 1 if '--actif' in sys.argv else 0
s = open(path, encoding='utf-8').read()
D = '/* PEAU1:debut */ const PEAU1 = (() => { const m = /[?&]peau1=([01])/.exec(location.search); return m ? +m[1] : %d; })(); /* PEAU1:fin */\n'
if 'PEAU1:debut' in s:
    neuf = s.replace(D % (1 - on), D % on)
    assert D % on in neuf, 'bloc PEAU1 inconnu'
    if neuf == s: print('PEAU1 : déjà posé'); sys.exit(0)
    open(path, 'w', encoding='utf-8').write(neuf); print('PEAU1 : défaut passé à', on); sys.exit(0)
def r(a, b):
    global s
    n = s.count(a); assert n == 1, (n, a[:70]); s = s.replace(a, b)
r('function hqCloth(sh) {\n', D % on + 'function hqCloth(sh) {\n')
r('uniform vec3 cShirt, cPants, cShoes, cPrint, cSkin; uniform vec4 cCut;\\n"', 'uniform vec3 cShirt, cPants, cShoes, cPrint, cSkin; uniform vec4 cCut; uniform float cPeau; float pkS = 0.0;\\n"')
r('    if (cl.x >= 0.0) {\n      if (cCut.z < 0.5 && cl == cShirt', '    pkS = cl.x < 0.0 ? cPeau : 0.0;\n    if (cl.x >= 0.0) {\n      if (cCut.z < 0.5 && cl == cShirt')
r('"#include <roughnessmap_fragment>\\n roughnessFactor = 0.62;");\n}', '"#include <roughnessmap_fragment>\\n roughnessFactor = 0.62;");\n'
  '  const a0 = "vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse";   /* PEAU1 : la lumière reçue par la peau garde sa force, pas sa teinte */\n'
  '  if (sh.fragmentShader.indexOf(a0) >= 0) sh.fragmentShader = sh.fragmentShader.replace(a0, "if (pkS > 0.0) { vec3 pkD = max(diffuseColor.rgb, vec3(0.02)), pkL = (reflectedLight.directDiffuse + reflectedLight.indirectDiffuse) / pkD; reflectedLight.directDiffuse = pkD * mix(pkL, vec3(dot(pkL, vec3(0.34, 0.46, 0.2))), pkS); reflectedLight.indirectDiffuse = vec3(0.0); }\\n " + a0);\n}')
r('cSkin: { value: sk.tint },\n', 'cSkin: { value: sk.tint }, cPeau: { value: o.player && PEAU1 ? 0.85 : 0 },\n')
open(path, 'w', encoding='utf-8').write(s); print('PEAU1 : posé, défaut', on)
