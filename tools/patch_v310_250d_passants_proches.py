# V310.250d · passant collé à la caméra (Expert 12/12 13h40 : « grosse tache blanche collée à la caméra à 23 s », formes plates saumon devant la voiture au doigt)
# camShield (249b) ne cachait un objet que si la caméra était DEDANS (+25 cm) · maintenant : passant à moins de 1 m de la caméra, voiture de la circulation à moins de 40 cm → pas dessiné pour l'image
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('const test = (m, r) => {', 'const test = (m, r, mg = 0.25) => {')
rep('e = 0.25 / Math.max(0.2, m.scale.x || 1);', 'e = mg / Math.max(0.2, m.scale.x || 1);')
rep('for (const a of traffic) if (a && a.mesh) test(a.mesh, 8);', 'for (const a of traffic) if (a && a.mesh) test(a.mesh, 8, 0.4);')
rep('for (const q of peds) if (q && q.mesh) test(q.mesh, 2); for (const W of WALKERS) if (W && W.h) test(W.h, 2);', 'for (const q of peds) if (q && q.mesh) test(q.mesh, 3, 1.0); for (const W of WALKERS) if (W && W.h) test(W.h, 3, 1.0); /* V310.250d */')
open(p, "w", encoding="utf-8").write(s); print("250d ok")
