# V310.211b · bug 15 (gameplay de Thomas 7/12, 12:37 et 12:59) : penthouse plus grand (24 × 16 → 32 × 20 m) et fauteuil lounge écarté du jacuzzi
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = '{ y: 296, W: 24, D: 16, H: 5.8, style: "pent",'
assert s.count(a) == 1; s = s.replace(a, '{ y: 296, W: 32, D: 20, H: 5.8, style: "pent",')
b = 'mi("lounge3", W / 2 - 1.7, D / 2 - 3.7, -0.55); }'
assert s.count(b) == 1
s = s.replace(b, 'mi("lounge3", W / 2 - 1.7, (st === "pent" || st === "villa") ? D / 2 - 7.4 : D / 2 - 3.7, -0.55); } /* V310.211b : le jacuzzi occupe le coin (W/2-3.2, D/2-3.2, rayon 1,6), le fauteuil passe 2 m devant */')
open(p, "w", encoding="utf-8").write(s); print("211b ok")
