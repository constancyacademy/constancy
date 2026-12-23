#!/usr/bin/env python3
# • Graphiste · La mer découpée [Sol vert noir par à-coups quand le halo est allumé]
# usage : python3 tools/patch_graphiste_mer_decoupee.py index.html   (rejouable, indépendant de mes autres scripts)
#
# Défaut (signalé par le • Développeur · Multijoueur le 23.12.2026, téléphone émulé, présent depuis la 307 au moins) :
#   quand l'image passe par le halo (cible de rendu du composeur), le sol près de la caméra devient vert noir par à-coups.
# Cause : la mer est une seule dalle de 26 km en 2 triangles, recentrée sur la caméra. Sa profondeur, interpolée sur des
#   triangles aussi grands, manque de précision juste devant la caméra : elle passe devant la dalle du sol, 55 cm plus haut.
#   Preuve sur une image sombre figée : mer cachée → sol normal · mer découpée (4, 16, 64 ou 128 segments) → sol normal ·
#   mer d'origine remise → sol sombre à nouveau.
# Correctif : même dalle, mêmes dimensions, même matière, découpée en 64 × 64 (8 192 triangles au lieu de 2, un seul dessin).
#   Aucune couleur ni teinte touchée. Témoin : ?merfine=0 remet la dalle en 2 triangles.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
if "merSeg" in s:
    print("mer découpée : déjà posé"); sys.exit(0)
a = "sea = new THREE.Mesh(new THREE.PlaneGeometry(26000, 26000), new THREE.ShaderMaterial({"
if s.count(a) != 1:
    print("mer découpée : ancre introuvable (%d)" % s.count(a)); sys.exit(1)
b = ("const merSeg = /[?&]merfine=0/.test(location.search) ? 1 : 64; /* • Graphiste, 23.12.2026 : dalle de la mer découpée en 64 × 64 · en 2 triangles de 26 km, "
     "sa profondeur manquait de précision devant la caméra dans la cible du halo et elle passait par à-coups devant la dalle du sol (sol vert noir) · ?merfine=0 : comme avant */\n"
     "  sea = new THREE.Mesh(new THREE.PlaneGeometry(26000, 26000, merSeg, merSeg), new THREE.ShaderMaterial({")
s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s)
print("mer découpée : posé")
