# V310.239e · recette 239 : « mergeBufferGeometries() failed » (36 fois, absent de la 237) · cause : les couleurs dans les sommets (237a) mettent dans un même lot des géométries de matériaux différents, certaines avec coordonnées de texture ou indices, d'autres sans → le lot entier n'était pas fusionné (décor manquant) · le lot tient compte maintenant des attributs de chaque géométrie
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.239e" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('  let B = batches.get(ck); if (!B) { B = { mat, list: [] }; batches.set(ck, B); }\n  B.list.push(g);\n}',
    '  const ck2 = mat.userData && mat.userData.vcol ? ck + "|" + Object.keys(g.attributes).sort().join(",") + (g.index ? "|i" : "|n") : ck; /* V310.239e : lots compatibles */\n  let B = batches.get(ck2); if (!B) { B = { mat, list: [] }; batches.set(ck2, B); }\n  B.list.push(g);\n}')
open(f, "w", encoding="utf-8").write(s); print("V310.239e appliqué", f)
