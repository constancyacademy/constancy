#!/usr/bin/env python3
"""• Multijoueur · Route du Mont Constancy dégagée (23.12.2026, trouvé en roulant la fuite à deux jusqu'au drapeau)
Avant : 14 rochers et arbres sur la chaussée de la montagne, 4 en plein milieu, plus 2 sur le chemin de l'est et 1 palmier sur la rampe de la voie rapide (depuis « obstacles solides », ils arrêtent la voiture net),
et la chaussée n'était reconnue que par ronds de 7 m tous les 12 à 36 m : entre deux ronds, le jeu croyait la voiture dans l'herbe (ralentie, « Trop raide pour cette voiture »).
Après : les obstacles glissent sur le bas-côté (mêmes tirages, rien ne disparaît), la route est reconnue et peinte sur toute sa longueur.
À passer APRÈS tools/patch_monde_routes_degagees.py. Témoin : ?montagne=0
Usage : python3 tools/patch_multijoueur_montagne.py index.html
"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const MRX = {" in s:
    print("déjà posé"); sys.exit(0)
assert "const RTC = {" in s, "passer d'abord tools/patch_monde_routes_degagees.py"

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:120])
    s = s.replace(a, b)

# 1. vraie distance à l'axe de la route en lacets (segment par segment, et plus un point sur deux)
rep("function nearMRoad(x, z) {", """/* • Multijoueur, 23.12.2026 : ROUTE DU MONT · nearMRoad (un point sur deux) reste pour les tirages du décor, qui ne bouge pas · mRoadX = vraie distance à l'axe · témoin ?montagne=0 */
const MRX = { on: !/[?&]montagne=0/.test(location.search) };
function mRoadX(x, z) { const n = nearMRoad(x, z); if (!MRX.on || n > 30) return n; /* deux points voisins sont à 36 m au plus */ let b = 1e9; for (let k = 1; k < MROAD.length; k++) { const p = MROAD[k - 1], dx = MROAD[k][0] - p[0], dz = MROAD[k][1] - p[1], ax = x - p[0], az = z - p[1]; let t = (ax * dx + az * dz) / (dx * dx + dz * dz); t = t < 0 ? 0 : t > 1 ? 1 : t; const u = ax - dx * t, v = az - dz * t, d = u * u + v * v; if (d < b) b = d; } return Math.sqrt(b); }
function nearMRoad(x, z) {""")
# 2. la chaussée : conduite, peinture du sol de près et de loin, obstacles mesurés sur les objets
rep("nearMRoad(c.x, c.z) < 7", "mRoadX(c.x, c.z) < 7")
rep("const rd = nearMRoad(x, z); if (rd < 6.5) c = ", "const rd = mRoadX(x, z); if (rd < 6.5) c = ")
rep("const rd = nearMRoad(x, z); if (rd < 6.5) return ", "const rd = mRoadX(x, z); if (rd < 6.5) return ")
rep("nearMRoad(cx, cz) < rr + 4", "mRoadX(cx, cz) < rr + 4")
# 3. la montagne et le chemin de l'est entrent dans les routes dégagées
rep("const h = new Map(), L = RDX.ready ? ", "const h = new Map(), L = (MRX.on ? [[MROAD, 13], [PATHS[0], 5]] : []).concat(RDX.ready ? ")
rep("RTE.add.map(D => [crPts(D.K, 4), D.w]));", "RTE.add.map(D => [crPts(D.K, 4), D.w])));")
rep("if (!(Math.abs(dy) < 6)) dy = 0;", "if (!(Math.abs(dy) < (MRX.on && Math.hypot(x - MT.x, z - MT.z) < MT.R * 1.15 ? 25 : 6))) dy = 0;")
# 4. forêts semées par région : même tirage, posées sur le bas-côté
rep("buckets.get(key).list.push([x, (CONT.on ? landH(x, pkgTree(x, z)) : h) - 0.2, pkgTree(x, z),", "const zp = pkgTree(x, z), cote = MRX.on ? RTC.side(x, zp, 1.2, 2.4) : null, xq = cote ? cote[0] : x, zq = cote ? cote[1] : zp; buckets.get(key).list.push([xq, (CONT.on ? landH(xq, zq) : h) - 0.2, zq,")
# 5. un palmier planté sur la rampe de la voie rapide du nord : sur le bord
rep("if (underDeck(x, z, 3)) return; { const q = RTC.side(x, z, 0.5, 1.4);", "if (underDeck(x, z, 3)) return; if (MRX.on && onHighway(x, z)) { const nx = HW.x + (x < HW.x ? -10 : 10); y0 += GH(nx, z) - GH(x, z); x = nx; } { const q = RTC.side(x, z, 0.5, 1.4);")
open(f, "w", encoding="utf-8").write(s)
print("posé")
