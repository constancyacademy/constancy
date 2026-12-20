# V310.309.2 · refus du Testeur (20.12 17h51) : surface cyan sous la voiture dans le rêve (teinte anti-rose + clair de lune de la 309.1) → retour à la teinte de neige de la 309, validée au départ
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('SNOW.c.value.setRGB(0.92 - 0.42 * nk, 0.94 - 0.14 * nk, 0.97 - 0.3 * nk); SNOW.e.value.setRGB(0.1 * nk, 0.12 * nk, 0.17 * nk); /* V310.309.1 : moins mauve sous les néons */',
    'SNOW.c.value.setRGB(0.92 - 0.3 * nk, 0.94 - 0.27 * nk, 0.97 - 0.17 * nk); SNOW.e.value.setRGB(0, 0, 0); /* V310.309.2 : teinte de la 309 (la 309.1 bleuissait le sol du rêve) */')

# SURFACE SOUS LA VOITURE DU RÊVE : la flaque de lumière cyan de la Constancy City (plan de 15 × 18 m) passait sous le sol en pente et se coupait net (bloc bleu-vert de la 308.2, cyan sur la neige)
#   → flaque 45 % plus petite et bien plus discrète sur la neige
rep('pool.renderOrder = 2; fx.add(pool); U.pool = pm;', 'pool.renderOrder = 2; pool.scale.set(0.55, 0.55, 1); fx.add(pool); U.pool = pm; /* V310.309.2 */')
rep('U.pool.opacity = (0.05 + 0.16 * nk) * (0.9 + 0.1 * Math.sin(T * 1.7));', 'U.pool.opacity = (0.05 + 0.16 * nk) * (0.9 + 0.1 * Math.sin(T * 1.7)) * (typeof SNOW !== "undefined" ? 1 - 0.7 * SNOW.k : 1); /* V310.309.2 */')
rep('const GAME_V = "310.309.1";', 'const GAME_V = "310.309.2";')
open(p, "w", encoding="utf-8").write(s); print("ok")
