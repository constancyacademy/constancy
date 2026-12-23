#!/usr/bin/env python3
# V310.322 · Téléphone : moins de dessins, image nette, teinte gardée
#
# Mesure de Thomas sur son iPhone (23.12.2026 15h27, Safari à l'horizontale) : 41 i/s de moyenne, 12 à 14 ms de calcul par image
# dont 8 à 11 de rendu, 2,6 à 2,8 millions de triangles, image descendue à 0,3 Mpx sans rien gagner.
# Cause : sur téléphone c'est le nombre de dessins et d'objets qui freine, pas les pixels. La qualité automatique baissait la
# définition (image pixelisée) puis retirait la couleur (retour à l'ancienne image), deux crans qui ne rapportent rien quand
# c'est le calcul qui freine.
#
# Ce que fait ce script (appareils tactiles seulement, sauf le point 4) :
#   1. Personnages détaillés (12 500 triangles, 2 à 3 dessins chacun) : au-delà de 95 m de la caméra ils ne sont plus dessinés
#      (les passants de la rue s'arrêtaient déjà à 95 m, pas les promeneurs ni les scènes de vie, dessinés jusqu'à 300 m).
#   2. Voitures (trafic et voitures garées) : au-delà de 70 m, les petites pièces (feux éteints, plaques, rétroviseurs) ne sont plus
#      dessinées, au-delà de 110 m les roues et l'ombre de contact non plus. Carrosserie, vitres et tout ce qui éclaire restent.
#      Le temps du rendu seulement, comme le trafic lointain de l'ordinateur (V310.309.4) : la logique du jeu voit tout.
#      Quand la qualité automatique a réduit la vue, les voitures s'arrêtent plus près aussi (190 m vue entière, 110 m au plus court).
#   2 bis. Copies en série lointaines (voitures du grand parking, foules, animaux de la ferme) : le groupe n'est plus dessiné quand sa
#      copie la plus proche ferait moins de 4 pixels à l'écran (jusqu'à 830 000 triangles d'après le • Graphiste).
#   3. Qualité automatique du téléphone : quand c'est le calcul qui freine (10 ms ou plus par image), ni la définition ni le halo
#      ne baissent (ils ne rapportaient rien) · la couleur n'est plus jamais retirée quand le nouveau rendu est là.
#   4. Ordinateur (• Testeur, iMac à froid, 23.12 15h39 : « tous les creux ont un calcul de 15 à 17 ms, jamais la carte graphique.
#      Couper le halo ne rapporte donc rien dans ces creux ») : le halo ne part plus quand c'est le calcul qui freine (12,5 ms).
# Témoin : ?tel=0 rend le réglage d'avant sur téléphone. Compteur ?fps=1 : ligne « tél. N masqués ».
#
# usage : python3 tools/patch_v310_322_tel.py index.html   (après tous les autres scripts de la 322)
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)


