#!/usr/bin/env python3
"""• Multijoueur · Pont du nord construit au chargement (23.12.2026, trouvé en roulant vers le Mont Constancy)
Avant : Le pont de la voie rapide (z -400 à -640) était construit avec la zone du Mont, au 2e arrêt du joueur ou à moins de 700 m du Mont. En filant vers le nord en début de partie, la voiture roulait au-dessus de l'eau, sans pont (V310.321 et V310.323.2).
Après : Tablier, piles, glissières et lampadaires du pont sont construits avec la ville, avant l'entrée en jeu. Mêmes pièces, mêmes matériaux, même rendu (lampadaires sans halo), aucun tirage au sort déplacé.
Témoin : ?pont=0 (le pont repart avec la zone du Mont)
Usage : python3 tools/patch_multijoueur_pont.py index.html
"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
# 24.12.2026 : la barrière de la plateforme du sommet se sert de la matière des piles, partie dans buildPont (le sommet du Mont s'arrêtait là : ni barrière, ni longue-vue, ni drapeau)
PIL = '  const pillarM = new THREE.MeshLambertMaterial({ color: 0xcfcac2 }); /* barrière du sommet */\n'
if "const PNTN = {" in s:
    if PIL in s:
        print("déjà posé"); sys.exit(0)
    assert s.count("function buildMountain(r) {\n") == 1
    open(f, "w", encoding="utf-8").write(s.replace("function buildMountain(r) {\n", "function buildMountain(r) {\n" + PIL))
    print("sommet réparé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:120])
    s = s.replace(a, b)

# 1. la construction du pont sort de buildMountain, telle quelle
A = "  // voie rapide sur pont : tablier, piles, glissières, lampadaires\n"
Z = "  // route en lacets jusqu'au sommet\n"
assert s.count(A) == 1 and s.count(Z) == 1
i, j = s.index(A), s.index(Z)
corps = s[i:j]
assert 0 < len(corps) < 4000 and "HW.z0 - 2" in corps and "r(" not in corps.replace("lamp(", "").replace("addGeo(", "").replace("isWater(", "").replace("Vector", "").replace("forEach(", "").replace("LambertMaterial(", "").replace("BoxGeometry(", "").replace("Math.floor(", ""), "le pont a changé, relire"
s = s[:i] + "  if (!PNTN.fait) buildPont(); else if (PNTN.lp) { lampPos.push(...PNTN.lp); PNTN.lp = null; } /* voie rapide sur pont : voir buildPont */\n" + s[j:]
rep("function buildMountain(r) {\n", """/* • Multijoueur, 23.12.2026 : PONT DU NORD · construit au chargement avec la ville, plus avec la zone du Mont (la voiture roulait au-dessus de l'eau) · témoin ?pont=0 */
const PNTN = { on: !/[?&]pont=0(&|$)/.test(location.search), fait: false };
/* les lampadaires du pont restent des pièces fixes sans halo, comme avant : ils n'entrent dans lampPos qu'avec la zone du Mont */
function buildPont() { PNTN.fait = true; const lb = LAMPI.built, n0 = lampPos.length; LAMPI.built = true;
""" + corps + """  LAMPI.built = lb; if (!lb) PNTN.lp = lampPos.splice(n0);
}
function buildMountain(r) {
""" + PIL)
# 2. appelée au chargement, juste avant que la zone du Mont soit mise en attente
rep('if (DEFER.on) { makeTrail(); DEFER.q.push(["mont", ', 'if (DEFER.on) { if (PNTN.on) { const t0 = performance.now(); try { buildPont(); } catch (e) { console.warn("pont", e); } PNTN.ms = performance.now() - t0; } makeTrail(); DEFER.q.push(["mont", ')
# 3. ses solides sont posés comme ceux des zones
rep('["mont", () => buildMountain, v => buildMountain = v],', '["mont", () => buildMountain, v => buildMountain = v], ["pont", () => buildPont, v => buildPont = v],')
open(f, "w", encoding="utf-8").write(s)
print("posé")
