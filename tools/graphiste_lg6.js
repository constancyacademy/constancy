/* ===== • Graphiste · LG6 façades vivantes [Avenue du départ : stores en relief et enseignes néon] =====
   ACCEPTÉ PAR THOMAS LE 23.12.2026 À 10h04 (« oui à tout », lettre B) : actif par défaut sur ordinateur, ?lg6=0 pour le couper. Coupé, rien n'est chargé, rien n'est créé, rien n'est parcouru (un test par image).
   Modèles dans assets/3d/ (lg6_store.glb, lg6_neon_flamant.glb, lg6_neon_palmier.glb, lg6_neon_glace.glb), chargés un par un après l'entrée en jeu, près du départ.
   Une série instanciée par modèle (les stores en deux couleurs) : aucun dessin en plus tant que rien n'est proche, aucune ombre, aucune collision
   (tout est accroché aux murs, à plus de 2,5 m du sol). Rien n'est modifié dans les bâtiments : les stores se posent sur les stores peints
   des vitrines (texture shopfront1), relevés dans la scène, et les enseignes entre les montants des tours.
   Zone : LG6.av (l'avenue du départ et ses deux premières rues). Pas sur téléphone dans cette 1re version. */
const LG6 = { on: 0, rev: 5, p: 0, t0: 0, tp: 0, scans: 0, vide: 0, rows: [], seen: {}, mesh: {}, list: {}, drawn: 0, pas: 6,
  av: { x: 0, z0: -132, z1: 124, rues: [0, 56], dx: 48 },   /* façades sur l'avenue (axe x) entre z0 et z1, et sur les rues d'axe z = rues, à moins de dx de l'avenue */
  def: { store: { f: "lg6_store", cap: 64, r: 170, box: [0.988, 0.778, 0.636] } },   /* store rayé · box = largeur, hauteur, profondeur du modèle */
  ens: [ { k: "neonA", f: "lg6_neon_flamant", cap: 12, r: 200, box: [0.863, 0.998, 0.128], s: 2.5, y: 5.5, em: 0.9, dos: 0.25 },
         { k: "neonB", f: "lg6_neon_palmier", cap: 12, r: 200, box: [0.778, 0.997, 0.151], s: 2.7, y: 5.5, em: 0.9, dos: 0.25 },
         { k: "neonC", f: "lg6_neon_glace", cap: 12, r: 200, box: [0.686, 0.998, 0.103], s: 2.7, y: 5.5, em: 0.9, dos: 0.25 } ] };   /* enseignes néon, figure sur la face +z du modèle : s = hauteur posée en m, y = bas de l'enseigne, em = lueur de nuit, dos = deux faces dos à dos, chacune avancée de cette part de l'épaisseur (0 = une seule face) */
(function () { try { if (!/[?&]lg6=0(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE)) LG6.on = 1; for (const d of LG6.ens) LG6.def[d.k] = d; } catch (e) {} })();
/* relevé des vitrines : chaque boîte de vitrine (24 sommets) des morceaux fusionnés du jeu, lue une fois, tant que le jeu garde sa copie en mémoire */
function lg6Scan() { if (typeof DM === "undefined" || !DM || !DM.shopRow) return 0; let add = 0; const v = new THREE.Vector3(), V = LG6.av;
  scene.traverse(o => { if (!o.isMesh || o.userData.lg6s) return; const m = o.material, t = m === DM.shopRow ? 1 : DM.shopRow2 && m === DM.shopRow2 ? 2 : 0; if (!t) return;
    const P = o.geometry && o.geometry.attributes && o.geometry.attributes.position; if (!P || !P.array || P.array.length < 72 || P.count < 24) return; o.userData.lg6s = 1; o.updateMatrixWorld();
    for (let i = 0; i + 24 <= P.count; i += 24) { let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, z0 = 1e9, z1 = -1e9, ok = true;
      for (let k = 0; k < 24; k++) { v.fromBufferAttribute(P, i + k).applyMatrix4(o.matrixWorld); if (v.x < x0) x0 = v.x; if (v.x > x1) x1 = v.x; if (v.y < y0) y0 = v.y; if (v.y > y1) y1 = v.y; if (v.z < z0) z0 = v.z; if (v.z > z1) z1 = v.z; }
      for (let k = 0; k < 24 && ok; k++) { v.fromBufferAttribute(P, i + k).applyMatrix4(o.matrixWorld); ok = (Math.abs(v.x - x0) < 0.02 || Math.abs(v.x - x1) < 0.02) && (Math.abs(v.y - y0) < 0.02 || Math.abs(v.y - y1) < 0.02) && (Math.abs(v.z - z0) < 0.02 || Math.abs(v.z - z1) < 0.02); }
      const h = y1 - y0; if (!ok || h < 2.6 || h > 6 || x1 - x0 < 4 || z1 - z0 < 4) continue;
      if (x1 < V.x - V.dx - 60 || x0 > V.x + V.dx + 60 || z1 < V.z0 - 60 || z0 > V.z1 + 60) continue;
      const key = Math.round(x0 * 2) + "," + Math.round(z0 * 2) + "," + Math.round(x1 * 2) + "," + Math.round(z1 * 2); if (LG6.seen[key]) continue; LG6.seen[key] = 1; LG6.rows.push([t, x0, z0, x1, z1, y0, y1]); add++; } });
  return add; }
