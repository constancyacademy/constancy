# V310.310.1 · correctifs du Testeur (21.12 23h12) sur la 310
#   · nœud de Noël de la voiture vedette du piédestal : la hauteur se mesure sur la carrosserie seule (faisceaux transparents ou additifs et morceaux à plus de 4 m ignorés), garde-fou 0,5 à 3,5 m sinon 1,4 m
#   · traces de pneus sur route surélevée (tarmac de l'aéroport, ponts) : posées au niveau du sol quand il dépasse 0,3 m, inchangé ailleurs
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep("const bb = new THREE.Box3().setFromObject(c); c.userData.bowDy = isFinite(bb.max.y) ? bb.max.y - c.position.y - 0.03 : 1.4; }",
    "const bb = new THREE.Box3(), b1 = new THREE.Box3(); c.updateMatrixWorld(true); c.traverse(o => { if (!o.isMesh || !o.geometry) return; if ([].concat(o.material).some(mt => mt && (mt.transparent || mt.blending === THREE.AdditiveBlending))) return; b1.setFromObject(o); if (!b1.isEmpty() && b1.max.y - c.position.y < 4) bb.union(b1); }); const dy = isFinite(bb.max.y) ? bb.max.y - c.position.y - 0.03 : 1.4; c.userData.bowDy = dy > 0.5 && dy < 3.5 ? dy : 1.4; }")
rep("gy = offT && !onRoad ? GH(c.x, c.z) + 0.05 : 0.04;",
    "gy = offT && !onRoad ? GH(c.x, c.z) + 0.05 : (onRoad ? (GH(c.x, c.z) > 0.3 ? GH(c.x, c.z) + 0.04 : 0.04) : 0.04);")
rep('const GAME_V = "310.310";', 'const GAME_V = "310.310.1";')
open(p, "w", encoding="utf-8").write(s); print("ok")
