# • Développeur · Monde · D14 (Thomas, gameplay jour 1, 6:42 : « t'as un tas de motocross, le but, ça serait de venir les diversifier un petit peu »)
# Six robes de motocross (l'actuelle, rouge, bleue, verte, orange, noire et jaune) sur le même modèle : seules les couleurs de sommets changent,
# même matière et même nombre de dessins, forme partagée en mémoire. Deux motos voisines n'ont jamais la même. La moto achetée en boutique garde sa robe.
# usage : python3 tools/patch_monde_motocross.py index.html
# témoin : ?cross=0 remet toutes les motocross identiques
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
if "const CROSSV = {" in s: print("déjà posé"); sys.exit(0)

rep('var MOTO_X = false; function makeCross() { MOTO_X = true; try { return makeRide("moto"); } finally { MOTO_X = false; } }',
    '''/* • Monde · motocross variées (Thomas, gameplay jour 1, 6:42) · ?cross=0 = toutes identiques · robe : [carrosserie, liserés, jantes, plaques latérales] */
const CROSSV = { on: !/[?&]cross=0/.test(location.search), k: 0, geo: [], R: [null, [0xd01616, 0xf4f4f4, 0x17181b, 0xf4f4f4], [0x1450c8, 0xffd21a, 0x1450c8, 0xf4f4f4], [0x2fa526, 0x15171a, 0x15171a, 0x15171a], [0xf06a0a, 0x15171a, 0xf06a0a, 0xf4f4f4], [0x1c1e23, 0xf2d21a, 0xf2d21a, 0xf2d21a]] };
function crossGeo(g0, v) { // couleurs changées triangle par triangle : le blanc de la carrosserie, les liserés roses, les jantes jaunes · moteur, fourche et pneus gardés
  if (CROSSV.geo[v]) return CROSSV.geo[v]; const P = g0.attributes.position, C = g0.attributes.color; if (!P || !C || g0.index) return g0;
  const R = CROSSV.R[v].map(h => new THREE.Color(h)), A = C.array.slice(), a = C.array, q = P.array; g0.computeBoundingBox(); const b = g0.boundingBox, L = b.max.z - b.min.z, H = b.max.y - b.min.y;
  for (let i = 0; i < a.length; i += 9) { let r = 0, g = 0, l = 0, x = 0, y = 0, z = 0; for (let j = 0; j < 9; j += 3) { r += a[i + j] / 3; g += a[i + j + 1] / 3; l += a[i + j + 2] / 3; x += q[i + j] / 3; y += q[i + j + 1] / 3; z += q[i + j + 2] / 3; }
    const mx = Math.max(r, g, l), mn = Math.min(r, g, l), sat = mx > 0 ? (mx - mn) / mx : 0, yk = (y - b.min.y) / H, zk = (z - b.min.z) / L; let T = null;
    if (sat > 0.12 && g < r * 0.93 && g < l) T = R[1]; else if (yk < 0.62 && sat > 0.2 && l < g && g > r * 0.7) T = R[2]; else if (sat < 0.2 && mx > 0.6 && yk > 0.53) T = zk < 0.36 && yk < 0.78 && Math.abs(x) > 0.07 ? R[3] : R[0];
    if (T) { const k = T === R[2] ? 0.6 + 0.4 * mx : 0.35 + 0.65 * mx; for (let j = 0; j < 9; j += 3) { A[i + j] = T.r * k; A[i + j + 1] = T.g * k; A[i + j + 2] = T.b * k; } } }
  const o = new THREE.BufferGeometry(); for (const n in g0.attributes) o.setAttribute(n, n === "color" ? new THREE.BufferAttribute(A, 3) : g0.attributes[n]); o.boundingBox = g0.boundingBox.clone(); if (g0.boundingSphere) o.boundingSphere = g0.boundingSphere.clone(); return CROSSV.geo[v] = o; }
var MOTO_X = false; function makeCross(v) { MOTO_X = true; let g; try { g = makeRide("moto"); } finally { MOTO_X = false; } if (v == null) v = CROSSV.k++ % CROSSV.R.length; if (CROSSV.on && v && g.userData.cross) try { g.traverse(m => { if (m.isMesh && m.geometry.attributes.color && m.geometry.attributes.position.count > 5000) { m.geometry = crossGeo(m.geometry, v); m.userData.keepCPU = 1; /* forme partagée avec le modèle : freeStatic ne doit pas la vider */ } }); } catch (e) { console.warn("motocross", e); } return g; }''')
rep('if (v.kind === "moto" && v.cross) g = makeCross();', 'if (v.kind === "moto" && v.cross) g = makeCross(0);')
open(p, "w", encoding="utf-8").write(s); print("posé")
