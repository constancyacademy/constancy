# V310.183 · CONVERSION DU GAMEPLAY MOBILE (BUSINESS 3/12 19h40 : le téléphone perd 62 % des joueurs avant de jouer) · encore −2,25 Mo avant gameplayStart
# Les 4 voitures de luxe (Prototype Éclipse 0,77 Mo, Prototype Minuit 0,74, GT Sunset 0,37, Hyper Gold 0,37) ne servent qu'à la Concession Prestige,
# aux vignettes du téléphone et au parking de l'Archipel (débloqué après 5 missions) : elles arrivent après l'entrée en jeu.
# Sauf pour un joueur qui en possède une (lue dans sa sauvegarde) : sa voiture reste chargée avant, jamais en version simple.
# whenModel pose chaque modèle tardif dès qu'il arrive (et non plus à la fin de tous les tardifs). À leur arrivée : la voiture de la Concession est remplacée sur place (version simple avant), la vignette du téléphone est refaite, le parking les prend tout seul (parkSets).
import sys
src = sys.argv[1]; s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
rep('/* V310.180 : un modèle tardif (LATE_M) est posé dès qu\'il arrive · s\'il est déjà là, tout de suite */ function whenModel(k, f) { if (MODELS[k]) { f(); return; } if (LATE_M.test(k)) LATEL.hooks.push(',
    '''/* V310.183 : voitures de luxe après l'entrée en jeu, sauf celle(s) que le joueur possède */ const LATE_CARS = /^car_(or|minuit|gt|hyper)$/; let LATE_OWN = null;
function lateCar(k) { if (!LATE_CARS.test(k) || CREATOR) return false; if (!LATE_OWN) { LATE_OWN = new Set(); try { const d = JSON.parse(localStorage.getItem("constancy-beta-v1") || "null"); if (d) [d.car].concat(d.cars || []).forEach(id => { if (CAR_MODEL[id]) LATE_OWN.add(CAR_MODEL[id]); }); } catch (e) { LATE_OWN = new Set(["car_or", "car_minuit", "car_gt", "car_hyper"]); } } return !LATE_OWN.has(k); }
/* V310.180 : un modèle tardif (LATE_M) est posé dès qu'il arrive · s'il est déjà là, tout de suite · V310.183 : dès que CE modèle est là (avant, il attendait la fin de tous les modèles tardifs, jusqu'à plusieurs minutes) */ function whenModel(k, f) { if (MODELS[k]) { f(); return; } if (LATE_M.test(k) || lateCar(k)) { let n = 0; const t = setInterval(() => { if (MODELS[k]) { clearInterval(t); try { f(); } catch (e) { console.warn("tardif", k, e); } } else if (++n > 1200) clearInterval(t); }, 1000); return; } if (false) LATEL.hooks.push(''')
rep('LATEL.keys = keys.filter(k => LATE_M.test(k)); keys = keys.filter(k => !LATE_M.test(k));',
    'const isLate = k => LATE_M.test(k) || lateCar(k); /* V310.183 */ LATEL.keys = keys.filter(isLate); keys = keys.filter(k => !isLate(k));')
rep('const car = makeCar(c); car.position.set(x, 0.75 + PH, z); car.rotation.y = k * 1.3; scene.add(car); SHOWROOM.push(car); setTimeout(() => envCar(car), 0);',
    '''const car = makeCar(c); car.position.set(x, 0.75 + PH, z); car.rotation.y = k * 1.3; scene.add(car); SHOWROOM.push(car); setTimeout(() => envCar(car), 0);
    { const mk = CAR_MODEL[c.id]; if (mk && !MODELS[mk] && lateCar(mk)) whenModel(mk, () => { try { delete snapCache["car-" + c.id]; } catch (e) {} const i = SHOWROOM.indexOf(car), n = makeCar(c); n.position.copy(car.position); n.rotation.copy(car.rotation); n.userData.carId = c.id; scene.remove(car); scene.add(n); if (i >= 0) SHOWROOM[i] = n; setTimeout(() => envCar(n), 0); }); } /* V310.183 : la vraie voiture remplace la version simple dès son arrivée, vignette du téléphone refaite */''')
open(src, "w", encoding="utf-8").write(s); print("OK V310.183 voitures de luxe après l'entrée en jeu (2,25 Mo), sauf celle du joueur")
