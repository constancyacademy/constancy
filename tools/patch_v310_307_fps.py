# V310.307 : 60 i/s (Thomas 19.12 16h05, priorité absolue, surtout sur ordinateur) · arbres et palmiers 3D : version allégée au-delà de 60 m (même silhouette, 4 à 5 fois moins de triangles)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

LOD = r'''
/* V310.307 · 60 i/s : palmiers et palmiers royaux 3D en deux niveaux · sous 60 m le modèle complet, de 60 m jusqu'au passage en croix la version allégée (assets/veg_*_lo.bin = mêmes sommets, 4 à 5 fois moins de triangles, calculée une fois hors du jeu) · ?nolod=1 pour comparer */
const LODV = { R: 60, off: /[?&]nolod=1/.test(location.search) }; VEG.royal.lo = 1; /* le flamboyant garde son modèle complet : ses fleurs rouges ne tiennent pas en version allégée */
function vegLoLoad(url, g, mat, N, cb) { if (LODV.off) return; try { new THREE.FileLoader().setResponseType("arraybuffer").load(url, buf => { try { const gl = g.clone(); gl.setIndex(new THREE.BufferAttribute(new Uint16Array(buf), 1)); const im = new THREE.InstancedMesh(gl, mat, N); im.count = 0; im.frustumCulled = false; scene.add(im); cb(im); } catch (e) {} }, undefined, () => {}); } catch (e) {} }
function lodSplit(V, arr) { V.ni1 = 0; V.ni2 = 0; if (!V.mid) { V.lodNear = null; return ""; } const was = V.lodWas || new Set(), R1 = LODV.R * LODV.R, R1b = (LODV.R + 8) * (LODV.R + 8), nr = new Set(); arr.forEach(([dd, k]) => { if (dd < (was.has(k) ? R1b : R1)) nr.add(k); }); V.lodNear = nr; return [...nr].join(","); }
function lodPut(V, k, m) { if (V.mid && V.lodNear && !V.lodNear.has(k)) V.mid.setMatrixAt(V.ni2++, m); else V.near.setMatrixAt(V.ni1++, m); }
function lodEnd(V, sig) { V.near.count = V.ni1; if (V.mid) { V.mid.count = V.ni2; V.mid.instanceMatrix.needsUpdate = true; } V.lodWas = V.lodNear || new Set(); V.lodSig = sig; }
function buildVeg(V) {'''
rep('\nfunction buildVeg(V) {', LOD)

# arbres (flamboyant, royal)
rep('''    V.near = new THREE.InstancedMesh(g, new THREE.MeshLambertMaterial({ map: src.material.map, side: THREE.DoubleSide }), V.N); V.near.count = 0; V.near.frustumCulled = false; scene.add(V.near); V.t = 1; }, undefined, () => {})); }''',
'''    V.near = new THREE.InstancedMesh(g, new THREE.MeshLambertMaterial({ map: src.material.map, side: THREE.DoubleSide }), V.N); V.near.count = 0; V.near.frustumCulled = false; scene.add(V.near); V.t = 1; if (V.lo) vegLoLoad(V.glb.replace(".json", "_lo.bin"), g, V.near.material, V.N, im => { V.mid = im; V.lodSig = null; V.t = 1; }); }, undefined, () => {})); }''')
rep('''  best.sort((u, v) => u[0] - v[0]); const pick = best.slice(0, V.N).map(u => u[1]), set = new Set(pick);
  if (set.size === was.size && V.nearIdx.length === pick.length && pick.every(k => was.has(k))) return; V.nearSet = set;''',
'''  best.sort((u, v) => u[0] - v[0]); const pick = best.slice(0, V.N).map(u => u[1]), set = new Set(pick), sig = lodSplit(V, best.slice(0, V.N));
  if (set.size === was.size && V.nearIdx.length === pick.length && pick.every(k => was.has(k)) && sig === V.lodSig) return; V.nearSet = set;''')
rep('''d.scale.setScalar(h); d.updateMatrix(); V.near.setMatrixAt(i, d.matrix); vegFar(V, k, d, true); });
  V.near.count = pick.length; V.near.instanceMatrix.needsUpdate = true;''',
'''d.scale.setScalar(h); d.updateMatrix(); lodPut(V, k, d.matrix); vegFar(V, k, d, true); });
  lodEnd(V, sig); V.near.instanceMatrix.needsUpdate = true;''')

