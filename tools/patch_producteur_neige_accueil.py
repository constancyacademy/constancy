# V310.323 · • Producteur · Neige déjà au sol, sans fondu (retour de Thomas du 23.12.2026 à 19h26 : « C'est d'un coup que la neige, elle se met au sol »)
#   L'accueil et la première image étaient déjà blancs depuis la V310.309 (SNOW.i0). Ce qui restait : En sortant d'un bâtiment, le blanc montait en 2 à 3 secondes sous les yeux du joueur.
#   Maintenant : Blanc complet dès la première image dehors, sol nu dès la première image dedans. 0 dessin en plus. Coupure : ?neigenette=0
# usage : python3 tools/patch_producteur_neige_accueil.py index.html · rejouable
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "neigenette=0" in s: print("neige nette : déjà en place"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:110]); s = s.replace(a, b)
rep("if (!SNOW.i0) { SNOW.i0 = 1; SNOW.k = t; }",
    "if (!SNOW.i0) { SNOW.i0 = 1; SNOW.k = t; } if (SNOW.t1 !== t) { SNOW.t1 = t; if (SNOW.net == null) SNOW.net = !/[?&]neigenette=0/.test(location.search); if (SNOW.net) SNOW.k = t; } /* V310.323 : jamais de fondu entre dedans et dehors */")
open(p, "w", encoding="utf-8").write(s); print("neige nette : posé")
