/* ===== • Graphiste · Modèles 3D · M3D socle commun [Séries instanciées dans le champ de la caméra] =====
   Sert à tous les lots de modèles 3D posés dans le monde (mobilier de rue, toits…). Un lot = un bloc à part, sa coupure d'URL (?lp1=0, ?lt1=0…) et une fonction qui donne ses poses.
   ?m3d=0 coupe tout. Sur téléphone (PHONE), rien n'est chargé, rien n'est créé, rien n'est parcouru (un test par image).
   Un modèle = un fichier assets/3d/*.glb à un maillage et une matière = 1 série instanciée = 1 dessin au plus, et 0 tant qu'aucune pose n'est en vue.
   RIEN N'APPARAÎT EN ROULANT (Thomas, 23.12.2026 18h14) : une pose n'entre dans sa série que dans le champ de la caméra et à moins de d.r mètres, elle y grandit depuis le sol sur les d.F derniers
   mètres, quand elle ne fait encore que quelques points à l'écran. Un modèle arrivé après la première image ne se montre jamais d'un coup devant le joueur : chacune de ses poses attend d'être
   hors du champ ou dans cette bande lointaine. Les fichiers partent dès l'entrée en jeu, pendant l'écran de chargement, le plus proche du joueur d'abord, un seul à la fois.
   Aucune ombre portée, aucun rayon, rien n'est modifié dans le décor du jeu. */
const M3D = { on: 0, rev: 2, def: {}, keys: [], lots: [], built: 0, play0: 0, t0: 0, tf: 0, tl: 0, busy: 0, rt: 0, seen: 0, drawn: 0, tris: 0, F: 26, gap: 260 };
(function () { try { if (!/[?&]m3d=0(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE)) M3D.on = 1; } catch (e) {} })();
/* un lot : sa clé est aussi sa coupure d'URL (?clé=0) · build() rend 1 quand ses poses sont données, 0 pour être rappelé plus tard (ville pas encore construite) */
function m3dLot(k, build) { let on = M3D.on; try { if (new RegExp("[?&]" + k + "=0(&|$)").test(location.search)) on = 0; } catch (e) { on = 0; } M3D.lots.push({ k, on, build, done: 0 }); return on; }
/* un modèle : f = fichier, s = mètres par unité du modèle (les modèles allégés ont leur plus grande dimension à 1), cap = poses dessinées au plus, r = distance de dessin, F = bande où il grandit */
function m3dDef(k, d) { d.k = k; d.L = []; d.n = 0; d.im = null; d.st = 0; d.r = d.r || 120; d.F = d.F || M3D.F; M3D.def[k] = d; M3D.keys.push(k); return d; }
/* une pose : position du pied, angle autour de la verticale, échelle (celle du modèle par défaut) */
function m3dAdd(k, x, y, z, ry, s) { const d = M3D.def[k]; if (!d) return -1; d.L.push(x, y, z, ry || 0, s || d.s || 1); return d.n++; }
function m3dMake(d, root) { let m0 = null; root.updateMatrixWorld(true); root.traverse(o => { if (o.isMesh && !m0) m0 = o; }); if (!m0) throw new Error("m3d"); const map = [].concat(m0.material)[0].map; if (map) map.encoding = THREE.LinearEncoding;   /* comme les textures du jeu */
  const mat = new THREE.MeshLambertMaterial({ map }); if (d.em) { mat.emissive = new THREE.Color(0xffffff); mat.emissiveMap = map; mat.emissiveIntensity = 0; }
  const im = new THREE.InstancedMesh(m0.geometry, mat, d.cap); im.name = "m3d_" + d.k; im.count = 0; im.visible = false; im.frustumCulled = false; im.castShadow = false; im.receiveShadow = true; im.matrixAutoUpdate = false; im.raycast = function () {}; im.userData.keepCPU = true; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); scene.add(im);
  d.mw = m0.matrixWorld.clone(); d.tri = Math.round((m0.geometry.index ? m0.geometry.index.count : m0.geometry.attributes.position.count) / 3); d.sid = new Int32Array(d.cap).fill(-1); d.sk = new Uint8Array(d.cap); d.sel = []; d.dd = [];
  d.live = new Uint8Array(d.n); if (!M3D.seen) d.live.fill(1);   /* arrivé avant la première image : tout est là d'emblée */
  d.im = im; }
/* un fichier à la fois, celui dont une pose est la plus proche du joueur ou de la caméra, et seulement à moins de d.r + 160 m */
function m3dLoad(now) { if (M3D.busy || now - M3D.tl < (M3D.seen ? M3D.gap : 30) || !THREE.GLTFLoader) return; if (M3D.seen) { if (now - (M3D.tq || 0) < 250) return; M3D.tq = now; } const e = camera.matrixWorld.elements, px = e[12], pz = e[14], c = G.car, qx = c && isFinite(c.x) ? c.x : px, qz = c && isFinite(c.z) ? c.z : pz;
  let best = null, bd = 1e18; for (const k of M3D.keys) { const d = M3D.def[k]; if (d.st || !d.n) continue; const R = d.r + 160, R2 = R * R, L = d.L; let m = 1e18; for (let i = 0; i < d.n; i++) { const x = L[i * 5], z = L[i * 5 + 2], a = (x - px) * (x - px) + (z - pz) * (z - pz), b = (x - qx) * (x - qx) + (z - qz) * (z - qz), v = a < b ? a : b; if (v < m) m = v; } if (m < R2 && m < bd) { bd = m; best = d; } }
  if (!best) return; const d = best; d.st = 1; M3D.busy = 1; M3D.tl = now; const fin = st => { d.st = st; M3D.busy = 0; M3D.tl = performance.now(); };
  try { new THREE.GLTFLoader().load(d.f, g => { try { m3dMake(d, g.scene); fin(2); } catch (e) { fin(3); } }, undefined, () => fin(3)); } catch (e) { fin(3); } }
