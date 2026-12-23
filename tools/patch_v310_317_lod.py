# V310.317 · correctif du Testeur (23.12 01h53, sur la 315) : erreur console « THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN » vers la Palme
#   Cause : depuis la 315, un véhicule garé à prendre est dessiné en un morceau par matériau (rmMerge). Ce morceau est une géométrie neuve de plus de 2 500 sommets :
#   le ménage mémoire (freeStatic) vide sa copie en mémoire dès son envoi à la carte graphique. Quand la version lointaine du véhicule (tlodBuild, au-delà de 80 m, ordinateur)
#   était fabriquée après ce ménage, elle copiait un tableau vide : erreur dans la console, et une version lointaine sans ce morceau.
#   Correction : chaque morceau fusionné garde la liste de ses pièces d'origine (géométries partagées du modèle, jamais vidées) et la version lointaine est refabriquée d'après elles,
#   comme en 314. Si une copie en mémoire manque quand même, le véhicule garde simplement son dessin de près (aucune version lointaine, aucune erreur). Aucune mémoire en plus.
# usage : python3 tools/patch_v310_317_lod.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
assert s.count("function tlodGeo(") == 0

rep("nm.userData.rmNew = 1;", "nm.userData.rmNew = 1; nm.userData.rmSrc = L.map(([o, Mo]) => [o.geometry, Mo]); /* V310.317 : pièces d'origine, pour la version lointaine */")
rep("const G2 = o.geometry.clone(); for (const k of Object.keys(G2.attributes))",
    "const G2 = tlodGeo(o); if (!G2) { bad = true; return; } /* V310.317 */ for (const k of Object.keys(G2.attributes))")
rep("function tlodBuild(R) {",
    "/* V310.317 · géométrie d'une pièce pour la version lointaine · un morceau fusionné d'un véhicule garé (rmMerge) est refait d'après ses pièces d'origine : sa propre copie en mémoire est vidée par le ménage (freeStatic) après l'envoi à la carte graphique, et la copier donnait « Computed radius is NaN » (Testeur 23.12) · copie en mémoire absente : null, le véhicule garde son dessin de près */\n"
    "function tlodFull(g) { const P = g && g.attributes && g.attributes.position; return !!P && (P.isInterleavedBufferAttribute || (!!P.array && P.array.length >= P.count * P.itemSize)); }\n"
    "function tlodGeo(o) { const S = o.userData.rmSrc; if (S) { try { if (S.every(q => tlodFull(q[0]))) { const gs = S.map(([g0, Mo]) => { const x = rmPlain(g0); x.applyMatrix4(Mo); return x; }), mg = THREE.BufferGeometryUtils.mergeBufferGeometries(gs); gs.forEach(x => x.dispose()); if (mg) return mg; } } catch (e) {} }\n"
    "  return tlodFull(o.geometry) ? o.geometry.clone() : null; }\n"
    "function tlodBuild(R) {")
open(p, "w", encoding="utf-8").write(s); print("ok lod")
