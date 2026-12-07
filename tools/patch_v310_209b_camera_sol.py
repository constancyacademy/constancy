#!/usr/bin/env python3
"""V310.209b · LA CAMÉRA NE RENTRE PLUS DANS LE SOL (bug 2 du gameplay de Thomas, 7/12 16h49, 4:52 à 5:22 : sommet des Hauts de Pins)
La caméra derrière le joueur ne vérifiait le sol que sous le joueur et sous sa cible : en pente raide, pendant qu'elle glissait vers sa place,
elle passait sous le relief. Elle lit maintenant aussi le sol (ou le tablier) juste sous elle et reste 0,6 m au-dessus. Intérieurs et bateaux : inchangé.
Usage : python3 tools/patch_v310_209b_camera_sol.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html"); s = p.read_text(encoding="utf-8")
old = '  cy = Math.max(cy, gy + 0.55); if (camera.position.y < gy + 0.5) camera.position.y = gy + 0.5;'
new = '  cy = Math.max(cy, gy + 0.55); if (camera.position.y < gy + 0.5) camera.position.y = gy + 0.5;\n  if (!G.inside && !onBoat) { let gc = gy; try { gc = lvlGH(camera.position.x, camera.position.z, lvl); } catch (e) {} if (isFinite(gc) && camera.position.y < gc + 0.6) camera.position.y = gc + 0.6; } /* V310.209b (bug 2 de Thomas : la caméra entrait dans le relief au sommet des Hauts de Pins) : le sol juste sous la caméra compte aussi */'
assert s.count(old) == 1; s = s.replace(old, new); p.write_text(s, encoding="utf-8"); print("OK V310.209b")
