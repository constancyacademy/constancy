# complète une page déjà instrumentée (outils d'essai du jeu) avec ce que demandent tests/duo_engins.js, duo_habits.js et duo_nouveau.js
# usage : python3 tools/duo/page_essai.py duo.html · à poser après window.__DUO = () => DUO et window.__EXT
import sys
p = sys.argv[1]; s = open(p,encoding='utf-8').read()
a='window.__DUO = () => DUO;'; i=s.index(a)+len(a)
s=s[:i]+(''' window.__monte = (id, x, z, h, alt) => { const v = VEH.find(q => q.id === id); if (carMesh) scene.remove(carMesh); if (v) { carMesh = vehMesh(v); G.ride = { kind: v.kind, mine: v.id }; } else if (id === "own") { carMesh = makeCar(CARS.find(q => q.id === P.car)); G.ride = { kind: "own" }; } else if (RIDES[id]) { carMesh = makeRide(id); G.ride = { kind: id }; } else { carMesh = makeCar({ id: "trafic", color: 0x2fa8ff }, { model: id, keepPaint: !/car_city|car_suv|car_sport/.test(id) }); G.ride = { kind: "voiture" }; } scene.add(carMesh); G.onFoot = false; const c = G.car; c.x = x; c.z = z; c.h = h || 0; c.v = 0; c.s = 0; c.alt = alt || 0; c.pitch = 0; c.roll = 0; c.jy = null; c.vh = null; c._lx = c._lz = null; G.snapCam = true; return !!carMesh; }; window.__late = () => loadLateModels(); window.__M = () => ({ CY, FLAGW, NAT, MROAD, gpsTarget, gpsRoute, MODELS, isWater, GH, P, GSHOP, vCur, vEnt, carMesh, meMesh, SPIN });''')+s[i:]
open(p,'w',encoding='utf-8').write(s)

