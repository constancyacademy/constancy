# V310.273 · LOT 1 a · 60 I/S SANS CHANGEMENT VISIBLE (Thomas 12/12 et 15/12 : téléphone ET ordinateur)
# Mesure (centre-ville, vue de rue, téléphone) : 1,15 M de triangles par image · les plus lourds sont des copies dessinées en série
# (arbres 3D proches 13 × 14 k, 9 × 8 k, voitures garées en silhouette, vraies voitures garées) dessinées en entier même DERRIÈRE la caméra.
# Correctif : avant chaque image, on ne garde que les copies devant la caméra (plans gauche, droit et proche du champ de vision, avec le rayon de l'objet).
# Rien ne disparaît à l'écran : ce qui est retiré est hors du champ. Haut et bas du champ jamais coupés (reflets, objets hauts).
# Autres rendus (vue de l'accueil, carte, miroir de l'appartement à moins de 30 m) : tout est redessiné en entier. ?nocull=1 pour comparer.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
CI = r'''/* V310.273 · 60 i/s : copies en série dessinées seulement dans le champ de vision (gauche, droite, devant), rien ne disparaît à l'écran */
const CULLI = { L: [], f: new THREE.Frustum(), m: new THREE.Matrix4(), on: !/[?&]nocull=1/.test(location.search), t: 0, n: 0, k: 0 };
function ciReg(im, fixed) { try { if (!im || im.__ci || im.castShadow || im.parent !== scene || !im.matrix.equals(CULLI.id || (CULLI.id = new THREE.Matrix4()))) return; if (!fixed && im.instanceColor) return;
  if (im.__budH) { im.visible = true; im.__budH = 0; try { BUDH.hid.delete(im); } catch (e) {} } const g = im.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); if (!g.boundingSphere) return;
  im.__ci = { fixed: !!fixed, src: null, col: null, sp: null, n: 0, ver: -1, full: 0, gc: g.boundingSphere.center.clone(), gr: g.boundingSphere.radius }; ciSnap(im); CULLI.L.push(im); } catch (e) {} }
function ciSnap(im) { const C = im.__ci, IM = im.instanceMatrix, n = C.fixed ? IM.count : im.count, e = IM.array.slice(0, n * 16), c = C.gc; C.n = n; C.src = e; if (C.fixed && im.instanceColor && !C.col) C.col = im.instanceColor.array.slice(0, n * 3);
  const sp = C.sp && C.sp.length >= n * 4 ? C.sp : new Float32Array(Math.max(4, n * 4)); for (let i = 0; i < n; i++) { const o = i * 16, sx = e[o] * e[o] + e[o + 1] * e[o + 1] + e[o + 2] * e[o + 2], sy = e[o + 4] * e[o + 4] + e[o + 5] * e[o + 5] + e[o + 6] * e[o + 6], sz = e[o + 8] * e[o + 8] + e[o + 9] * e[o + 9] + e[o + 10] * e[o + 10];
    sp[i * 4] = e[o] * c.x + e[o + 4] * c.y + e[o + 8] * c.z + e[o + 12]; sp[i * 4 + 1] = e[o + 1] * c.x + e[o + 5] * c.y + e[o + 9] * c.z + e[o + 13]; sp[i * 4 + 2] = e[o + 2] * c.x + e[o + 6] * c.y + e[o + 10] * c.z + e[o + 14]; sp[i * 4 + 3] = C.gr * Math.sqrt(Math.max(sx, sy, sz)) + 0.5; }
  C.sp = sp; C.ver = IM.version; C.full = 0; }
function ciScan() { const now = performance.now(); if (now - CULLI.t < 1000) return; CULLI.t = now;
  try { [VEG.flam.near, VEG.royal.near].forEach(im => ciReg(im, false)); } catch (e) {} try { ciReg(PALMX.near, false); } catch (e) {}
  try { for (const k in PARK3D.G) { const P3 = PARK3D.G[k]; ciReg(P3.box, true); (P3.sets || []).forEach(q => q.parts.forEach(im => ciReg(im, false))); } } catch (e) {} }
function cullInst(cam) { if (!CULLI.on) cam = null; try { ciScan(); } catch (e) {} if (!CULLI.L.length) return;
  if (cam && typeof MIR !== "undefined" && MIR.g && MIR.g.visible) { try { const p = MIR.g.position; if (Math.hypot(cam.position.x - p.x, cam.position.z - p.z) < 30) cam = null; } catch (e) { cam = null; } } /* miroir de l'appartement : il montre ce qui est derrière */
  let P0 = null, P1 = null, P5 = null; if (cam) { cam.updateMatrixWorld(); CULLI.m.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); CULLI.f.setFromProjectionMatrix(CULLI.m); P0 = CULLI.f.planes[0]; P1 = CULLI.f.planes[1]; P5 = CULLI.f.planes[5]; }
  let tn = 0, tk = 0; for (const im of CULLI.L) { const C = im.__ci, IM = im.instanceMatrix; if (IM.version !== C.ver) ciSnap(im); if (cam && !im.visible) continue; const n = C.n, S = C.src, A = IM.array, col = C.col;
    if (!cam) { if (C.full) continue; A.set(S); if (col) im.instanceColor.array.set(col); im.count = n; C.full = 1; }
    else { const sp = C.sp, ca = col ? im.instanceColor.array : null, a0 = P0.normal, a1 = P1.normal, a5 = P5.normal, c0 = P0.constant, c1 = P1.constant, c5 = P5.constant; let k = 0;
      for (let i = 0; i < n; i++) { const j = i * 4, x = sp[j], y = sp[j + 1], z = sp[j + 2], r = sp[j + 3]; if (r <= 0.5) continue; if (a0.x * x + a0.y * y + a0.z * z + c0 < -r || a1.x * x + a1.y * y + a1.z * z + c1 < -r || a5.x * x + a5.y * y + a5.z * z + c5 < -r) continue;
        if (k !== i || C.full !== 2) { A.set(S.subarray(i * 16, i * 16 + 16), k * 16); if (ca) { ca[k * 3] = col[i * 3]; ca[k * 3 + 1] = col[i * 3 + 1]; ca[k * 3 + 2] = col[i * 3 + 2]; } } k++; }
      im.count = k; C.full = 0; tn += n; tk += k; }
    IM.needsUpdate = true; if (col) im.instanceColor.needsUpdate = true; C.ver = IM.version; }
  if (cam) { CULLI.n = tn; CULLI.k = tk; } }
window.__CULLI = () => CULLI;
'''
rep('const BUDH = { list: [], t: 0, hid: new Set(), v: new WeakMap(), st: 0 };', CI + 'const BUDH = { list: [], t: 0, hid: new Set(), v: new WeakMap(), st: 0 };')
rep('scene.traverse(o => { if (o.frustumCulled === false && (o.isMesh || o.isPoints) && o.geometry) {', 'scene.traverse(o => { if (o.frustumCulled === false && !o.__ci && (o.isMesh || o.isPoints) && o.geometry) {')
rep('renderer.render(scene, camera); noirTest(); }', 'try { cullInst(camera); } catch (e) {} renderer.render(scene, camera); noirTest(); }')
rep('renderer.setRenderTarget(HOMEVIEW.rt); renderer.render(scene, c);', 'renderer.setRenderTarget(HOMEVIEW.rt); try { cullInst(null); } catch (e) {} renderer.render(scene, c);')
rep('renderer.clear(); renderer.render(scene, cam); const buf = new Uint8Array(px * px * 4);', 'renderer.clear(); try { cullInst(null); } catch (e) {} renderer.render(scene, cam); const buf = new Uint8Array(px * px * 4);')
rep('if (!L.length) return; /* PLACEHOLDER */', '', 0)
# collisions au sol : toujours toutes les copies
rep('const N = Math.min(o.count, 6000); for (let i = 0; i < N; i++) { o.getMatrixAt(i, _solM);', 'const N = Math.min(o.__ci ? o.__ci.n : o.count, 6000); for (let i = 0; i < N; i++) { if (o.__ci) _solM.fromArray(o.__ci.src, i * 16); else o.getMatrixAt(i, _solM);')
open(dst, "w", encoding="utf-8").write(s); print("ok")
