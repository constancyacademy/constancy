# V310.180 · ENTRÉE EN JEU 66 % → 80 % (ordre BUSINESS 3/12 19h06, point 1) · moins d'octets avant la 1re image de jeu
# Mesure (tests/cg_octets_liste.js, zip CrazyGames V310.177, téléphone, 4G 10 Mbit/s) : 26,2 Mo et 140 fichiers avant l'entrée en jeu, 22 s.
# Six modèles qu'on ne voit jamais dans les premières minutes passent APRÈS l'entrée en jeu (avec les modèles tardifs, LATE_M) :
# char (0,63 Mo), hélicoptère du ciel (0,52), avion de ligne de l'aéroport (0,51), postes de maîtres-nageurs (0,45),
# avion de chasse (0,40), food truck des tacos (0,32) · 2,8 Mo de moins. Chacun apparaît dès qu'il arrive (whenModel), sans rien reconstruire ;
# char et avions de chasse déjà posés en version simple sont remplacés sur place, livrée gardée.
import sys
src = sys.argv[1]; s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
rep('const LATE_M = /^(villa_lux|', 'const LATE_M = /^(tank|jet|heli|plane_liner|lifeguard|taco3|villa_lux|')
rep(', LATEL = { keys: [], p: null, hooks: [] };', ''', LATEL = { keys: [], p: null, hooks: [] };
/* V310.180 : un modèle tardif (LATE_M) est posé dès qu'il arrive · s'il est déjà là, tout de suite */ function whenModel(k, f) { if (MODELS[k]) { f(); return; } if (LATE_M.test(k)) LATEL.hooks.push(() => { if (MODELS[k]) { try { f(); } catch (e) { console.warn("tardif", k, e); } } }); }''')
rep('if (MODELS.heli) { const h = new THREE.Group(), hm = modelInstance("heli"); h.add(hm); addRotors(hm, "heli"); scene.add(h); life.heli = { mesh: h, a: 0, r: 170, y: 75 }; }',
    'whenModel("heli", () => { const h = new THREE.Group(), hm = modelInstance("heli"); h.add(hm); addRotors(hm, "heli"); scene.add(h); life.heli = { mesh: h, a: 0, r: 170, y: 75 }; });')
rep('if (MODELS.taco3) { const m = modelInstance("taco3"); if (m) {', 'whenModel("taco3", () => { const m = modelInstance("taco3"); if (m) {')
rep('g.add(m); sg.position.y = 4.1; } } // vrai food truck', 'g.add(m); sg.position.y = 4.1; } }); // vrai food truck')
rep('if (MODELS.plane_liner) { const mesh = makeRide("airbus"); mesh.position.set(-60, 0, AP.z0 + 40); mesh.rotation.y = Math.PI / 2; scene.add(mesh); rentals.push({ kind: "airbus", mesh, x: -60, z: AP.z0 + 40, h: Math.PI / 2, plane: true }); }',
    'whenModel("plane_liner", () => { const mesh = makeRide("airbus"); mesh.position.set(-60, 0, AP.z0 + 40); mesh.rotation.y = Math.PI / 2; scene.add(mesh); rentals.push({ kind: "airbus", mesh, x: -60, z: AP.z0 + 40, h: Math.PI / 2, plane: true }); });')
rep('if (MODELS.plane_liner && g % 2 === 0) { const m = makeRide("airbus"); m.position.set(gx + 6, 0, bz + 46); m.rotation.y = Math.PI; scene.add(m); rentals.push({ kind: "airbus", mesh: m, x: gx + 6, z: bz + 46, h: Math.PI, plane: true }); }',
    'if (g % 2 === 0) whenModel("plane_liner", () => { const m = makeRide("airbus"); m.position.set(gx + 6, 0, bz + 46); m.rotation.y = Math.PI; scene.add(m); rentals.push({ kind: "airbus", mesh: m, x: gx + 6, z: bz + 46, h: Math.PI, plane: true }); });')
rep('if (MODELS.plane_liner) [[-600, AP.rz - 60, Math.PI / 2], [600, AP.rz - 60, -Math.PI / 2], [-40, AP.z0 + 125, Math.PI]].forEach(([x, z, h]) => { const m = makeRide("airbus"); m.position.set(x, 0, z); m.rotation.y = h; scene.add(m); rentals.push({ kind: "airbus", mesh: m, x, z, h, plane: true }); });',
    'whenModel("plane_liner", () => [[-600, AP.rz - 60, Math.PI / 2], [600, AP.rz - 60, -Math.PI / 2], [-40, AP.z0 + 125, Math.PI]].forEach(([x, z, h]) => { const m = makeRide("airbus"); m.position.set(x, 0, z); m.rotation.y = h; scene.add(m); rentals.push({ kind: "airbus", mesh: m, x, z, h, plane: true }); }));')
rep('if (MODELS.lifeguard) { const off = HALF + 31, spots = [];', 'whenModel("lifeguard", () => { const off = HALF + 31, spots = [];')
rep('addProp(x, z, 2.4); LIFEG.push([x, z]); }); }', 'addProp(x, z, 2.4); LIFEG.push([x, z]); }); });')
rep('''["tank", 318, AP.z0 + 12, -0.4, "marine"]].forEach(([k, x, z, h, lv]) => { const mesh = makeRide(k); livery(mesh, lv); mesh.position.set(x, 0, z); mesh.rotation.y = h; scene.add(mesh); rentals.push({ kind: k, mesh, x, z, h, plane: k === "chasse" }); });''',
    '''["tank", 318, AP.z0 + 12, -0.4, "marine"]].forEach(([k, x, z, h, lv]) => { const mk = k === "chasse" ? "jet" : "tank", fb = !MODELS[mk], mesh = makeRide(k); livery(mesh, lv); mesh.position.set(x, 0, z); mesh.rotation.y = h; scene.add(mesh); const R = { kind: k, mesh, x, z, h, plane: k === "chasse" }; rentals.push(R);
      if (fb) whenModel(mk, () => { if (carMesh === R.mesh) return; const m = makeRide(k); livery(m, lv); m.position.copy(R.mesh.position); m.rotation.copy(R.mesh.rotation); scene.remove(R.mesh); scene.add(m); R.mesh = m; }); }); /* V310.180 : la version simple posée avant l'arrivée du modèle est remplacée sur place */''')
rep('[["chasse", 250, AP.z0 + 44, 0], ["tank", 292, AP.z0 + 30, -0.4]].forEach(([k, x, z, h]) => { const mesh = makeRide(k); mesh.position.set(x, 0, z); mesh.rotation.y = h; scene.add(mesh); rentals.push({ kind: k, mesh, x, z, h, plane: k === "chasse" }); });',
    '[["chasse", 250, AP.z0 + 44, 0], ["tank", 292, AP.z0 + 30, -0.4]].forEach(([k, x, z, h]) => { const mk = k === "chasse" ? "jet" : "tank", fb = !MODELS[mk], mesh = makeRide(k); mesh.position.set(x, 0, z); mesh.rotation.y = h; scene.add(mesh); const R = { kind: k, mesh, x, z, h, plane: k === "chasse" }; rentals.push(R);\n      if (fb) whenModel(mk, () => { if (carMesh === R.mesh) return; const m = makeRide(k); m.position.copy(R.mesh.position); m.rotation.copy(R.mesh.rotation); scene.remove(R.mesh); scene.add(m); R.mesh = m; }); }); /* V310.180 : remplacé sur place à l\'arrivée du modèle */')
open(src, "w", encoding="utf-8").write(s); print("OK V310.180 6 modèles après l'entrée en jeu (2,8 Mo)")