# palmiers
rep('''    PALMX.near = new THREE.InstancedMesh(g, m, PALMX.N); PALMX.near.count = 0; PALMX.near.frustumCulled = false; scene.add(PALMX.near); PALMX.t = 1; }, undefined, () => {}));''',
'''    PALMX.near = new THREE.InstancedMesh(g, m, PALMX.N); PALMX.near.count = 0; PALMX.near.frustumCulled = false; scene.add(PALMX.near); PALMX.t = 1; vegLoLoad("assets/veg_palm_lo.bin", g, m, PALMX.N, im => { PALMX.mid = im; PALMX.lodSig = null; PALMX.lx = undefined; }); }, undefined, () => {}));''')
rep('''  best.sort((u, v) => u[0] - v[0]); const pick = best.slice(0, PALMX.N).map(u => u[1]);
  const set = new Set(pick); if (set.size === was.size && pick.every(k => was.has(k)) && PALMX.nearIdx.length === pick.length) return;''',
'''  best.sort((u, v) => u[0] - v[0]); const pick = best.slice(0, PALMX.N).map(u => u[1]), sig = lodSplit(PALMX, best.slice(0, PALMX.N));
  const set = new Set(pick); if (set.size === was.size && pick.every(k => was.has(k)) && PALMX.nearIdx.length === pick.length && sig === PALMX.lodSig) return;''')
rep('''d.scale.setScalar(h || 11); d.updateMatrix(); PALMX.near.setMatrixAt(i, d.matrix);''', '''d.scale.setScalar(h || 11); d.updateMatrix(); lodPut(PALMX, k, d.matrix);''')
rep('''  PALMX.near.count = pick.length; PALMX.near.instanceMatrix.needsUpdate = true;''', '''  lodEnd(PALMX, sig); PALMX.near.instanceMatrix.needsUpdate = true;''')

open(p, "w", encoding="utf-8").write(s)
print("ok")

# 2 · réglage automatique sur ordinateur : un cran qui n'aide pas est annulé et sauté, au lieu de tout bloquer à la qualité maximale (V310.242b bloquait après un seul essai raté, l'ordinateur restait à 25-30 i/s)
s = open(p, encoding="utf-8").read()
rep('''PF.vkCap = Math.max(PF.vkCap || 0, S0.vk); PF.up = null; PF.deskLock = 1; try { stat("qualite-pc-garde"); } catch (e) {} }''',
    '''PF.vkCap = Math.max(PF.vkCap || 0, S0.vk); PF.up = null; PF.skip = PF.skip || {}; PF.skip[T0.lv || "x"] = 1; if (PF.skip.vk && PF.skip.ng && PF.skip.fx && PF.skip.pr) PF.deskLock = 1; try { stat("qualite-pc-garde-" + (T0.lv || "x")); } catch (e) {} } /* V310.307 : ce cran-là est sauté, les suivants restent essayés */''')
rep('''const SNAP0 = DESK && !PF.deskLock ? {''', '''const SK = k => DESK && PF.skip && PF.skip[k]; const SNAP0 = DESK && !PF.deskLock ? {''')
rep('''        else if ((G.viewK || 1) > 0.56) { G.viewK''', '''        else if ((G.viewK || 1) > 0.56 && !SK("vk")) { G.viewK''')
rep('''PF.fine) && !cv.classList.contains("nograde")) cv.classList.add("nograde"); /* V310.114''', '''PF.fine) && !cv.classList.contains("nograde") && !SK("ng")) cv.classList.add("nograde"); /* V310.114''')
rep('''        else if (FXR.on && PF.pr <= 1.5 + 0.01) { FXR.on = false; FXR.auto = true; }
        else if (PF.pr > Math.max(lo, 1.0) + 0.01) {''', '''        else if (FXR.on && PF.pr <= 1.5 + 0.01 && !SK("fx")) { FXR.on = false; FXR.auto = true; }
        else if (PF.pr > Math.max(lo, 1.0) + 0.01 && !SK("pr")) {''')