BLOC = r'''/* V310.322 · TÉLÉPHONE (mesure sur l'iPhone de Thomas, 23.12 15h27 : 41 i/s de moyenne, 12 à 14 ms de calcul par image dont 8 à 11 de rendu, image descendue à 0,3 Mpx sans rien gagner) : sur téléphone, c'est le nombre de dessins et d'objets qui freine, pas les pixels
   · personnages détaillés : plus dessinés au-delà de 95 m · voitures : petites pièces non dessinées au-delà de 70 m, roues et ombre de contact au-delà de 110 m (carrosserie, vitres et lumières restent)
   · le temps du rendu seulement : la logique du jeu voit toujours tout · jamais avec les jumelles, la longue-vue, l'appareil photo ou la carte 3D · ?tel=0 pour couper */
const TELQ = { on: TOUCH_DEV() && !/[?&]tel=0\b/.test(location.search), d1: 70, d2: 110, dh: 95, pi: 4, L: [], I: [], t: -1e9, hid: [], n: 0, v: new THREE.Vector3() };
function telParts(R, now) { const A = [], B = []; R.traverse(m => { if (!m.isMesh || m.isSkinnedMesh || m.isInstancedMesh || !m.geometry || !m.geometry.attributes || !m.geometry.attributes.position) return; if (m.userData.carShadow) { B.push(m); return; } const ms = [].concat(m.material || []); if (!ms.length || ms.some(x => !x || x.isMeshBasicMaterial || x.isShaderMaterial || x.transparent || x.emissiveMap || /window|glass|vitre/i.test(x.name || ""))) return; /* vitres, lumières, néons, écrans : jamais retirés */
    const g = m.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); const sc = m.getWorldScale(TELQ.v), r = g.boundingSphere.radius * Math.max(Math.abs(sc.x), Math.abs(sc.y), Math.abs(sc.z)), n = (g.index ? g.index.count : g.attributes.position.count) / 3; let wh = false; for (let q = m; q && q !== R; q = q.parent) if (q.name === "wheelF" || q.name === "wheelB") { wh = true; break; }
    if (wh) B.push(m); else if (r < 0.3 || n < 40) A.push(m); else if (r < 0.6) B.push(m); }); return { A, B, t: now }; }
function telLit(m) { const x = m.material; return !!(x && x.emissive && (x.emissive.r || x.emissive.g || x.emissive.b)); } /* un feu allumé (nuit, freinage, gyrophare) reste dessiné */
function telHide() { const H = TELQ.hid; H.length = 0; TELQ.n = 0; if (!TELQ.on || G.mode !== "play" || !camera || !camera.isPerspectiveCamera || camera.fov < 40 || G.map3d || (typeof SCOPE !== "undefined" && SCOPE.on) || document.body.classList.contains("photo")) return;
  const now = performance.now(); if (now - TELQ.t > 2000) { TELQ.t = now; const L = []; for (const o of scene.children) { const u = o.userData; if (!o.isGroup || !u || !u.isCar || u.patrol || u.ambL || o === carMesh || (G.parked && o === G.parked.mesh)) continue; L.push(o); } TELQ.L = L; const I = []; for (const o of scene.children) if (o.isInstancedMesh && o.count >= 8 && o.count <= 6000 && o.geometry && o.instanceMatrix && !o.isSkinnedMesh) I.push(o); TELQ.I = I; }
  const cp = camera.position, a2 = TELQ.d1 * TELQ.d1, b2 = TELQ.d2 * TELQ.d2, h2 = TELQ.dh * TELQ.dh; const vk = G.viewK || 1, dc = vk >= 0.99 ? 1e9 : 110 + 80 * Math.max(0, (vk - 0.55) / 0.45), c2 = dc * dc, K1 = TX.on && TX.a ? TX.a.mesh : null, K2 = LD.a ? LD.a.mesh : null; /* quand la qualité automatique a réduit la vue, les voitures s'arrêtent plus près aussi (190 m vue entière, 110 m vue au plus court) · jamais la voiture à suivre ni la rivale d'une mission */
  for (const R of TELQ.L) { if (!R.visible || R.parent !== scene) continue; const dx = R.position.x - cp.x, dy = R.position.y - cp.y, dz = R.position.z - cp.z, q = dx * dx + dy * dy + dz * dz; if (q < a2) continue; if (q > c2 && R !== K1 && R !== K2) { R.visible = false; H.push(R); continue; } let P = R.userData.telP; if (!P || now - P.t > 15000) P = R.userData.telP = telParts(R, now);
    for (const m of P.A) if (m.visible && !telLit(m)) { m.visible = false; H.push(m); } if (q > b2) for (const m of P.B) if (m.visible && !telLit(m)) { m.visible = false; H.push(m); } }
  if (typeof HUMANS !== "undefined") for (const h of HUMANS) { if (!h.visible || !h.parent || h === meMesh) continue; const e = h.matrixWorld.elements, dx = e[12] - cp.x, dy = e[13] - cp.y, dz = e[14] - cp.z; if (dx * dx + dy * dy + dz * dz > h2) { h.visible = false; H.push(h); } }
  /* copies en série lointaines (voitures du grand parking, foules, animaux de la ferme : jusqu'à 830 000 triangles d'après le • Graphiste, 23.12 15h47) : le groupe n'est plus dessiné quand sa copie la plus proche ferait moins de 4 pixels à l'écran */
  { const px = renderer.domElement.height / Math.tan(camera.fov * Math.PI / 360); for (const im of TELQ.I) { if (!im.visible || im.parent !== scene) continue; const C = im.__ci, arr = C && C.src ? C.src : im.instanceMatrix.array, n = C && C.src ? C.n : im.count; let S = im.userData.telS; if (S && S.dyn) continue;
      if (!S || S.a !== arr || S.n !== n || (!C && S.v !== im.instanceMatrix.version)) { const k = S && !C && S.a === arr ? (S.k || 0) + 1 : 0; if (k > 3) { im.userData.telS = { dyn: 1 }; continue; } /* copies déplacées à chaque image : laissées telles quelles */ const g = im.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); let x0 = 1e9, y0 = 1e9, z0 = 1e9, x1 = -1e9, y1 = -1e9, z1 = -1e9, sm = 0; for (let i = 0; i < n; i++) { const o = i * 16, x = arr[o + 12], y = arr[o + 13], z = arr[o + 14]; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; if (z < z0) z0 = z; if (z > z1) z1 = z; const s2 = Math.max(arr[o] * arr[o] + arr[o + 1] * arr[o + 1] + arr[o + 2] * arr[o + 2], arr[o + 4] * arr[o + 4] + arr[o + 5] * arr[o + 5] + arr[o + 6] * arr[o + 6], arr[o + 8] * arr[o + 8] + arr[o + 9] * arr[o + 9] + arr[o + 10] * arr[o + 10]); if (s2 > sm) sm = s2; }
        S = im.userData.telS = { a: arr, n, v: im.instanceMatrix.version, k, cx: (x0 + x1) / 2, cy: (y0 + y1) / 2, cz: (z0 + z1) / 2, R: 0.5 * Math.hypot(x1 - x0, y1 - y0, z1 - z0), r: (g.boundingSphere ? g.boundingSphere.radius + g.boundingSphere.center.length() : 1) * Math.sqrt(sm) }; }
      const e = im.matrixWorld.elements, dx = S.cx + e[12] - cp.x, dy = S.cy + e[13] - cp.y, dz = S.cz + e[14] - cp.z, d = Math.sqrt(dx * dx + dy * dy + dz * dz) - S.R; if (d > 80 && S.r * px / d < TELQ.pi) { im.visible = false; H.push(im); } } }
  TELQ.n = H.length; }
function telShow() { const H = TELQ.hid; for (let i = 0; i < H.length; i++) H[i].visible = true; H.length = 0; }
'''
rep("/* V310.309.4 · TRAFIC LOINTAIN (ordinateur)", BLOC + "/* V310.309.4 · TRAFIC LOINTAIN (ordinateur)")

