/* ===== • Graphiste · Modèles 3D · M3D socle commun [Séries instanciées autour de la caméra] =====
   Sert à tous les lots de modèles 3D posés dans le monde (mobilier de rue, toits, campagne…). Un lot = un bloc à part, sa coupure d'URL (?lp1=0, ?lt1=0…) et une fonction qui donne ses poses.
   ?m3d=0 coupe tout. Sur téléphone (PHONE), rien n'est chargé, rien n'est créé, rien n'est parcouru (un test par image).
   Un modèle = un fichier assets/3d/*.glb à un maillage et une matière = 1 série instanciée = 1 dessin au plus, et 0 tant qu'aucune pose n'est proche.
   Rien ne se dessine de loin : seules les poses à moins de d.r mètres de la caméra entrent dans la série (les plus proches d'abord, d.cap au plus), elles grandissent
   depuis le sol sur les M3D.F derniers mètres (aucune apparition d'un coup en roulant). Derrière la caméra, rien au-delà de 20 m.
   Les fichiers arrivent un par un après l'entrée en jeu, seulement si une pose est à portée. Aucune ombre portée, aucun rayon, rien n'est modifié dans le décor du jeu. */
const M3D = { on: 0, rev: 1, def: {}, keys: [], lots: [], built: 0, play0: 0, t0: 0, tf: 0, tl: 0, busy: 0, drawn: 0, tris: 0, F: 14, gap: 1100 };
(function () { try { if (!/[?&]m3d=0(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE)) M3D.on = 1; } catch (e) {} })();
/* un lot : sa clé est aussi sa coupure d'URL (?clé=0) · build() rend 1 quand ses poses sont données, 0 pour être rappelé plus tard (zone pas encore construite) */
function m3dLot(k, build) { let on = M3D.on; try { if (new RegExp("[?&]" + k + "=0(&|$)").test(location.search)) on = 0; } catch (e) { on = 0; } M3D.lots.push({ k, on, build, done: 0, n: 0 }); return on; }
/* un modèle : f = fichier, s = mètres par unité du modèle (les modèles allégés ont leur plus grande dimension à 1), cap = poses dessinées au plus, r = distance de dessin */
function m3dDef(k, d) { d.k = k; d.L = []; d.n = 0; d.im = null; d.st = 0; d.r = d.r || 78; M3D.def[k] = d; M3D.keys.push(k); return d; }
/* une pose : position du pied, angle autour de la verticale, échelle (celle du modèle par défaut) */
function m3dAdd(k, x, y, z, ry, s) { const d = M3D.def[k]; if (!d) return -1; d.L.push(x, y, z, ry || 0, s || d.s || 1); return d.n++; }
function m3dMake(d, root) { let m0 = null; root.updateMatrixWorld(true); root.traverse(o => { if (o.isMesh && !m0) m0 = o; }); if (!m0) throw new Error("m3d"); const map = [].concat(m0.material)[0].map; if (map) map.encoding = THREE.LinearEncoding;   /* comme les textures du jeu */
  const mat = new THREE.MeshLambertMaterial({ map }); if (d.em) { mat.emissive = new THREE.Color(0xffffff); mat.emissiveMap = map; mat.emissiveIntensity = 0; }
  const im = new THREE.InstancedMesh(m0.geometry, mat, d.cap); im.name = "m3d_" + d.k; im.count = 0; im.visible = false; im.frustumCulled = false; im.castShadow = false; im.receiveShadow = true; im.matrixAutoUpdate = false; im.raycast = function () {}; im.userData.keepCPU = true; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); scene.add(im);
  d.mw = m0.matrixWorld.clone(); d.tri = Math.round((m0.geometry.index ? m0.geometry.index.count : m0.geometry.attributes.position.count) / 3); d.sid = new Int32Array(d.cap).fill(-1); d.sk = new Uint8Array(d.cap); d.sel = []; d.dd = []; d.t1 = performance.now(); d.im = im; }
/* un fichier à la fois, M3D.gap ms entre deux, seulement pour un modèle dont une pose est à moins de d.r + 140 m */
function m3dLoad(cam, now) { if (M3D.busy || now - M3D.tl < M3D.gap || !THREE.GLTFLoader) return; const e = cam.matrixWorld.elements, px = e[12], pz = e[14];
  for (const k of M3D.keys) { const d = M3D.def[k]; if (d.st || !d.n) continue; const R = d.r + 140, R2 = R * R, L = d.L; let near = false; for (let i = 0; i < d.n && !near; i++) { const dx = L[i * 5] - px, dz = L[i * 5 + 2] - pz; near = dx * dx + dz * dz < R2; } if (!near) continue;
    d.st = 1; M3D.busy = 1; M3D.tl = now; const fin = st => { d.st = st; M3D.busy = 0; M3D.tl = performance.now(); };
    try { new THREE.GLTFLoader().load(d.f, g => { try { m3dMake(d, g.scene); fin(2); } catch (e) { fin(3); } }, undefined, () => fin(3)); } catch (e) { fin(3); } return; } }
