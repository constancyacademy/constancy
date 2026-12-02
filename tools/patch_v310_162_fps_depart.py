# V310.162 (sprint 2/12, 60 i/s au départ) · tâche 5 de l'expert jeu : moins d'appels de dessin au point de départ
# Mesuré (tests/fps_depart.js, même machine, au départ devant l'appartement, 21 h) : la moitié des appels de dessin viennent du décor fixe
# DÉJÀ fusionné en lots (flushBatches : un lot par matériau et par carré de 200 m sur téléphone, 400 m sur ordinateur). Au départ,
# 589 lots dessinés pour seulement 171 matériaux : le même matériau revient dans 3 à 8 lots (un par carré). C'est là qu'on gagne.
# Ici : 1) les lots du décor fixe sont regroupés par matériau en morceaux plus grands, découpés autour du point de départ
#          (appartement, ou voiture/joueur de la sauvegarde) : un seul lot par matériau pour le disque de 150 m autour du départ ;
#          au-delà, téléphone : 8 parts de 45° en 2 anneaux (150-600 m, 600-1 500 m), le champ étroit n'en voit qu'une ou deux, puis carrés de 400 m ;
#          ordinateur : carrés de 1 200 m (3 × 3 carrés d'avant) · mêmes objets, mêmes matériaux, même brouillard, même tri par zones (cullChunks)
#       2) les objets « en série » (InstancedMesh) entièrement hors du champ de la caméra ne sont plus dessinés (sphère englobant toutes leurs copies,
#          recalculée dès qu'une copie bouge) · jamais pour les séries déformées par la carte graphique ou qui bougent sans arrêt
# Rien n'est retiré de l'écran : un lot plus grand est dessiné au moins aussi souvent que ses morceaux (jamais rien qui disparaît ou apparaît près du joueur).
# Résultat au départ (2 passes) : téléphone 1 006 → 709-723 appels de dessin (−29 %, triangles inchangés), ordinateur 1 470-1 504 → 1 035-1 080 (−29 %, triangles +14 %)
# ?fusl=0 coupe 1), ?icul=0 coupe 2) (pour comparer sur un vrai appareil avec ?fps=1)
# Usage : python3 tools/patch_v310_161_fps_depart.py index.html
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    assert s.count(a) == 1, ("texte de départ trouvé %d fois" % s.count(a), a[:100])
    s = s.replace(a, b); n += 1

# 1) clé des lots : morceaux plus grands loin du départ
rep('  const CS = TOUCH_DEV() ? 200 : 400, ck = mat.uuid + "|" + Math.floor((x + 3000) / CS) + "," + Math.floor((z + 3000) / CS);',
    '  const CS = TOUCH_DEV() ? 200 : 400, FL = fusLoin(x, z), ck = FL ? mat.uuid + "|L" + FL : mat.uuid + "|" + Math.floor((x + 3000) / CS) + "," + Math.floor((z + 3000) / CS); /* V310.162 (sprint 2/12, 60 i/s au départ) : au-delà de 150 m du départ, morceaux plus grands (moins d\'appels de dessin) */')
