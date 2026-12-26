# • Réalisateur · 23.12.2026 · Carte 3D : jamais de vue à l'intérieur de la voiture pendant la carte ni pendant la descente
# Usage : python3 tools/patch_realisateur_descente.py index.html · témoin ?descente=0
import sys
p = sys.argv[1]
s = open(p, encoding="utf8").read()
if "const DSC = " in s:
    print("déjà posé")
    raise SystemExit
a = "const M3 = { x: 0, z: 0, d: 600, yaw: 0,"
assert s.count(a) == 1
neuf = """/* V310.323 (Thomas, 23.12 18h36 : « quand j'ai cliqué sur Fermer […] du trajet du haut du ciel jusqu'en bas, j'étais à l'intérieur de la voiture ») · le tableau de bord est accroché à la caméra et la carte ne le cachait pas · pendant la carte et la descente : habitacle caché, voiture et perso visibles, l'habitacle ne revient qu'une fois la caméra arrivée au siège · témoin ?descente=0 */
const DSC = { d: new THREE.Vector3(), on: false };
if (!/[?&]descente=0/.test(location.search)) { const uc = updateCamera; updateCamera = function (dt, follow) {
  uc(dt, follow); const map = G.mode === "map" && G.map3d; if (!map && !(M3.outT > 0 && M3.outP)) { DSC.on = false; return; } if (!G.fpv) return; DSC.on = true;
  if (!map) { const o = G.onFoot ? G.me : G.car; if (camera.position.distanceTo(DSC.d.set(o.x, (G.onFoot ? 1.9 : 1.4) + (G.onFoot ? (o.lvl != null ? o.lvl : GH(o.x, o.z)) : isPlane(G.ride.kind) ? (o.alt || 0) : (o.jy != null ? o.jy : GH(o.x, o.z))), o.z)) < (G.onFoot ? 1.2 : isPlane(G.ride.kind) ? 6 : 2.6)) return; }
  [cockpit, pCockpit, NCK].forEach(o => { if (o) o.visible = false; }); vinHide(); fpHands(false, dt); ["tankOv", "cockpitOv", "cockpitTop"].forEach(k => { const e = $(k); if (e) e.style.display = "none"; });
  if (!G.onFoot && carMesh) carMesh.visible = true; else if (G.onFoot && meMesh && !G.inside) meMesh.visible = true; }; }
"""
s = s.replace(a, neuf + a)
open(p, "w", encoding="utf8").write(s)
print("posé")