/* une façade donne sur une rue quand l'axe d'une chaussée passe à moins de 17,5 m devant elle (axes tous les 56 m) : rend cet axe, sinon null */
function lg6Rue(p, n) { const a = Math.round((p + 392) / 56) * 56 - 392, d = (a - p) * n; return d > 6 && d < 17.5 ? a : null; }
/* liste des poses par série : [x, y, z, angle, sx, sy, sz] */
function lg6Build() { const D = LG6.def, bx = D.store.box, V = LG6.av, S = [], S2 = [], E = {}; for (const d of LG6.ens) E[d.k] = [];
  const face = (x0, z0, x1, z1, f) => f === 0 ? { n: [0, 1], L: x1 - x0, ax: lg6Rue(z1, 1), at: u => [x0 + u, z1], ry: 0 } : f === 1 ? { n: [0, -1], L: x1 - x0, ax: lg6Rue(z0, -1), at: u => [x1 - u, z0], ry: Math.PI }
    : f === 2 ? { n: [1, 0], L: z1 - z0, ax: lg6Rue(x1, 1), at: u => [x1, z1 - u], ry: Math.PI / 2 } : { n: [-1, 0], L: z1 - z0, ax: lg6Rue(x0, -1), at: u => [x0, z0 + u], ry: -Math.PI / 2 };
  const ok = (F, p) => F.n[0] ? F.ax === V.x && p[1] >= V.z0 && p[1] <= V.z1 : V.rues.indexOf(F.ax) >= 0 && Math.abs(p[0] - V.x) <= V.dx;
  for (const [t, x0, z0, x1, z1, y0, y1] of LG6.rows) { if (t !== 1) continue; const h = y1 - y0;   /* shopfront1 : 3 boutiques par motif, store rose, turquoise, rose (parts de la largeur du motif relevées sur la texture) */
    for (let f = 0; f < 4; f++) { const F = face(x0, z0, x1, z1, f); if (F.ax === null) continue; const nt = Math.max(1, Math.round(F.L / (h * 2.05))), tile = F.L / nt;
      for (let k = 0; k < nt; k++) [[0.1525, 0.305, 0], [0.505, 0.32, 1], [0.85, 0.30, 0]].forEach(([c, w, col]) => { const p = F.at((k + c) * tile); if (!ok(F, p)) return; const sx = w * tile / bx[0], sy = 0.135 * h / bx[1], sz = 0.18 * h / bx[2], off = bx[2] / 2 * sz + 0.03;   /* le store peint occupe les 14 % du haut de la vitrine : le store en relief s'arrête au même niveau, le nom de la boutique reste lisible dessous */
        (col ? S2 : S).push([p[0] + F.n[0] * off, y1 - 0.14 * h, p[1] + F.n[1] * off, F.ry, sx, sy, sz]); }); } }
  const BB = typeof BLOCK_BOXES !== "undefined" && BLOCK_BOXES, ne = LG6.ens.length; let q = 0;
  if (BB && ne) BB.forEach(L => L.forEach(b => { if (b.length < 8 || !(b[6] > 0)) return; const x0 = b[0], z0 = b[1], x1 = b[2], z1 = b[3];   /* tours du centre, hors tours rondes : une enseigne tous les LG6.pas montants, à mi-chemin entre deux montants, perpendiculaire au mur */
    for (let f = 0; f < 4; f++) { const F = face(x0, z0, x1, z1, f); if (F.ax === null) continue; const n = Math.max(2, Math.round(F.L / 2.5));
      for (let k = 2; k < n - 1; k += LG6.pas) { const p = F.at((k + 0.5) * F.L / n); if (!ok(F, p)) continue; const d = LG6.ens[q++ % ne], s = d.s, off = d.box[0] / 2 * s + 0.06, ry = F.ry + Math.PI / 2, x = p[0] + F.n[0] * off, z = p[1] + F.n[1] * off;
        if (!d.dos) { E[d.k].push([x, d.y, z, ry, s, s, s]); continue; }
        const g = d.box[2] * s * d.dos;   /* deux faces dos à dos, les fonds l'un dans l'autre : la figure se lit dans les deux sens de la rue */
        const sn = Math.sin(ry), cs = Math.cos(ry); E[d.k].push([x + sn * g, d.y, z + cs * g, ry, s, s, s, sn, cs], [x - sn * g, d.y, z - cs * g, ry + Math.PI, s, s, s, -sn, -cs]); } } }));
  LG6.list = Object.assign({ store: S, store2: S2 }, E); for (const k in LG6.mesh) LG6.mesh[k].mats = null; }