rep('/* V310.48 (Thomas, 24/11 : la carte saccade au plus près',
    '''/* V310.162 (sprint 2/12, 60 i/s au départ) : mesuré au point de départ, la moitié des appels de dessin venaient des lots du décor fixe, presque tous à plus de 150 m (un lot par matériau et par carré de 200 m sur téléphone, 400 m sur ordinateur) · au-delà de 150 m du départ, un lot par matériau pour le disque de 150 m autour du départ, puis par part de 45° autour du départ en 2 anneaux jusqu'à 1 500 m et par carré de 400 m plus loin (téléphone, champ étroit) ou par carré de 1 200 m (ordinateur) · mêmes objets, mêmes matériaux, même brouillard, et un lot plus grand n'est jamais caché plus tôt que ses morceaux */
function fusLoin(x, z) { let c = fusLoin.c; if (!c) { c = { x: 0, z: 0 }; try { c.x = LM.home.x; c.z = LM.home.z; const sv = store.load(), q = sv && (sv.carPos || sv.mePos); if (q && isFinite(q.x) && isFinite(q.z)) { c.x = q.x; c.z = q.z; } } catch (e) {} if (!isFinite(c.x) || !isFinite(c.z)) c.x = c.z = 0; fusLoin.c = c; }
  if (fusLoin.off === undefined) fusLoin.off = /[?&]fusl=0/.test(location.search); const d = Math.hypot(x - c.x, z - c.z); if (fusLoin.off) return null; if (d < 150) return "N"; /* autour du départ : un lot par matériau pour tout le disque de 150 m (avant : jusqu'à 4 carrés) */
  if (!TOUCH_DEV()) return Math.floor((x + 3000) / 1200) + "," + Math.floor((z + 3000) / 1200); /* ordinateur : carrés de 1 200 m (3 × 3 carrés d'avant) */
  if (d >= 1500) return "C" + Math.floor((x + 3000) / 400) + "," + Math.floor((z + 3000) / 400); /* téléphone, au-delà de 1 500 m : carrés de 400 m (comme l'ordinateur avant) */
  return "S" + (Math.floor((Math.atan2(z - c.z, x - c.x) + Math.PI) / (2 * Math.PI) * 8) % 8) + ":" + (d < 600 ? 0 : 1); /* téléphone, de 150 à 1 500 m : 8 parts de 45° autour du départ en 2 anneaux (150-600 m, 600-1 500 m) : le champ étroit du téléphone n'en voit qu'une ou deux par anneau */ }
/* V310.48 (Thomas, 24/11 : la carte saccade au plus près''')


# 2) objets « en série » (InstancedMesh) entièrement hors du champ de la caméra : plus dessinés
rep('function cullChunks() { // au-delà du brouillard, on ne dessine plus rien : plus fluide sur téléphone\n',
    'function cullChunks() { // au-delà du brouillard, on ne dessine plus rien : plus fluide sur téléphone\n  if (ICUL && !ICUL.hook) icInit(); /* V310.161 */\n')
