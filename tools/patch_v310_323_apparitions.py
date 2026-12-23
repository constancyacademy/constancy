#!/usr/bin/env python3
# V310.323 · Plus rien n'apparaît d'un coup autour du joueur (Thomas, 23.12.2026 17h36 : « les herbes dans la campagne […] apparaissent au fur et à mesure.
#   Elles sont censées être déposées, tout comme les palmiers. Rien ne doit apparaître au fur et à mesure, et ce pour tous les éléments du jeu. »)
#   MESURÉ dans le code de la 322.2 :
#   · Herbe : la couronne proche (28 m) était refaite tous les 14 à 20 m, centrée sur le joueur. Juste avant, elle ne dépassait plus que de 8 m devant la voiture :
#     les touffes naissaient par bandes à 8 à 28 m. La couronne lointaine (120 m) naissait pareil par bandes à 78 à 120 m, et ses touffes proches disparaissaient d'un coup.
#   · Fougères, buissons, rochers (cellules de 420 m) : sur téléphone ils s'allumaient quand le CENTRE de la cellule passait sous 300 à 370 m,
#     donc jusqu'à 3 m du joueur dans un coin de cellule.
#   · Arbres et palmiers sur ordinateur : cellule entière allumée d'un coup à la fin de la portée.
#   CE QUE FAIT CE SCRIPT (témoin ?pop=0 : comme avant) :
#   1. Herbe : chaque touffe grandit et rétrécit en continu avec sa distance au joueur (calcul dans le shader, 0 dessin en plus). Le disque de touffes est posé EN AVANT
#      du joueur, dans le sens de sa marche, et refait avant que le joueur n'en approche le bord : aucune touffe ne peut naître à sa taille finale.
#   2. Fougères, buissons, rochers : allumés d'après la vraie distance au carré de la cellule (plus d'après son centre), et chaque pied grandit sur les derniers mètres.
#   3. Arbres et palmiers sur ordinateur : chaque arbre grandit sur les 80 derniers mètres de la portée au lieu de naître par cellule entière. Sur téléphone : inchangé ici.
# usage : python3 tools/patch_v310_323_apparitions.py index.html   (rejouable)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "function popU()" in s: print("apparitions : déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:100]); s = s.replace(a, b)

# 1. herbe : le shader des touffes reçoit le centre vivant et les rayons
rep('''  return m;
}
const GFIELD = { im: null,''', '''  { const U = popU(); if (U.on) { const own = obcOwn(m); m.onBeforeCompile = function (sh, r) { own.call(this, sh, r); sh.uniforms.uGfC = U.gc; sh.uniforms.uGfR = m.userData.gfR || U.g0; sh.vertexShader = "uniform vec2 uGfC; uniform vec4 uGfR;\\n" + sh.vertexShader.replace("transformed.z += cos(uSway * 1.9 + gp * 1.3) * 0.06 * tip;", "transformed.z += cos(uSway * 1.9 + gp * 1.3) * 0.06 * tip;\\n#ifdef USE_INSTANCING\\n float gfd = distance((modelMatrix * instanceMatrix[3]).xz, uGfC); transformed *= clamp((gfd - uGfR.x) * uGfR.y, 0.0, 1.0) * clamp((uGfR.z - gfd) * uGfR.w, 0.0, 1.0);\\n#endif"); }; } } /* V310.323 : taille de la touffe selon sa distance au joueur (rayon intérieur, pente, rayon extérieur, pente) */
  return m;
}
const GFIELD = { im: null,''')