/* la texture du store, son rose tourné vers une couleur des vitrines peintes (aucun fichier en plus) */
function lg6Teinte(map, cr, cg, cb) { const img = map.image, c = document.createElement("canvas"); c.width = img.width; c.height = img.height; const g = c.getContext("2d"); g.drawImage(img, 0, 0); const id = g.getImageData(0, 0, c.width, c.height), a = id.data;
  for (let i = 0; i < a.length; i += 4) { const m = a[i] - a[i + 1]; if (m > 0) { const g0 = a[i + 1]; a[i] = Math.min(255, g0 + cr * m); a[i + 1] = Math.min(255, g0 + cg * m); a[i + 2] = Math.min(255, g0 + cb * m); } } g.putImageData(id, 0, 0);
  const t = new THREE.CanvasTexture(c); t.flipY = map.flipY; t.encoding = map.encoding; t.wrapS = map.wrapS; t.wrapT = map.wrapT; t.offset.copy(map.offset); t.repeat.copy(map.repeat); t.anisotropy = map.anisotropy; return t; }
function lg6Make(k, root) { let m0 = null; root.updateMatrixWorld(true); root.traverse(o => { if (o.isMesh && !m0) m0 = o; }); if (!m0) return; const d = LG6.def[k], map = [].concat(m0.material)[0].map; if (map) map.encoding = THREE.LinearEncoding;   /* comme les textures du jeu */
  const mk = (key, mp) => { const mat = new THREE.MeshLambertMaterial({ map: mp }); if (d.em) { mat.emissive = new THREE.Color(0xffffff); mat.emissiveMap = mp; mat.emissiveIntensity = d.em0 || 0.15; }
    const im = new THREE.InstancedMesh(m0.geometry, mat, d.cap); im.name = "lg6_" + key; im.count = 0; im.visible = false; im.frustumCulled = false; im.castShadow = false; im.receiveShadow = false; im.matrixAutoUpdate = false; im.raycast = function () {}; im.userData.keepCPU = true; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); scene.add(im);
    LG6.mesh[key] = { im, mw: m0.matrixWorld.clone(), d, mats: null, sig: -1 }; };
  if (k !== "store" || !map || !map.image) { mk(k, map); LG6.tp = 0; return; }
  let a = map, b = map; try { a = lg6Teinte(map, 0.943, 0.30, 0.53); b = lg6Teinte(map, 0.344, 0.783, 0.854); } catch (e) {}   /* rose (206, 70, 118) et turquoise (79, 172, 187) relevés sur la texture des vitrines */
  mk("store", a); mk("store2", b); LG6.tp = 0; }