# le temps du rendu seulement : masqué juste avant, remis juste après (même schéma que le trafic lointain)
rep("try { tlodHide(); } catch (e) { tlodShow(); } /* V310.309.4 */",
    "try { tlodHide(); } catch (e) { tlodShow(); } /* V310.309.4 */ try { telHide(); } catch (e) { telShow(); } /* V310.322 */")
rep("if (OCC.hid.length) occShow(); /* V310.319 */ } }",
    "if (OCC.hid.length) occShow(); /* V310.319 */ if (TELQ.hid.length) telShow(); /* V310.322 */ } }")

# qualité automatique : quand c'est le calcul qui freine, ni la définition ni le halo ne baissent
rep('else if ((G.viewK || 1) > 0.56 && !SK("vk")) {',
    'else if ((G.viewK || 1) > 0.56 && !SK("vk")) { /* V310.322 : CPUB_ (plus bas) = c\'est le calcul qui freine */')
rep('const SK = k => DESK && PF.skip && PF.skip[k];',
    'const SK = k => DESK && PF.skip && PF.skip[k]; const CPUB_ = (DESK || TELQ.on) && ((loop.cpu || 0) >= (DESK ? 12.5 : 10) || (!DESK && fps >= 40)); /* V310.322 : quand le calcul de l\'image dépasse 12,5 ms (ordinateur) ou 10 ms (téléphone), baisser la définition ou couper le halo ne rapporte rien (mesures du • Testeur sur l\'iMac et de Thomas sur son iPhone, 23.12) · sur téléphone, entre 40 et 50 i/s, seul le lointain se réduit : la définition et le halo ne bougent que sous 40 i/s, comme avant (Thomas, 23.12 16h01 : image pixelisée) */')
