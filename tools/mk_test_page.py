# Page de test locale (jamais livrée) : index.html + crochets de capture (__CAP, __LH, __SOLT) + three en local + zones construites sans attendre l'arrêt
# Usage : python3 tools/mk_test_page.py index.html /home/claude/work/t/V206t.html   (le dossier de sortie doit avoir assets → constancy/assets et node_modules/three)
import sys
src, dst = sys.argv[1], sys.argv[2]; s = open(src, encoding="utf-8").read()
cap = 'window.__CAP = () => ({ cyStart, sqStart, metStart, fireStart, rexEscStart, volStart, txStart, CY, QK, MET, VOL, FIRE, REXE, TX, SAVANE, REX, JUNGLE, UFO, TOWER, LM, metSpot, G, get carMesh() { return carMesh; }, get meMesh() { return meMesh; }, setCar: typeof setCar === "function" ? setCar : null, nearestRide, toggleCar, get COUNTRY() { return COUNTRY; }, get rentals() { return rentals; } });\nwindow.__J1 = () => ({ G, P, CINE, TX, FIRE, CT, REXE, J1S, MR: typeof MR !== "undefined" ? MR : null, CLW: typeof CLW !== "undefined" ? CLW : null, destBeacon, endMission, txEnd, fireEnd, ctEnd, rexEscEnd, endRace, toggleCar });\nwindow.__LH = () => ({ POI, LHB });\nwindow.__SOLT = () => ({ collideCar, collide0Terrain, collideProps, PROPC, SUDB });\n'
w = s.find("window.__W = "); assert w > 0; s = s[:w] + cap + s[w:]
s = s.replace("https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js", "node_modules/three/build/three.min.js").replace("https://cdn.jsdelivr.net/npm/three@0.128.0/", "node_modules/three/")
a = "if (PORTAL ? !deferGateOk() : (G.started"; assert s.count(a) == 1; s = s.replace(a, "if (false ? 0 : (false && G.started")
open(dst, "w", encoding="utf-8").write(s); print("page de test", dst)
