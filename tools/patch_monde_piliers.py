# • Développeur · Monde · un pilier du Périphérique de Constancy Sud tombait au milieu de la route d'entrée de l'aéroport, vers (0, 1305), et arrêtait la voiture
# Chaque pilier de viaduc qui tombe sur une chaussée au sol glisse le long de son tablier jusqu'au bas-côté le plus proche (18 m au plus). Les autres ne bougent pas.
# usage : python3 tools/patch_monde_piliers.py index.html (après patch_monde_routes.py)
# témoin : ?routes=0 remet les piliers d'avant
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "function pilOff(" in s: print("déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
assert "const RTE = {" in s, "patch_monde_routes.py d'abord"
rep("function buildInterchange() {", '''/* • Monde · pilier hors des chaussées : distance au bord de la route la plus proche, puis le point libre le plus proche le long du tablier · ?routes=0 = avant */
function pilRoad(x, z) { let b = 1e9; for (const Q of RDX.list) for (let i = 1; i < Q.P.length; i++) { const a = Q.P[i - 1], c = Q.P[i], vx = c[0] - a[0], vz = c[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * vx + (z - a[1]) * vz) / (vx * vx + vz * vz || 1))), d = Math.hypot(a[0] + vx * t - x, a[1] + vz * t - z) - Q.w / 2; if (d < b) b = d; } return b; }
function pilOff(S, i) { if (!RTE.on || !RDX.list || pilRoad(S[i][0], S[i][1]) > 1.6) return i; for (let k = 1; k < 40; k++) for (const j of [i + k, i - k]) if (j > 0 && j < S.length - 1 && S[j][2] >= 4.2 && Math.hypot(S[j][0] - S[i][0], S[j][1] - S[i][1]) <= 18 && pilRoad(S[j][0], S[j][1]) > 2.6) return j; return i; }
function buildInterchange() {''')
rep("|| S[i][2] < 4.2) continue; acc = 0;\n      const p = S[i], a = S[i - 1], b = S[i + 1], hd", "|| S[i][2] < 4.2) continue; acc = 0;\n      const j = pilOff(S, i), p = S[j], a = S[j - 1], b = S[j + 1], hd")
open(p, "w", encoding="utf-8").write(s); print("posé")