rep('else if (!DESK && FXR.on && PF.pr <= 1.5 + 0.01 && !SK("fx")) { FXR.on = false; FXR.auto = true; }',
    'else if (!DESK && !CPUB_ && FXR.on && PF.pr <= 1.5 + 0.01 && !SK("fx")) { FXR.on = false; FXR.auto = true; }')
rep('else if (PF.pr > Math.max(lo, 1.0) + 0.01 && !SK("pr")) {',
    'else if (!(CPUB_ && !DESK) && PF.pr > Math.max(lo, 1.0) + 0.01 && !SK("pr")) {')
rep('else if (FXR.on && !SK("fx")) { FXR.on = false; FXR.auto = true; }',
    'else if (FXR.on && !CPUB_ && !SK("fx")) { FXR.on = false; FXR.auto = true; }')
rep(' else if (PF.pr > lo + 0.01 && !SK("pr")) {',
    ' else if (!(CPUB_ && !DESK) && PF.pr > lo + 0.01 && !SK("pr")) {')
# la couleur n'est plus jamais retirée quand le nouveau rendu est là (Thomas, 23.12 15h27 : « des fois, l'ancienne version du jeu s'affiche »)
rep('else if (!DESK && fps < 36 && !cv.classList.contains("nograde")) cv.classList.add("nograde"); }',
    'else if (!DESK && fps < 36 && !cv.classList.contains("nograde") && !(TELQ.on && typeof GFX !== "undefined" && GFX.on && GFX.on.lg1)) cv.classList.add("nograde"); }')

# compteur ?fps=1 : nombre d'objets masqués par l'allègement du téléphone
rep('${MMG.live ? " · carte rendu" : MMG.on ? " · carte toile" : ""}',
    '${MMG.live ? " · carte rendu" : MMG.on ? " · carte toile" : ""}${TELQ.on ? " · tél. " + TELQ.n + " masqués" : ""}')

# Seuil du téléphone (essais de Thomas sur son iPhone, 23.12 : 41 i/s de moyenne à 15h30, 42 à 15h58 alors que le calcul passait de 13 à 10 ms) :
#   la qualité automatique du téléphone ne retirait plus rien dès 40 i/s, elle se posait donc toujours juste au-dessus de 40, quel que soit l'allègement.
#   Elle continue maintenant jusqu'à 50 i/s, mais entre 40 et 50 seul le lointain se réduit (la vue, qui retire des dessins). La définition et le halo ne bougent
#   que sous 40 i/s, comme avant, et la définition descend alors en 2 crans (1,6 puis 1,3 puis 1,0) au lieu de 5 :
#   chaque changement de définition recrée les images de travail du rendu, donc un à-coup. ?tel=0 : seuil de 40 et petits crans, comme avant.
rep('PF.bad = (TEL_ ? fps < (PF.c30 ? 25 : 40) :', 'PF.bad = (TEL_ ? fps < (PF.c30 ? 25 : TELQ.on ? 50 : 40) :')
rep('{ PF.pr = Math.max(lo, Math.max(1.0, PF.pr - 0.125)); renderer.setPixelRatio(PF.pr); fxSize(); }', '{ PF.pr = Math.max(lo, Math.max(1.0, PF.pr - (TELQ.on && !DESK ? 0.3 : 0.125))); renderer.setPixelRatio(PF.pr); fxSize(); }')

open(p, "w", encoding="utf-8").write(s)
print("ok")
