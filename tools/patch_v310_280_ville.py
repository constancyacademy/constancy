# V310.280 · liste C de Thomas : « archipel séparé de la plage »
# Le grand plan de sable de la plage (1 340 m de côté) restait au-dessus de la mer côté ouest : une dalle de sable carrée, à bords droits, reliait la plage à l'archipel.
# · au-delà du rivage côté ouest (x < -HALF), le sable plonge sous l'eau : la plage s'arrête à son rivage arrondi, l'archipel est séparé par la mer
# Usage : python3 tools/patch_v310_280_ville.py entree.html sortie.html
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

rep('const x = sp.getX(k), z = -sp.getY(k), h = beachH(x, z); sp.setZ(k, h + 0.05); const e = shoreE(x, z) - shoreEdge(x, z),',
    'const x = sp.getX(k), z = -sp.getY(k), e = shoreE(x, z) - shoreEdge(x, z), h = x < -HALF && e > 24 ? Math.min(beachH(x, z), -2.5 - Math.min(4, (e - 24) / 10)) : beachH(x, z); sp.setZ(k, h + 0.05); /* V310.280 : archipel séparé de la plage */ const')
open(dst, "w", encoding="utf-8").write(s)
print("ok archipel")
