#!/usr/bin/env python3
# • Graphiste · feux tricolores sur téléphone (23.12.2026)
# Les 2 028 lentilles des feux (disque de 16 côtés) et leurs 2 028 halos (disque de 18 côtés) sont dessinés à chaque image, dans toute la ville.
# Sur appareil tactile : lentilles à 8 côtés, halos à 10. Écart au cercle : moins d'un pixel pour un feu à 10 m sur un écran de 390 pixels de haut.
# 32 448 triangles de moins par image, aucun dessin en plus. Témoins : ?feuxtel=0 coupe · ?feuxtel=1 force (ordinateur).
# Usage : python3 tools/patch_graphiste_feux_telephone.py index.html      (rejouable, indépendant de mes autres scripts)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
if 'tlTel' in s: print('déjà posé'); sys.exit(0)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)
rep('const lens = new THREE.CircleGeometry(0.16, 16), N = (NB - 1) * (NB - 1) * 2 * 2 * 3;',
    '/* • Graphiste · téléphone : lentilles des feux à 8 côtés et halos à 10 (2 028 de chaque, dessinés à chaque image) · 32 448 triangles de moins · ?feuxtel=0 coupe, ?feuxtel=1 force */\n'
    '  const tlTel = /[?&]feuxtel=1/.test(location.search) || (typeof PHONE !== "undefined" && !!PHONE && !/[?&]feuxtel=0/.test(location.search));\n'
    '  const lens = new THREE.CircleGeometry(0.16, tlTel ? 8 : 16), N = (NB - 1) * (NB - 1) * 2 * 2 * 3;')
rep('TL.halo = new THREE.InstancedMesh(new THREE.CircleGeometry(0.4, 18),', 'TL.halo = new THREE.InstancedMesh(new THREE.CircleGeometry(0.4, tlTel ? 10 : 18),')
open(p, 'w', encoding='utf-8').write(s); print('posé')
