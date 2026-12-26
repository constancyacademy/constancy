#!/usr/bin/env python3
# • Graphiste · BRAS1 : matière de peau du bras de la clim. python3 tools/patch_graphiste_bras.py index.html
# À passer APRÈS tools/patch_producteur_bras_clim.py. Rejouable (« déjà posé »). Fichier : assets/3d/bras_clim.glb.
# 1. La texture du GLB est lue telle quelle, comme toutes celles du jeu (sinon la peau vire à l'orange).
# 2. La nuit, la lumière magenta de la ville garde sa force mais perd 85 % de sa teinte sur la main (sinon la peau vire au rouge vif). Seul ce bras est concerné.
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
if 'BRAS1:peau' in s: print('déjà posé'); sys.exit(0)
def r(a, b):
    global s
    n = s.count(a); assert n == 1, (n, a[:70]); s = s.replace(a, b)
r('  /* le bras passe devant le tableau de bord, mais ses doigts', '  /* BRAS1:peau */ [mat.map].forEach(t => { if (t) { t.encoding = THREE.LinearEncoding; t.anisotropy = 4; t.needsUpdate = true; } }); if (mat.normalMap) mat.normalScale.set(1.5, 1.5);\n  /* le bras passe devant le tableau de bord, mais ses doigts')
r('gl_Position.z = gl_Position.z * 0.02 - gl_Position.w * 0.975;"); };', 'gl_Position.z = gl_Position.z * 0.02 - gl_Position.w * 0.975;"); const a0 = "vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse"; if (sh.fragmentShader.indexOf(a0) >= 0) sh.fragmentShader = sh.fragmentShader.replace(a0, "vec3 bcD = max(diffuseColor.rgb, vec3(0.02)), bcL = (reflectedLight.directDiffuse + reflectedLight.indirectDiffuse) / bcD; float bcY = dot(bcL, vec3(0.34, 0.46, 0.2)); reflectedLight.directDiffuse = bcD * mix(bcL, vec3(bcY), 0.85); reflectedLight.indirectDiffuse = vec3(0.0);\\n " + a0); };')
open(p, 'w', encoding='utf-8').write(s); print('posé')
