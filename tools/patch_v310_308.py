# V310.308 : 60 i/s (suite) · flamboyants allégés au-delà de 60 m en gardant leurs fleurs intactes (9 039 triangles au lieu de 13 964)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
rep('VEG.royal.lo = 1; /* le flamboyant garde son modèle complet : ses fleurs rouges ne tiennent pas en version allégée */', 'VEG.royal.lo = 1; VEG.flam.lo = 1; /* V310.308 : flamboyant allégé seulement dans ses feuilles et branches, fleurs gardées entières */')
if 'const GAME_V = "310.307.1";' in s: s = s.replace('const GAME_V = "310.307.1";', 'const GAME_V = "310.308";')
open(p, "w", encoding="utf-8").write(s); print("ok")
