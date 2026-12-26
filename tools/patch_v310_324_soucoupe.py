#!/usr/bin/env python3
"""V310.324 · Soucoupe volante (Thomas, 24.12.2026 : « des fois, ça ne marche pas… on ne monte pas, on ne voit pas la transition… on reste au même endroit avec le même visuel »)
1. À pied en vue « dans les yeux », la caméra des yeux passait avant celle du trajet : l'image restait sur place jusqu'à la dépose.
2. Monter en voiture pendant l'arrivée de la soucoupe (ou l'appeler en montant) la faisait partir sans le joueur.
Témoin : ?soucoupe=0. Usage : python3 tools/patch_v310_324_soucoupe.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "UFO_OK" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep('function callUfo() {\n  if (!G.onFoot || G.ufoRide || UFO.st || G.mode !== "play") { const why = !G.onFoot ?', '''const UFO_OK = !/[?&]soucoupe=0/.test(location.search); /* V310.324 */
/* le trajet s'arrête proprement si le joueur n'est plus à pied : la soucoupe repart, tout est remis en place */
function ufoStop() { const U = UFO, p = U.mesh.position; ufoSound(false); U.beam.visible = false; (U.crew || []).forEach(a => { a.visible = false; if (a.userData.bub) a.userData.bub.visible = false; }); if (U.dome) { U.dome.material.opacity = 0.85; U.dome.material.emissive.setHex(0x2a8aa8); } if (meMesh && meMesh.parent === U.mesh) { scene.add(meMesh); setClip(meMesh, null); resetPose(); } G.ufoRide = null; U.leave = { t: 0, x: p.x, y: p.y, z: p.z }; stat("ovni-annule"); }
function callUfo() {
  const mt = UFO_OK && !!(G.entering || G.saut); if (!G.onFoot || mt || G.ufoRide || UFO.st || G.mode !== "play") { if (mt) { stat("ovni-refus-montee"); help("<b>Sors de ton véhicule</b> pour appeler l'OVNI.", 3); return; } const why = !G.onFoot ?''')
rep('const R = G.ufoRide, U = UFO; R.t += dt; U.mesh.visible = true; ufoAliens();', 'if (UFO_OK && !G.onFoot) return ufoStop(); const R = G.ufoRide, U = UFO; R.t += dt; U.mesh.visible = true; ufoAliens();')
rep('  if (G.mode !== "play" || G.entering || G.saut) return;\n  if (!G.onFoot) {', '  if (G.mode !== "play" || G.entering || G.saut || (UFO_OK && G.ufoRide)) return;\n  if (!G.onFoot) {')
rep('const fpvFoot = follow && G.fpv && G.onFoot && !G.entering && !G.saut && meMesh;', 'const fpvFoot = follow && G.fpv && G.onFoot && !G.entering && !G.saut && !(UFO_OK && G.ufoRide) && meMesh;')
open(f, "w", encoding="utf-8").write(s)
print("posé")