rep('  CSM.cam = { x: cp.x, y: cp.y, z: cp.z }; }\n/* V304 : mémoire',
    """  CSM.cam = { x: cp.x, y: cp.y, z: cp.z }; }
/* V310.162 (sprint 2/12, 60 i/s au départ) : les objets « en série » (InstancedMesh : chaises des cafés, clôtures, foin, parcs, pontons…) étaient dessinés à CHAQUE image, même entièrement derrière la caméra (three.js ne sait pas où sont leurs copies, ils sont marqués frustumCulled = false) · mesuré au départ : une trentaine d'appels de dessin pour des séries dont aucune copie n'est dans le champ
   Ici : chaque série reçoit une sphère qui englobe toutes ses copies (recalculée dès qu'une copie bouge, que leur nombre change ou que la série se déplace) ; juste avant chaque rendu, une série entièrement hors du champ de la caméra qui dessine passe sur le calque 7 (comme cullSmall), et revient dans la même image dès qu'elle y entre · rien qui est dans le champ n'est retiré
   Jamais touchées : les séries déformées par la carte graphique (herbe, oiseaux, foules : onBeforeCompile autre que le brouillard lointain, ShaderMaterial), les réserves animées (DynamicDrawUsage) et les séries qui bougent sans arrêt (plus de 3 changements en 3 s : laissées comme avant) · ?icul=0 pour couper */
var ICUL = { on: !/[?&]icul=0/.test(location.search), hook: false, map: new Map(), list: [], t: -1e9, F: new THREE.Frustum(), M: new THREE.Matrix4(), m4: new THREE.Matrix4(), v: new THREE.Vector3(), n: 0, nDyn: 0 };
function icOk(o) { if (!o.isInstancedMesh || o.frustumCulled !== false || !o.geometry || !o.instanceMatrix || o.instanceMatrix.usage === THREE.DynamicDrawUsage || o.instanceMatrix.count > 6000) return false; const g = o.geometry; if (g.morphAttributes && Object.keys(g.morphAttributes).length) return false;
  const ms = Array.isArray(o.material) ? o.material : [o.material]; return ms.every(m => m && !m.isShaderMaterial && !m.isRawShaderMaterial && (m.onBeforeCompile === THREE.Material.prototype.onBeforeCompile || m.onBeforeCompile === farFogShader)); }
function icBounds(e) { const o = e.o, g = o.geometry; e.ver = o.instanceMatrix.version; e.cnt = o.count; e.geo = g; e.mw = o.matrixWorld.elements.slice(); e.vide = false; if (!g.boundingSphere) g.computeBoundingSphere(); const bs = g.boundingSphere; e.s = null; if (!bs || !isFinite(bs.radius) || !o.count) return;
  const A = o.instanceMatrix.array, m4 = ICUL.m4, v = ICUL.v; let x0 = Infinity, y0 = Infinity, z0 = Infinity, x1 = -Infinity, y1 = -Infinity, z1 = -Infinity, any = false;
  for (let i = 0; i < o.count; i++) { m4.fromArray(A, i * 16).premultiply(o.matrixWorld); const sc = m4.getMaxScaleOnAxis(); if (!(sc > 0) || !isFinite(sc)) continue; const r = bs.radius * sc; v.copy(bs.center).applyMatrix4(m4); if (!isFinite(v.x + v.y + v.z)) { e.dyn = true; return; } any = true;
    if (v.x - r < x0) x0 = v.x - r; if (v.y - r < y0) y0 = v.y - r; if (v.z - r < z0) z0 = v.z - r; if (v.x + r > x1) x1 = v.x + r; if (v.y + r > y1) y1 = v.y + r; if (v.z + r > z1) z1 = v.z + r; }
  if (!any) { e.s = null; e.vide = true; return; } e.vide = false; e.s = new THREE.Sphere(new THREE.Vector3((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), Math.hypot(x1 - x0, y1 - y0, z1 - z0) / 2 * 1.02 + 1); }
function icShow(o) { if (o.__icul) { o.__icul = 0; o.layers.mask = (o.layers.mask | 1) & ~128; } }
function icList() { const seen = new Set(); scene.traverse(o => { if (!o.isInstancedMesh) return; seen.add(o); if (!ICUL.map.has(o) && icOk(o)) ICUL.map.set(o, { o, ch: [], dyn: false }); }); ICUL.map.forEach((e, o) => { if (!seen.has(o)) { icShow(o); ICUL.map.delete(o); } }); ICUL.list = [...ICUL.map.values()]; ICUL.t = performance.now(); }
function icCull(r, sc, cam) { if (!ICUL.on || !cam || !cam.isCamera) return; const now = performance.now(); if (now - ICUL.t > 10000) icList(); ICUL.M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); ICUL.F.setFromProjectionMatrix(ICUL.M); let n = 0, nd = 0;
  for (let i = 0; i < ICUL.list.length; i++) { const e = ICUL.list[i], o = e.o; if (e.dyn) { nd++; continue; } if (!o.count) { icShow(o); continue; }
    const mw = o.matrixWorld.elements; let ch = o.instanceMatrix.version !== e.ver || o.count !== e.cnt || o.geometry !== e.geo || !e.mw; if (!ch) for (let k = 0; k < 16; k++) if (mw[k] !== e.mw[k]) { ch = true; break; }
    if (ch) { if (e.mw) { e.ch.push(now); while (e.ch.length && now - e.ch[0] > 3000) e.ch.shift(); if (e.ch.length > 3) { e.dyn = true; icShow(o); nd++; continue; } } icBounds(e); if (e.dyn) { icShow(o); nd++; continue; } }
    const out = e.vide || (e.s && !ICUL.F.intersectsSphere(e.s)); if (out) { if (!o.__icul && (o.layers.mask & 1)) { o.__icul = 1; o.layers.mask = (o.layers.mask & ~1) | 128; } n++; } else icShow(o); }
  ICUL.n = n; ICUL.nDyn = nd; }
function icInit() { ICUL.hook = true; if (!ICUL.on || !scene) return; const prev = scene.onBeforeRender; scene.onBeforeRender = function (r, sc, cam, rt) { try { icCull(r, sc, cam); } catch (e) { ICUL.on = false; ICUL.list.forEach(q => icShow(q.o)); } return prev.apply(this, arguments); }; window.__icul = () => ({ suivies: ICUL.list.length, cachees: ICUL.n, animees: ICUL.nDyn }); }
/* V304 : mémoire""")

open(p, "w", encoding="utf-8").write(s)
print("OK 60 i/s au départ :", n, "remplacements")
