#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · NEIGE3 : plus de neige sur les voitures de la concession (Thomas, 27.12 : « Elles sont pas censées avoir de la neige dessus, elles sont abritées. »).
· Voitures exposées : leurs matières passent au sec, vitres comprises, y compris quand le vrai modèle remplace la version simple. Les mêmes voitures dehors gardent leur neige.
· Photos des voitures à vendre (concession, téléphone) : prises sans neige.
· Boutique d'accessoires (GAR3) et parking souterrain : déjà au sec, inchangés. Aucun dessin en plus. ?neige3=0 pour revenir.
Usage : python3 tools/patch_graphiste_neige3.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(f, encoding="utf-8").read()
if "const ABRI = " in s: print("déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep('function buildShowroom(cx, cz, F, h) {', '''/* NEIGE3 (• Graphiste) : une voiture à l'abri n'a pas de neige, voir tools/patch_graphiste_neige3.py */
const ABRI = { on: !/[?&]neige3=0\\b/.test(location.search), D: new Map() };
function abriMat(m) { if (!m || !(m.isMeshLambertMaterial || m.isMeshPhongMaterial || m.isMeshStandardMaterial) || m.userData.noSnow) return m; let c = ABRI.D.get(m); if (!c) { c = m.clone(); for (const k of ["onBeforeCompile", "customProgramCacheKey"]) if (Object.prototype.hasOwnProperty.call(m, k)) c[k] = m[k]; c.userData.noSnow = true; delete c.userData.carSnow; ABRI.D.set(m, c); } return c; }
function abri(car) { if (ABRI.on && car) car.traverse(o => { if (o.isMesh && o.material) o.material = Array.isArray(o.material) ? o.material.map(abriMat) : abriMat(o.material); }); return car; }
function buildShowroom(cx, cz, F, h) {''')
rep('const car = makeCar(c); car.position.set(x, 0.75 + PH, z);', 'const car = abri(makeCar(c)); car.position.set(x, 0.75 + PH, z);')
rep('const i = SHOWROOM.indexOf(car), n = makeCar(c);', 'const i = SHOWROOM.indexOf(car), n = abri(makeCar(c));')
# une voiture de l'expo arrivée après le chargement prépare ses programmes en fond, pour ne rien figer quand on approche de la concession
rep('if (i >= 0) SHOWROOM[i] = n; setTimeout(() => envCar(n), 0);', 'if (i >= 0) SHOWROOM[i] = n; setTimeout(() => { envCar(n); if (ABRI.on) warmPlay(n).catch(() => 0); }, 0);')
rep('async function warmPlay() {', 'async function warmPlay(qui) {')
rep('  scene.traverse(o => { if (!o.material) return; const ms = Array.isArray(o.material) ? o.material : [o.material]; try { if (ms.some(m => m && !pr.get(m).programs)) L.push(o);', '  (qui || scene).traverse(o => { if (!o.material) return; const ms = Array.isArray(o.material) ? o.material : [o.material]; try { if (ms.some(m => m && !pr.get(m).programs)) L.push(o);')
rep('function snapshot(key, build, w = 220, h = 160, dist = 1) {\n  if (snapCache[key]) return snapCache[key];\n', '''function snapshot(key, build, w = 220, h = 160, dist = 1) {
  if (snapCache[key]) return snapCache[key];
  if (ABRI.on && !ABRI.ph && /^car-/.test(key)) { const a = SNOW.u.value, b = SNOW.car.value; ABRI.ph = 1; SNOW.u.value = SNOW.car.value = 0; try { return snapshot(key, build, w, h, dist); } finally { ABRI.ph = 0; SNOW.u.value = a; SNOW.car.value = b; } }
''')
open(f, "w", encoding="utf-8").write(s); print("NEIGE3 : posé")
