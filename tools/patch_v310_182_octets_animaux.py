# V310.182 · CONVERSION DU GAMEPLAY (BUSINESS 3/12 19h31-19h40, mobile 37,77 %) · encore moins d'octets avant gameplayStart
# Mesure V310.180 (zip CrazyGames, téléphone, 4G 10 Mbit/s) : 24,5 Mo, 19,8 s (V310.177 : 26,2 Mo, 22,2 s).
# Les chiens des passants (1,03 Mo, téléchargés à 17 s, juste avant l'entrée), les requins et les dauphins du large (0,18 Mo) arrivent après l'entrée en jeu,
# posés dès qu'ils sont là (whenModel de V310.180) · −1,2 Mo.
import sys
src = sys.argv[1]; s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
rep('const LATE_M = /^(tank|', 'const LATE_M = /^(dog|shark|dolphin|tank|')
rep('if (MODELS.dog) peds.slice(0, LOWM ? 8 : 18).forEach(p => { const dg = new THREE.Group(); dg.add(modelInstance("dog")); scene.add(dg); life.dogs.push({ mesh: dg, ped: p }); });',
    'whenModel("dog", () => peds.slice(0, LOWM ? 8 : 18).forEach(p => { const dg = new THREE.Group(); dg.add(modelInstance("dog")); scene.add(dg); life.dogs.push({ mesh: dg, ped: p }); }));')
rep('if (MODELS.shark) for (let k = 0; k < 5; k++) { const sh = new THREE.Group();', 'whenModel("shark", () => { for (let k = 0; k < 5; k++) { const sh = new THREE.Group();')
rep('life.sharks.push({ mesh: sh, a: rand(0, 6.28), r: SHORE + rand(140, 260), s: rand(0.012, 0.02) * (k % 2 ? 1 : -1) }); }', 'life.sharks.push({ mesh: sh, a: rand(0, 6.28), r: SHORE + rand(140, 260), s: rand(0.012, 0.02) * (k % 2 ? 1 : -1) }); } });')
rep('if (MODELS.dolphin) for (let pod = 0; pod < 3; pod++) {', 'whenModel("dolphin", () => { for (let pod = 0; pod < 3; pod++) {')
rep('dur: rand(1.05, 1.3), hgt: rand(2.2, 3.6) }); } }', 'dur: rand(1.05, 1.3), hgt: rand(2.2, 3.6) }); } } });')
open(src, "w", encoding="utf-8").write(s); print("OK V310.182 chiens, requins, dauphins après l'entrée en jeu (1,2 Mo)")