/* dès l'entrée en jeu, même pendant l'écran de chargement : les poses de chaque lot, puis les fichiers */
function m3dPrep(now) { if (typeof scene === "undefined" || !scene || typeof camera === "undefined" || !camera || typeof G === "undefined" || !G) return false;
  if (!M3D.play0) { if (G.mode !== "play") return false; M3D.play0 = now; }
  if (!M3D.built && now - M3D.t0 > 300) { M3D.t0 = now; let left = 0; for (const l of M3D.lots) { if (!l.on || l.done) continue; let ok = 0; try { ok = l.build(); } catch (e) { ok = 1; } if (ok) l.done = 1; else left++; } if (!left) M3D.built = 1; }
  if (M3D.built && G.mode === "play") m3dLoad(now); return true; }
(function m3dPoll() { if (!M3D.on || M3D.rt) return; try { m3dPrep(performance.now()); } catch (e) {} setTimeout(m3dPoll, 200); })();   /* avant la première image seulement, ensuite c'est m3dTick */
/* à chaque image (30 fois par seconde au plus) : les poses en vue passent dans les séries · une case de série n'est réécrite que si sa pose ou sa taille change */
function m3dFill(cam, now) { cam.updateMatrixWorld(); const e = cam.matrixWorld.elements, px = e[12], pz = e[14];
  const M = M3D.m4 || (M3D.m4 = new THREE.Matrix4()), Q = M3D.q || (M3D.q = new THREE.Quaternion()), P = M3D.p || (M3D.p = new THREE.Vector3()), S = M3D.s || (M3D.s = new THREE.Vector3()), Y = M3D.y || (M3D.y = new THREE.Vector3(0, 1, 0)), FR = M3D.fr || (M3D.fr = new THREE.Frustum());
  FR.setFromProjectionMatrix(M.copy(cam.matrixWorld).invert().premultiply(cam.projectionMatrix)); const PL = FR.planes; let all = 0, tris = 0;
  const nk = typeof nightK === "number" ? nightK : 0;
  for (const k of M3D.keys) { const d = M3D.def[k], im = d.im; if (!im) continue; const L = d.L, n = d.n, R = d.r, R2 = R * R, F = d.F, RL = (R - F) * (R - F), sel = d.sel, dd = d.dd, cap = d.cap, live = d.live, rad = d.s + 7; let c = 0;
    for (let i = 0; i < n; i++) { const j = i * 5, x = L[j], z = L[j + 2], dx = x - px, dz = z - pz, d2 = dx * dx + dz * dz; if (d2 > R2) { live[i] = 1; continue; }
      const y = L[j + 1] + d.s * 0.5; let vu = true; for (let q = 0; q < 6; q++) { const pl = PL[q], nn = pl.normal; if (nn.x * x + nn.y * y + nn.z * z + pl.constant < -rad) { vu = false; break; } }
      if (!vu) { live[i] = 1; continue; } if (!live[i]) { if (d2 < RL) continue; live[i] = 1; }
      sel[c] = i; dd[i] = d2; c++; }
    sel.length = c; if (c > cap) { sel.sort((a, b) => dd[a] - dd[b]); sel.length = cap; sel.sort((a, b) => a - b); c = cap; }
    const A = im.instanceMatrix.array; let dirty = false;
    for (let s = 0; s < c; s++) { const i = sel[s], j = i * 5; let f = (R - Math.sqrt(dd[i])) / F; f = f >= 1 ? 1 : f <= 0 ? 0 : f * f * (3 - 2 * f); const kq = Math.max(1, Math.round(f * 50));
      if (d.sid[s] === i && d.sk[s] === kq) continue; d.sid[s] = i; d.sk[s] = kq; const sc = L[j + 4] * kq / 50; Q.setFromAxisAngle(Y, L[j + 3]); P.set(L[j], L[j + 1], L[j + 2]); S.set(sc, sc, sc); M.compose(P, Q, S).multiply(d.mw); M.toArray(A, s * 16); dirty = true; }
    for (let s = c; s < im.count; s++) d.sid[s] = -1;
    if (dirty) im.instanceMatrix.needsUpdate = true; im.count = c; im.visible = c > 0; all += c; tris += c * d.tri;
    if (d.em) im.material.emissiveIntensity = d.em * nk; }
  M3D.drawn = all; M3D.tris = tris; M3D.seen = 1; }
function m3dHide() { for (const k of M3D.keys) { const d = M3D.def[k]; if (d.im && d.im.visible) { d.im.visible = false; d.im.count = 0; d.sid.fill(-1); } } M3D.drawn = 0; M3D.tris = 0; }
function m3dTick() { if (!M3D.on) return; try { const now = performance.now(); if (!m3dPrep(now)) return; M3D.rt = 1;
    if (G.mode === "map") { if (M3D.drawn) m3dHide(); return; }   /* carte : vus de si haut, ces objets ne font qu'un point */
    if (now - M3D.tf < 30) return; M3D.tf = now; m3dFill(camera, now); } catch (e) {} }
try { window.__M3D = () => M3D; } catch (e) {}
