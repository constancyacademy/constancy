# V310.318 · 60 i/s, 2e passe de dessins · DESSINS INUTILES RETIRÉS, IMAGE GARDÉE (après tools/patch_v310_318_soudure.py)
#   Recensement du 23.12 à la vue du banc (−6, −413, cap au nord, de jour, pleine qualité) : 1 100 à 1 230 dessins.
#   1. Faisceaux des projecteurs du mot CONSTANCY (Mont) : de jour leur réglage vaut zéro (fusion additive, donc rien à l'écran),
#      mais les 18 faisceaux étaient dessinés quand même. Ils ne le sont plus tant que le réglage vaut zéro.
#   2. Équipages des bateaux : chaque personnage est une série d'une seule copie, jamais triée par le champ de la caméra
#      (28 dessins à la vue du banc, presque tous hors champ). Chaque personnage reçoit sa sphère englobante réelle, et le tri redevient normal.
#   3. Étincelles des balises des lieux : 10 dessins par image, champ ou pas. Sphère englobante fixe (elles montent de 0 à 14 m), tri normal.
#   4. Sapin de Noël : 43 pièces (6 étages, tronc, 12 cadeaux et leurs 24 rubans) soudées en 2.
#   5. Piscines des toits : décor fixe de chaque toit (margelles, transats, coussins) soudé par matière avant la pose des baigneurs.
#   Témoins : ?d2=0 (points 1 à 3) et ?accweld=0 (points 4 et 5).
# usage : python3 tools/patch_v310_318_dessins.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
assert s.count("const D2 = ") == 0 and s.count("function accWeld(") == 1

rep("const batches = new Map();\n",
    "const batches = new Map();\n"
    "/* V310.318 · 2e passe de dessins : ce qui ne peut rien montrer n'est plus dessiné (faisceaux du Mont à zéro, équipages des bateaux et étincelles des balises hors du champ) · ?d2=0 : comme avant */\n"
    "const D2 = { on: !/[?&]d2=0/.test(location.search) };\n")

# 1. faisceaux du Mont
rep("HOLLY.beams.forEach(b => { b.material.uniforms.k.value = nk * 0.38 * bf; });",
    "HOLLY.beams.forEach(b => { const k = nk * 0.38 * bf; b.material.uniforms.k.value = k; b.visible = k > 0 || !D2.on; /* V310.318 : à zéro (de jour, ou vu du ciel) le faisceau n'ajoute rien à l'image, il n'est plus dessiné */ });")

# 2. équipages des bateaux
rep("g.computeVertexNormals(); CROWD.hq[k] = g; }", "g.computeVertexNormals(); g.computeBoundingSphere(); /* V310.318 */ CROWD.hq[k] = g; }")
rep("im.frustumCulled = false; im.castShadow = false; im.receiveShadow = false; g.add(im); }",
    "im.frustumCulled = false; im.castShadow = false; im.receiveShadow = false; g.add(im);\n"
    "      if (D2.on) try { const bs = base.boundingSphere, M0 = new THREE.Matrix4(); im.getMatrixAt(0, M0); if (bs && isFinite(bs.radius) && bs.radius > 0) { geo.boundingSphere = new THREE.Sphere(bs.center.clone().applyMatrix4(M0), bs.radius + 0.4); im.frustumCulled = true; } } catch (e) {} /* V310.318 : une seule copie par série, sa sphère réelle (place sur le pont comprise) : hors du champ, plus de dessin */ }")

# 3. étincelles des balises
rep("spk.frustumCulled = false; grp.add(spk);",
    "spk.frustumCulled = D2.on; sg.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 7, 0), 9); /* V310.318 : elles montent de 0 à 14 m dans un rayon de 3,2 m */ grp.add(spk);")

# 4. sapin de Noël
rep("m.add(r1); m.add(r2); g.add(m); } }\n  scene.add(g); XM.g = g; stat(\"noel-sapin\");",
    "if (ACCW.on) { [r1, r2].forEach((rr, q) => { rr.position.copy(m.position); rr.rotation.y = a + q * Math.PI / 2; rr.scale.setScalar(sz); g.add(rr); }); } else { m.add(r1); m.add(r2); } g.add(m); } }\n"
    "  accWeld(g, 1); /* V310.318 : 6 étages, tronc, 12 cadeaux et 24 rubans soudés (43 pièces → 2), guirlandes et étoile inchangées */ scene.add(g); XM.g = g; stat(\"noel-sapin\");")

# 5. piscines des toits
rep("      // baigneurs : allongés sur les transats, qui discutent un verre à la main, un dans l'eau\n      const mk = (o, clip) =>",
    "      accWeld(g); /* V310.318 : décor fixe du toit soudé par matière, avant la pose des baigneurs */\n"
    "      // baigneurs : allongés sur les transats, qui discutent un verre à la main, un dans l'eau\n      const mk = (o, clip) =>")
open(p, "w", encoding="utf-8").write(s); print("ok dessins")