function lg6Load() { if (LG6.p || !THREE.GLTFLoader) return; LG6.p = 1; const L = new THREE.GLTFLoader(), ks = Object.keys(LG6.def); let i = 0;
  const next = () => { if (i >= ks.length) return; const k = ks[i++], go = () => setTimeout(next, 1200); try { L.load("assets/3d/" + LG6.def[k].f + ".glb", g => { try { lg6Make(k, g.scene); } catch (e) {} go(); }, undefined, go); } catch (e) { go(); } }; next(); }
/* 4 fois par seconde : les poses proches et devant la caméra passent dans les séries (16 nombres par pose), les plus proches d'abord · le reste n'est pas dessiné */
function lg6Fill(cam) { const e = cam.matrixWorld.elements, px = e[12], pz = e[14], fx = -e[8], fz = -e[10], ids = LG6.ids || (LG6.ids = []), dd = LG6.dd || (LG6.dd = []); let all = 0;
  for (const key in LG6.mesh) { const o = LG6.mesh[key], L = LG6.list[key] || [];
    if (!o.mats) { const M = new THREE.Matrix4(), q = new THREE.Quaternion(), P = new THREE.Vector3(), S = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0); o.mats = new Float32Array(L.length * 16); o.sig = -1;
      L.forEach((it, i) => { q.setFromAxisAngle(Y, it[3]); P.set(it[0], it[1], it[2]); S.set(it[4], it[5], it[6]); M.compose(P, q, S).multiply(o.mw); M.toArray(o.mats, i * 16); }); }
    const im = o.im, A = im.instanceMatrix.array, r2 = o.d.r * o.d.r, cap = o.d.cap; let n = 0, sig = 7; ids.length = 0;
    for (let i = 0; i < L.length; i++) { const it = L[i], dx = it[0] - px, dz = it[2] - pz, d2 = dx * dx + dz * dz; if (d2 > r2 || dx * fx + dz * fz < -30) continue;
      if (it.length > 7 && it[7] * dx + it[8] * dz > 0.26 * Math.sqrt(d2)) continue;   /* enseigne à deux faces : la face qui tourne le dos à la caméra n'est pas dessinée (les deux le sont à moins de 15° de la tranche) */
      dd[i] = d2; ids.push(i); }
    if (ids.length > cap) { ids.sort((a, b) => dd[a] - dd[b]); ids.length = cap; ids.sort((a, b) => a - b); }
    n = ids.length; for (let j = 0; j < n; j++) sig = (sig * 31 + ids[j] + 1) | 0;
    if (sig !== o.sig) { o.sig = sig; for (let j = 0; j < n; j++) A.set(o.mats.subarray(ids[j] * 16, ids[j] * 16 + 16), j * 16); im.instanceMatrix.needsUpdate = true; } im.count = n; im.visible = n > 0; all += n;
    if (o.d.em) im.material.emissiveIntensity = (o.d.em0 || 0.15) + o.d.em * (typeof nightK === "number" ? nightK : 0); }
  LG6.drawn = all; }
function lg6Tick() { if (!LG6.on) return; try { if (typeof scene === "undefined" || !scene || typeof camera === "undefined" || !camera) return; const now = performance.now();
    if (LG6.scans < 12 && now - LG6.t0 > 1500) { LG6.t0 = now; const a = lg6Scan(); if (LG6.rows.length) LG6.scans++; else if (++LG6.vide > 80) LG6.scans = 12; if (a || !LG6.list.store) lg6Build(); }   /* 12 passages après les premières vitrines trouvées, 2 min d'essais au plus */
    if (now - LG6.tp < 250) return; LG6.tp = now;
    const e = camera.matrixWorld.elements, V = LG6.av, near = Math.abs(e[12] - V.x) < V.dx + 250 && e[14] > V.z0 - 250 && e[14] < V.z1 + 250;
    if (!LG6.p && near && typeof G !== "undefined" && G && G.mode === "play") lg6Load();
    if (LG6.p) lg6Fill(camera); } catch (e) {} }
