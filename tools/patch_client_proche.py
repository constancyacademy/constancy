# V310.152 (expert jeu, 2/12) · LE CLIENT PLUS PROCHE (fuite n°1 : 49 % des arrivées CrazyGames entrent en jeu sans jamais livrer)
# Plateformes seulement, 1re livraison seulement : client remplacé UNE fois par un client à 35-100 m devant le joueur
# s'il ne s'en est pas rapproché d'au moins 40 % en 60 s, ou s'il est encore à plus de 45 m après 110 s.
# Usage : python3 tools/patch_client_proche.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "R3A.on = true; r3Ban(true); const g = r3Arrow(), o = target(), dd = Math.hypot(M.dx - o.x, M.dz - o.z);"
b = a + " r3Closer(M, o, dd);"
assert s.count(a) == 1, "site guide"; s = s.replace(a, b)
a = "function r3Pulse(on) {"
f = ("function r3Closer(M, o, dd) { /* V310.152 (expert jeu, 2/12) : le client plus proche, une seule fois */ if (M.closer) return; const nw = performance.now(); if (M.d0 == null) { M.d0 = dd; M.t0 = nw; return; } if (M.cNext && nw < M.cNext) return; const el = (nw - M.t0) / 1000; let why = 0; if (el > 60 && dd > M.d0 * 0.6) why = 60; else if (el > 110 && dd > 45) why = 110; if (!why) return; "
     "const c = G.onFoot ? G.me : G.car; if (!(j1Front(c, 35, 100) || j1Front(c, 35, 160))) { M.cNext = nw + 10000; return; } M.closer = why; M.dx = G.j1F[0]; M.dz = G.j1F[1]; destBeacon.position.set(M.dx, 0, M.dz); destBeacon.visible = true; R3A.t = 0; R3A.n = 0; R3A.i0 = nw; try { sfx.ping(); } catch (e) {} try { navigator.vibrate && navigator.vibrate(14); } catch (e) {} setTimeout(routeBills, 400); stat(\"r3-client-proche-\" + why + \"s\"); }\n")
assert s.count(a) == 1, "site r3Pulse"; s = s.replace(a, f + a)
open(p, "w", encoding="utf-8").write(s); print("OK", p)