/* à chaque image (30 fois par seconde au plus) : les poses proches passent dans les séries · une case de série n'est réécrite que si sa pose ou sa taille change */
function m3dFill(cam, now) { const e = cam.matrixWorld.elements, px = e[12], pz = e[14]; let fx = -e[8], fz = -e[10]; const fl = Math.hypot(fx, fz) || 1; fx /= fl; fz /= fl;
  const M = M3D.m4 || (M3D.m4 = new THREE.Matrix4()), Q = M3D.q || (M3D.q = new THREE.Quaternion()), P = M3D.p || (M3D.p = new THREE.Vector3()), S = M3D.s || (M3D.s = new THREE.Vector3()), Y = M3D.y || (M3D.y = new THREE.Vector3(0, 1, 0)); let all = 0, tris = 0;
  const nk = typeof nightK === "number" ? nightK : 0;
  for (const k of M3D.keys) { const d = M3D.def[k], im = d.im; if (!im) continue; const L = d.L, n = d.n, R = d.r, R2 = R * R, sel = d.sel, dd = d.dd, cap = d.cap; let c = 0;
    for (let i = 0; i < n; i++) { const j = i * 5, dx = L[j] - px, dz = L[j + 2] - pz, d2 = dx * dx + dz * dz; if (d2 > R2 || (d2 > 400 && dx * fx + dz * fz < -12)) continue; sel[c] = i; dd[i] = d2; c++; }
    sel.length = c; if (c > cap) { sel.sort((a, b) => dd[a] - dd[b]); sel.length = cap; sel.sort((a, b) => a - b); c = cap; }
    const A = im.instanceMatrix.array, age = Math.min(1, (now - d.t1) / 700); let dirty = false;
    for (let s = 0; s < c; s++) { const i = sel[s], j = i * 5; let f = (R - Math.sqrt(dd[i])) / M3D.F; f = f >= 1 ? 1 : f <= 0 ? 0 : f * f * (3 - 2 * f); f *= age * (2 - age); const kq = Math.max(1, Math.round(f * 40));
      if (d.sid[s] === i && d.sk[s] === kq) continue; d.sid[s] = i; d.sk[s] = kq; const sc = L[j + 4] * kq / 40; Q.setFromAxisAngle(Y, L[j + 3]); P.set(L[j], L[j + 1], L[j + 2]); S.set(sc, sc, sc); M.compose(P, Q, S).multiply(d.mw); M.toArray(A, s * 16); dirty = true; }
    for (let s = c; s < im.count; s++) d.sid[s] = -1;
    if (dirty) im.instanceMatrix.needsUpdate = true; im.count = c; im.visible = c > 0; all += c; tris += c * d.tri;
    if (d.em) im.material.emissiveIntensity = d.em * nk; }
  M3D.drawn = all; M3D.tris = tris; }
function m3dHide() { for (const k of M3D.keys) { const d = M3D.def[k]; if (d.im && d.im.visible) { d.im.visible = false; d.im.count = 0; d.sid.fill(-1); } } M3D.drawn = 0; M3D.tris = 0; }
function m3dTick() { if (!M3D.on) return; try { if (typeof scene === "undefined" || !scene || typeof camera === "undefined" || !camera || typeof G === "undefined" || !G) return; const now = performance.now();
    if (!M3D.play0) { if (G.mode !== "play") return; M3D.play0 = now; }
    if (!M3D.built && now - M3D.play0 > 900 && now - M3D.t0 > 700) { M3D.t0 = now; let left = 0; for (const l of M3D.lots) { if (!l.on || l.done) continue; let ok = 0; try { ok = l.build(); } catch (e) { ok = 1; } if (ok) l.done = 1; else left++; } if (!left) M3D.built = 1; }
    if (G.mode === "map") { if (M3D.drawn) m3dHide(); return; }   /* carte : vus de si haut, ces objets ne font qu'un point */
    if (G.mode === "play") m3dLoad(camera, now); if (now - M3D.tf < 30) return; M3D.tf = now; m3dFill(camera, now); } catch (e) {} }
try { window.__M3D = () => M3D; } catch (e) {}