rep('''function updateGrassField(dt) {
  const o = target(); if (!o || G.inside || o.z > -440) {''', '''/* V310.323 · APPARITIONS (?pop=0 : comme avant) · gc : position du joueur · gn, gf : rayons vivants des petites et des grosses touffes · g0 : touffes fixes, jamais réduites · vc : caméra · vs, vt : portée des petites plantes et des arbres */
function popU() { return popU.o || (popU.o = { on: !/[?&]pop=0/.test(location.search), gc: { value: new THREE.Vector2(1e9, 1e9) }, gn: { value: new THREE.Vector4(1.3, 2, 24, 0.25) }, gf: { value: new THREE.Vector4(18, 0.33, 98, 0.04) }, g0: { value: new THREE.Vector4(-1, 1000, 1e9, 1) }, vc: { value: new THREE.Vector2(1e9, 1e9) }, vs: { value: new THREE.Vector2(1e9, 1) }, vt: { value: new THREE.Vector2(1e9, 1) }, rs: 1e9, rt: 1e9, ms: null }); }
function updateGrassFieldPop(dt) {
  const o = target(); if (!o || G.inside || o.z > -440) { if (GFIELD.im) GFIELD.im.visible = false; if (GFIELD.far) GFIELD.far.visible = false; return; }
  const U = popU(), touch = TOUCH_DEV(), NC = touch ? 5000 : 7600, FC = touch ? 9000 : 12500;
  if (!GFIELD.im) { if (!GRASS_M) { GRASS_M = grassMat(false); FLOWER_M = grassMat(true); } const mt = grassMat(false); mt.userData.gfR = U.gn; GFIELD.im = new THREE.InstancedMesh(GRASS_G, mt, NC); GFIELD.im.setColorAt(0, new THREE.Color(0.6, 0.9, 0.5)); GFIELD.im.frustumCulled = false; GFIELD.im.count = 0; scene.add(GFIELD.im); }
  if (!GFIELD.far) { const mt = grassMat(false); mt.userData.gfR = U.gf; GFIELD.far = new THREE.InstancedMesh(GRASS_G, mt, FC); GFIELD.far.setColorAt(0, new THREE.Color(0.6, 0.9, 0.5)); GFIELD.far.frustumCulled = false; GFIELD.far.count = 0; scene.add(GFIELD.far); }
  GFIELD.im.visible = true; GFIELD.far.visible = true;
  /* sens et vitesse du joueur : le disque est posé en avant, de la marge M, et refait dès que le joueur s'éloigne de M de son centre · le joueur reste donc toujours à plus de (rayon - M) du bord */
  const cv = G.onFoot ? 0 : (G.car.v || 0), sp = Math.abs(cv), sg = cv < 0 ? -1 : 1, ux = G.onFoot ? 0 : Math.sin(G.car.h) * sg, uz = G.onFoot ? 0 : Math.cos(G.car.h) * sg;
  const RB = touch ? 31 : 36, M = clamp(sp * 0.37 + 2, 7, 20); GFIELD.pm = GFIELD.pm == null ? M : GFIELD.pm + (M - GFIELD.pm) * Math.min(1, dt * 2.5);
  const cd = Math.hypot(camera.position.x - o.x, camera.position.y - landH(o.x, o.z), camera.position.z - o.z), rq = cd * 2.6 / 40; if (GFIELD.rk == null || Math.abs(rq - GFIELD.rk) > 0.65) GFIELD.rk = Math.round(rq); /* le rayon lointain ne change de palier que franchement, jamais par aller-retour */
  const R2 = clamp(120 + GFIELD.rk * 40, 120, 340), st2 = Math.max(2.3, R2 / 52) * (touch ? 1.08 : 1), RF = touch ? R2 : R2 + 22, M2 = Math.max(21, M) * R2 / 120;
  /* rayons vivants : jamais plus grands que ce qui est déjà posé autour du joueur (rayon du disque posé moins la distance du joueur à son centre) · ils rétrécissent aussitôt et regrandissent en douceur, donc aucune touffe ne naît à sa taille */
  const dn = GFIELD.cx == null ? 1e9 : Math.hypot(o.x - GFIELD.cx, o.z - GFIELD.cz), df = GFIELD.fx == null ? 1e9 : Math.hypot(o.x - GFIELD.fx, o.z - GFIELD.fz);
  let rn = Math.min(Math.max(0, Math.min(RB - 1 - GFIELD.pm, RB - 1 - dn)), (GFIELD.rn || 0) + dt * 40), r2 = Math.min(Math.max(0, Math.min(RF - 1 - M2, (GFIELD.frf || 0) - 1 - df)), (GFIELD.r2 || 0) + dt * 120); if (!(rn >= 0)) rn = 0; if (!(r2 >= 0)) r2 = 0; GFIELD.rn = rn; GFIELD.r2 = r2;
  U.gc.value.set(o.x, o.z); U.gn.value.set(1.3, 2, rn, touch ? 0.25 : 1 / 6); U.gf.value.set(Math.max(0, rn - 6), 1 / 3, GFIELD.r2, 1 / (45 * R2 / 120)); /* les grosses touffes grandissent sur 45 m : au bord elles font moins d'un point à l'écran */
  GFIELD.cool = (GFIELD.cool || 0) - dt;
  const d = updateGrassFieldPop.d || (updateGrassFieldPop.d = new THREE.Object3D()), col = updateGrassFieldPop.c || (updateGrassFieldPop.c = new THREE.Color()), tint = [null, [0.62, 0.95, 0.5], [0.95, 0.92, 0.55], [0.45, 0.85, 0.42]];
  if (GFIELD.cool <= 0 && dn > (GFIELD.bm || 0)) { GFIELD.cool = Math.min(0.7, 1.4 * M / Math.max(1, sp)); const st = touch ? 0.9 : 0.75; gfCacheCheck(st); const L = Math.min(M, sp * 0.5), bx = o.x + ux * L, bz = o.z + uz * L; GFIELD.bm = M; GFIELD.cx = bx; GFIELD.cz = bz; let n = 0;
    for (let i = Math.floor((bx - RB) / st); i * st < bx + RB && n < NC; i++) for (let j = Math.floor((bz - RB) / st); j * st < bz + RB && n < NC; j++) {
      const h1 = Math.abs(Math.sin(i * 12.9898 + j * 78.233) * 43758.5453) % 1, h2 = Math.abs(Math.sin(i * 39.346 + j * 11.135) * 23421.631) % 1, x = (i + h1) * st, z = (j + h2) * st;
      if ((x - bx) * (x - bx) + (z - bz) * (z - bz) > RB * RB) continue; const gk = gfKind(GFIELD.cN, i * 262144 + j, x, z), k = gk[0]; if (!k || contPend(x, z) || lilasHide(x, z)) continue; const y = gk[1], sc = 0.62 + h1 * 0.5;
      d.position.set(x, y - 0.05, z); d.rotation.set(0, h2 * 6.28, 0); d.scale.set(sc, 0.38 + h2 * 0.4 + (k === 3 ? 0.25 : 0), sc); d.updateMatrix(); GFIELD.im.setMatrixAt(n, d.matrix);
      const t = tint[k], v = 0.85 + h1 * 0.3, dry = h2 > 0.82 ? 0.25 : 0; col.setRGB(t[0] * v + dry, t[1] * v - dry * 0.2, t[2] * v - dry * 0.3); { const ar = aridAt(x, z); if (ar > 0.02) col.setRGB(col.r + (2.7 * v - col.r) * ar, col.g + (1.05 * v - col.g) * ar, col.b + (1.6 * v - col.b) * ar); } GFIELD.im.setColorAt(n, col); n++; }
    GFIELD.im.count = n; GFIELD.im.instanceMatrix.needsUpdate = true; if (GFIELD.im.instanceColor) GFIELD.im.instanceColor.needsUpdate = true; return; /* une seule couronne refaite par image */ }
  if (GFIELD.cFst !== st2) { GFIELD.cFst = st2; GFIELD.cF.clear(); }
  if (df > (GFIELD.fm || 0) || R2 !== GFIELD.fr) { const L2 = Math.min(M2, sp * 0.75), fx = o.x + ux * L2, fz = o.z + uz * L2; GFIELD.fm = M2; GFIELD.fx = fx; GFIELD.fz = fz; GFIELD.fr = R2; GFIELD.frf = RF; let m = 0;
    for (let i = Math.floor((fx - RF) / st2); i * st2 < fx + RF && m < FC; i++) for (let j = Math.floor((fz - RF) / st2); j * st2 < fz + RF && m < FC; j++) {
      const h1 = Math.abs(Math.sin(i * 7.13 + j * 91.7) * 43758.5453) % 1, h2 = Math.abs(Math.sin(i * 19.3 + j * 3.71) * 13421.63) % 1, x = (i + h1) * st2, z = (j + h2) * st2;
      if ((x - fx) * (x - fx) + (z - fz) * (z - fz) > RF * RF) continue; const gk = gfKind(GFIELD.cF, i * 262144 + j, x, z), k = gk[0]; if (!k || contPend(x, z) || lilasHide(x, z)) continue; const sc = (1.05 + h1 * 0.75) * Math.min(1.25, Math.sqrt(st2 / 2.3));
      d.position.set(x, gk[1] - 0.08, z); d.rotation.set(0, h2 * 6.28, 0); d.scale.set(sc, sc * (0.5 + h2 * 0.35), sc); d.updateMatrix(); GFIELD.far.setMatrixAt(m, d.matrix);
      const t = tint[k], v = 0.8 + h1 * 0.3; col.setRGB(t[0] * v, t[1] * v, t[2] * v); { const ar = aridAt(x, z); if (ar > 0.02) col.setRGB(col.r + (2.7 * v - col.r) * ar, col.g + (1.05 * v - col.g) * ar, col.b + (1.6 * v - col.b) * ar); } GFIELD.far.setColorAt(m, col); m++; }
    GFIELD.far.count = m; GFIELD.far.instanceMatrix.needsUpdate = true; if (GFIELD.far.instanceColor) GFIELD.far.instanceColor.needsUpdate = true; } }
/* fougères, buissons, rochers et arbres : portée du moment, matériau des petites plantes, taille selon la distance à la caméra */
function popVegTick(far) { const U = popU(); if (!U.on || !RGN.mat) return; const touch = LIGHT || TOUCH_DEV(); U.rs = touch ? Math.max(130, far - 700) : Math.max(300, far - 390); U.rt = far - 40;
  U.vs.value.set(U.rs, 1 / (touch ? 35 : 60)); U.vt.value.set(touch ? 1e9 : U.rt, touch ? 1 : 1 / 80);
  if (!U.ms) { const wrap = (m, u) => { const own = obcOwn(m); m.onBeforeCompile = function (sh, r) { if (own && own !== OBC0) own.call(this, sh, r); sh.uniforms.uVgC = U.vc; sh.uniforms.uVgR = u; sh.vertexShader = "uniform vec2 uVgC; uniform vec2 uVgR;\\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\\n#ifdef USE_INSTANCING\\n transformed *= clamp((uVgR.x - distance((modelMatrix * instanceMatrix[3]).xz, uVgC)) * uVgR.y, 0.0, 1.0);\\n#endif"); }; m.needsUpdate = true; };
    U.ms = new THREE.MeshLambertMaterial({ vertexColors: true }); farFog(U.ms, 0.4); wrap(U.ms, U.vs); wrap(RGN.mat, U.vt); wrap(RGN.matD, U.vt); } }
function popCell(c, cp) { const U = popU(); if (!U.on || !U.ms) return false; const small = c.kind === "rock" || c.kind === "fern" || c.kind === "shrub"; if (!small && (LIGHT || TOUCH_DEV())) return false;
  if (small && !c.pm) { c.pm = 1; c.im.material = U.ms; } const qx = Math.max(Math.abs(c.cx - cp.x) - 210, 0), qz = Math.max(Math.abs(c.cz - cp.z) - 210, 0); c.on = Math.hypot(qx, qz) < (small ? U.rs : U.rt) + 40; return true; }
function updateGrassField(dt) {
  if (popU().on) return updateGrassFieldPop(dt);
  const o = target(); if (!o || G.inside || o.z > -440) {''')

# 2. cellules de végétation
rep('RGN.cells.forEach(c => { const d = Math.hypot(cp.x - c.cx, cp.z - c.cz); c.on = d - (LIGHT || TOUCH_DEV() ? 0 : (c.r || 0)) < far + (c.kind === "rock" || c.kind === "fern" || c.kind === "shrub" ? -350 : 0);',
    'popVegTick(far); RGN.cells.forEach(c => { const d = Math.hypot(cp.x - c.cx, cp.z - c.cz); if (!popCell(c, cp)) c.on = d - (LIGHT || TOUCH_DEV() ? 0 : (c.r || 0)) < far + (c.kind === "rock" || c.kind === "fern" || c.kind === "shrub" ? -350 : 0);')
rep('function rgnFrustum() { if (!RGN.cells.length || !camera) return; ', 'function rgnFrustum() { if (!RGN.cells.length || !camera) return; { const U = popU(); if (U.on) U.vc.value.set(camera.position.x, camera.position.z); } ')
open(p, "w", encoding="utf-8").write(s); print("apparitions posées", len(s))