rep('''        else if (FXR.on) { FXR.on = false; FXR.auto = true; }
        else if (PF.pr > lo + 0.01) {''', '''        else if (FXR.on && !SK("fx")) { FXR.on = false; FXR.auto = true; }
        else if (PF.pr > lo + 0.01 && !SK("pr")) {''')
rep('''(G.viewK || 1) < SNAP0.vk - 0.01)) PF.trial = { f: fps, s: SNAP0 };''', '''(G.viewK || 1) < SNAP0.vk - 0.01)) PF.trial = { f: fps, s: SNAP0, lv: renderer.getPixelRatio() < SNAP0.pr - 0.01 ? "pr" : SNAP0.fx && !FXR.on ? "fx" : !SNAP0.ng && cv.classList.contains("nograde") ? "ng" : "vk" };''')
# 3 · grand écran d'ordinateur (iMac 27 pouces) : en dernier recours la définition peut descendre jusqu'à ~2,6 millions de pixels (au lieu de rester bloquée à 3,7-4,2)
rep('''function PR_MIN() { const fine = window.matchMedia && matchMedia("(pointer:fine)").matches; return fine ? Math.min(1, PR_MAX()) :''',
    '''function PR_MIN() { const fine = window.matchMedia && matchMedia("(pointer:fine)").matches; return fine ? Math.min(1, PR_MAX(), Math.max(0.75, Math.sqrt(2.6e6 / Math.max(1, innerWidth * innerHeight)))) :''')
open(p, "w", encoding="utf-8").write(s)
print("ok2")

# 4 · correctifs du Testeur (refus 19.12 16h23 de 305 + 306)
s = open(p, encoding="utf-8").read()
# 4.1 voleur de cadeaux : pilote avancé (mains au guidon), hotte posée derrière lui sur la selle arrière, plus étroite (rien ne traverse le corps)
rep('ACT.hk = { y: 0.4, z: -0.12, sy: 1.25, sz: -0.5 };', 'ACT.hk = { y: 0.4, z: 0.12, sy: 1.06, sz: -0.56 }; /* V310.307 : pilote avancé, hotte sur la selle arrière */')
rep('sack.scale.set(1, 1.2, 0.85); sack.position.set(0, ACT.hk.sy, ACT.hk.sz);', 'sack.scale.set(0.88, 1.08, 0.78); sack.position.set(0, ACT.hk.sy, ACT.hk.sz);')
# 4.2 aucun lieu (concession, agences, marché…) ne s'ouvre pendant une action
rep('''  const l = LM[k], M = G.mission;
  if (M) return;''', '''  const l = LM[k], M = G.mission;
  if (M || (typeof actOn === "function" && actOn())) return; /* V310.307 : ni pendant une mission ni pendant une action (voleur, renne…) */''')
# 4.3 marché : chaque promeneur a sa portion d'allée, jamais dans l'entrée de la marina
rep('''MKN.folk.push({ h, x: xa - 3.1 + k * 0.9, z0: Math.min(...zs) - 2, z1: Math.max(...zs) + 2, u: k ? 0.7 : 0.15, dir: k ? -1 : 1, sp: 1.05 / (Math.max(...zs) - Math.min(...zs) + 4) }); }''',
    '''{ const zc = bC(5), lo = Math.min(...zs) - 2, hi = Math.max(...zs) + 2, z0 = k ? zc + 10 : lo, z1 = k ? hi : zc - 10; if (z1 - z0 > 6) MKN.folk.push({ h, x: xa - 3.1 + k * 0.9, z0, z1, u: 0.3, dir: k ? -1 : 1, sp: 1.05 / (z1 - z0) }); else h.visible = false; } } /* V310.307 : promeneur au sud ou au nord de l'entrée de la marina */''')
rep('''    let z = q.z0 + (q.z1 - q.z0) * q.u; if (Math.abs(z - bC(5)) < 9) { /* l'entrée de la marina : ils font demi-tour avant la route */ q.dir = -q.dir; q.u += q.sp * dt * q.dir * 2; z = q.z0 + (q.z1 - q.z0) * q.u; }''',
    '''    const z = q.z0 + (q.z1 - q.z0) * q.u;''')
open(p, "w", encoding="utf-8").write(s)
print("ok3")
