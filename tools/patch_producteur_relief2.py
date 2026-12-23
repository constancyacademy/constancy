# V310.324 · • Producteur · Intérieurs en vrai relief, deuxième lot : les maisons 3D aux fenêtres peintes (demande de Thomas du 23.12.2026 à 17h36)
#   Pavillons de la périphérie et des fermes (house3), maison du lac (lakehouse3) : une vraie pièce derrière chaque fenêtre, posée à la profondeur mesurée du mur.
#   Périphérie : fenêtres fondues dans le modèle répété, 0 dessin en plus. Fermes et maison du lac : même matière que les fenêtres des maisons de ville (fermes coupées sur téléphone).
#   Appart et Mamie : de vraies fenêtres sur les murs aveugles. Appart, Mamie et Dépôt : la porte, un carré de couleur uni, devient une entrée vitrée encadrée de la même couleur.
#   Coupure : ?relief=0 (tout) ou ?relief2=0 (ce lot).
# usage : python3 tools/patch_producteur_relief2.py index.html   · à passer après tools/patch_producteur_relief.py · rejouable
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const RLF2" in s: print("relief 2 : déjà en place"); sys.exit(0)
assert "/* <relief>" in s, "passer d'abord tools/patch_producteur_relief.py"
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
rep("function addModelGeoTint(key, x, y, z, ry, sc, tint) {", '''/* fenêtres peintes des modèles : [x, y, z du centre, largeur, hauteur, orientation] dans le repère du modèle, face mesurée sur le modèle */
const RLF2 = { on: RLF.on && !/[?&]relief2=0(&|$)/.test(location.search), n: 0, w: {
  house3: [[2.84, 1.9, 1.88, 1.62, 1.36, 0], [4.34, 1.91, -3.59, 1.2, 1.25, 1], [-0.03, 1.98, -6.55, 1.21, 1.21, 2], [-3.81, 1.72, -6.55, 2.64, 0.82, 2], [-6.4, 1.94, -3.6, 1.18, 1.25, 3], [-6.4, 1.94, -0.55, 1.16, 1.25, 3]],
  lakehouse3: [[-4.93, 5.8, 2.75, 2.7, 1.6, 0], [-0.4, 5.51, 0.44, 1.37, 1.17, 0], [4.12, 5.68, 2.25, 2.39, 1.65, 0], [-5.05, 2.31, 3.03, 2.82, 2.01, 0], [4.03, 2.26, 2.33, 2.62, 2.11, 0], [-0.24, 2.15, 1.26, 2.07, 2.47, 0], [6.79, 5.47, -2.26, 1.41, 1, 1], [6.75, 2.32, -2.27, 1.78, 1.91, 1],
    [4.11, 5.72, -5.39, 2.26, 1.58, 2], [-0.36, 5.51, -4.93, 1.4, 1.12, 2], [-4.97, 5.8, -5.44, 2.66, 1.56, 2], [3.99, 2.33, -5.48, 2.6, 1.98, 2], [-5.09, 2.33, -5.5, 2.6, 1.93, 2], [-7.85, 5.54, -2.24, 1.45, 1.02, 3], [-7.85, 2.34, -2.23, 1.78, 1.91, 3]] } };
function rlf2Geo(w, sc = 1) { const g = rlfUv(new THREE.BoxGeometry(w[3] * sc, w[4] * sc, 0.06)); g.rotateY(w[5] * Math.PI / 2); g.translate(w[0] * sc, w[1] * sc, w[2] * sc); return g; }
/* maisons fondues dans le décor */
function rlf2Put(key, x, y, z, ry, sc) { const L = RLF2.on && RLF2.w[key]; if (!L || PHONE && key === "house3") return; const m = houseWinMats()[0]; L.forEach(w => addGeo(m, rlf2Geo(w, sc), x, y, z, ry)); }
/* maisons répétées : les fenêtres rejoignent la géométrie du modèle, mêmes dessins qu'avant */
function rlf2Inst(key, g, mat) { const L = RLF2.on && RLF2.w[key]; if (!L || !g.attributes.color) return [g, mat]; const P = g.attributes.position, n0 = P.count, n = n0 + L.length * 24, out = new THREE.BufferGeometry(), f = a => a.normalized ? 1 / (a.array instanceof Int8Array ? 127 : a.array instanceof Uint8Array ? 255 : a.array instanceof Int16Array ? 32767 : 65535) : 1;
  const I = []; if (g.index) for (let i = 0; i < g.index.count; i++) I.push(g.index.getX(i)); else for (let i = 0; i < n0; i++) I.push(i);
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3), uv = new Float32Array(n * 2).fill(-1), N = g.attributes.normal, C = g.attributes.color, fp = f(P), fn = f(N), fc = f(C);
  for (let i = 0; i < n0; i++) { pos[i * 3] = P.getX(i) * fp; pos[i * 3 + 1] = P.getY(i) * fp; pos[i * 3 + 2] = P.getZ(i) * fp; nor[i * 3] = N.getX(i) * fn; nor[i * 3 + 1] = N.getY(i) * fn; nor[i * 3 + 2] = N.getZ(i) * fn; col[i * 3] = C.getX(i) * fc; col[i * 3 + 1] = C.getY(i) * fc; col[i * 3 + 2] = C.getZ(i) * fc; }
  L.forEach((w, k) => { const b = rlf2Geo(w), o = n0 + k * 24; pos.set(b.attributes.position.array, o * 3); nor.set(b.attributes.normal.array, o * 3); uv.set(b.attributes.uv.array, o * 2); for (let i = 0; i < 24; i++) { col[(o + i) * 3] = 0.15; col[(o + i) * 3 + 1] = 0.19; col[(o + i) * 3 + 2] = 0.23; } for (let i = 0; i < b.index.count; i++) I.push(o + b.index.getX(i)); });
  out.setAttribute("position", new THREE.BufferAttribute(pos, 3)); out.setAttribute("normal", new THREE.BufferAttribute(nor, 3)); out.setAttribute("color", new THREE.BufferAttribute(col, 3)); out.setAttribute("uv", new THREE.BufferAttribute(uv, 2)); out.setIndex(new THREE.BufferAttribute(n > 65535 ? new Uint32Array(I) : new Uint16Array(I), 1));
  const m = mat.clone(); m.userData = Object.assign({}, mat.userData); delete m.userData.rlf; if (Object.prototype.hasOwnProperty.call(mat, "onBeforeCompile")) m.onBeforeCompile = mat.onBeforeCompile; return [out, rlfMat(m)]; }
/* lieux où on entre : fenêtres des murs aveugles · au sud, la porte est au milieu et le garage de l'appart à droite */
function rlf2Walls(key, cx, cz, F, h) { if (!RLF2.on || key !== "home" && key !== "mamie") return; const m = houseWinMats()[0], home = key === "home", rows = home ? [[2.5, 1.9], [7.9, 1.7], [11.4, 1.7]] : [[2.5, 1.9], [6.2, 1.5]], n = 6, st = F / n;
  [[0, 1, 0], [1, 0, 1], [0, -1, 2], [-1, 0, 3]].forEach(([nx, nz, q]) => rows.forEach(([y, wh], f) => { for (let i = 0; i < n; i++) { const t = (i + 0.5) * st - F / 2; if (q === 0 && f === 0 && (Math.abs(t) < 4.4 || home && t > 0)) continue; const g = rlfUv(new THREE.BoxGeometry(2.3, wh, 0.1)); addGeo(m, g, cx + (nx ? nx * (F / 2 + 0.03) : t), y + 0.25, cz + (nz ? nz * (F / 2 + 0.03) : t), nx ? Math.PI / 2 : 0); } })); }
/* entrée vitrée : deux battants dans un cadre à la couleur du lieu, un seul maillage comme avant */
function rlf2Door(key, l, door) { if (!RLF2.on || key !== "home" && key !== "mamie" && key !== "depot") return; const c = new THREE.Color(l.color), P = [], box = (w, h, d, x, y, z, glass) => { let g = new THREE.BoxGeometry(w, h, d); g = glass ? rlfUv(g, { home: 30, mamie: 49, depot: 3 }[key]) : rlfPad(g); /* salon, cuisine, bureau : habités et éclairés la nuit */ g.translate(x, y, z); const k = g.attributes.position.count, a = new Float32Array(k * 3), q = glass ? [0.15, 0.19, 0.23] : [c.r, c.g, c.b]; for (let i = 0; i < k; i++) a.set(q, i * 3); g.setAttribute("color", new THREE.BufferAttribute(a, 3)); P.push(g); };
  box(5, 0.35, 0.36, 0, 1.825, 0); [-2.35, 2.35].forEach(x => box(0.3, 3.65, 0.36, x, -0.175, 0)); box(4.4, 0.16, 0.36, 0, -1.92, 0); box(4.4, 3.5, 0.16, 0, -0.1, 0.02, 1); box(0.12, 3.5, 0.24, 0, -0.1, 0.02); [-0.2, 0.2].forEach(x => box(0.05, 0.9, 0.3, x, -0.2, 0.06));
  const g = THREE.BufferGeometryUtils.mergeBufferGeometries(P); if (!g) return; door.geometry.dispose(); door.geometry = g; door.material = rlfMat(new THREE.MeshLambertMaterial({ vertexColors: true, emissive: c.clone().multiplyScalar(0.45) })); }
function addModelGeoTint(key, x, y, z, ry, sc, tint) {''')
rep('if (key === "gym") { gymDoor = door; gymDoor.userData.x0 = cx; }', 'try { rlf2Door(key, l, door); rlf2Walls(key, cx, cz, F, h); } catch (e) { console.warn("relief 2", e); } if (key === "gym") { gymDoor = door; gymDoor.userData.x0 = cx; }')
rep('GDEF.q.push([2, key, x, y, z, ry, sc, tint]); return true; } const T', 'GDEF.q.push([2, key, x, y, z, ry, sc, tint]); return true; } rlf2Put(key, x, y, z, ry, sc); const T')
rep('  const M = MODELS[key]; if (!M || M.skinned) return false;\n  M.proto.updateMatrixWorld(true);\n', '  const M = MODELS[key]; if (!M || M.skinned) return false; rlf2Put(key, x, y, z, ry, sc);\n  M.proto.updateMatrixWorld(true);\n')
rep('const g = geos.length > 1 ? THREE.BufferGeometryUtils.mergeBufferGeometries(geos) : geos[0], im = new THREE.InstancedMesh(g, mats[0], L.length)', 'const [g, m0] = rlf2Inst(key, geos.length > 1 ? THREE.BufferGeometryUtils.mergeBufferGeometries(geos) : geos[0], mats[0]), im = new THREE.InstancedMesh(g, m0, L.length)')
open(p, "w", encoding="utf-8").write(s); print("relief 2 : posé")
