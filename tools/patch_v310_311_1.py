# V310.311.1 · ESSAI, pas validée = V310.310.1 + le seul gain 1 de la 311 (qualité automatique dès 58 i/s au lieu de 52, cran gardé s'il ramène à 59 i/s)
#   · seule différence avec la 310.310.1 : ce seuil, pour que la mesure côte à côte sur l'iMac soit valable (Directeur 21.12 23h11)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep(": 52) ? (PF.bad || 0) + 1 : 0;", ": 58) ? (PF.bad || 0) + 1 : 0;")
rep("if (fps < T0.f * 1.08) {", "if (fps < Math.min(T0.f * 1.08, 59)) {")
rep('const GAME_V = "310.310.1";', 'const GAME_V = "310.311.1";')
open(p, "w", encoding="utf-8").write(s); print("ok")
