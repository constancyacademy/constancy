/* ===== • Graphiste · LR3 passants réalistes [De vraies personnes à la place des corps actuels, et des silhouettes réalistes au loin en 1 seul dessin] =====
   Demande de Thomas du 23.12.2026 à 09h24 : « pas des gens en cubes, des gens réels qui marchent dans la rue, qui marchent comme dans la rue ».
   Actif par défaut sur ordinateur, ?lr3=0 pour le couper. Coupé, rien n'est chargé et les passants restent ceux du jeu.
   Qui est habillé : les passants des trottoirs (peds, avec leurs enfants tenus par la main, leurs bébés et leurs verres), les piétons des passages (CROSS.list),
   les promeneurs (WALKERS) et les joggeurs (joggers). Le joueur, les clients et les personnages des missions ne sont pas touchés.
   Comment : le groupe du passant reste le même (position, vitesse, évitement, photo, pas, ombre ronde). Seul son corps est remplacé par un modèle Tripo riggé
   (1 maillage, 1 matériau, 7 500 triangles, squelette mixamorig) dont les clips portent les noms du jeu : animHuman et setClip les jouent sans changement.
   Coût mesuré sur main-315 : un passant du jeu = 4 à 7 dessins (jusqu'à 42 avec un bébé) et 15 000 à 34 000 triangles · un passant réaliste = 1 dessin et 7 500 triangles.
   Au loin (plus de LR3.far mètres) : une seule InstancedMesh pour toutes les silhouettes (planche de 8 directions × 4 images de marche par personnage), à la place
   d'une silhouette en tubes par passant. Les promeneurs, visibles jusqu'à 350 m, y passent aussi au lieu de garder leur corps complet.
   Un passant n'est jamais changé sous les yeux du joueur : il l'est quand il est caché, hors champ ou au loin.
   Fichiers dans assets/lr3/, chargés un par un après l'entrée en jeu : 11 modèles (.glb, 180 à 214 Ko) et lointains.webp. */
const LR3 = { on: 0, rev: 2, p: 0, ok: 0, t0: 0, n: 0, k: 0, far: 60, U: 1.23, cap: 256, hat: 1, hg: {}, hm: null, hc: [0xc8102e, 0xeee6d8, 0x1f5a3a, 0x1d2c55, 0xd9a531, 0xff6fb5, 0x8a8f99], farC: 0xdcdcdc, farN: 0.6, src: {}, im: null, prox: [], q: [], fr: null, pm: null,
  /* clé du fichier, taille réelle en mètres, âge (0 adulte, 1 enfant, 2 personne âgée), bonnet permis (0 : le modèle porte déjà un couvre-chef). La ligne de la planche des lointains suit cet ordre. */
  list: [["pm1", 1.80, 0, 1], ["pf2", 1.66, 0, 1], ["pm2", 1.85, 0, 1], ["pf7", 1.69, 0, 1], ["pm4", 1.76, 0, 1], ["pf3", 1.58, 2, 1], ["pm5", 1.90, 0, 1], ["pf6", 1.71, 0, 1], ["pm6", 1.82, 0, 0], ["pm3", 1.70, 2, 0], ["pe1", 1.22, 1, 1]],
  adults: ["pm1", "pf2", "pm2", "pf7", "pm4", "pf3", "pm5", "pf6", "pm6", "pm3"], kids: ["pe1"], run: ["pf6", "pm4"] };
(function () { try { if (!/[?&]lr3=0(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE)) LR3.on = 1; } catch (e) {} })();
/* un modèle chargé : scène source (clonée pour chaque passant), clips par nom, hauteur et pied du maillage */
function lr3Src(d, row, g) { const sc = g.scene; sc.updateMatrixWorld(true); let mesh = null;
  sc.traverse(o => { if (!o.isSkinnedMesh) return; mesh = mesh || o; o.castShadow = false; o.receiveShadow = false; const m = o.material; if (m) { m.metalness = 0; m.metalnessMap = null; if (m.roughness < 0.6) m.roughness = 0.6; if (m.map) m.map.encoding = THREE.LinearEncoding; /* comme les corps du jeu (HQ) : le rendu du jeu ne convertit pas les couleurs, une texture décodée sortirait presque noire */ } });
  if (!mesh) return; mesh.geometry.computeBoundingBox(); const b = mesh.geometry.boundingBox, h0 = b.max.y - b.min.y; if (!(h0 > 0.01)) return;
  mesh.geometry.boundingSphere = b.getBoundingSphere(new THREE.Sphere()); mesh.geometry.boundingSphere.radius *= 1.6; /* calculée ici, une fois : le jeu libère la copie des sommets après leur envoi à la carte graphique, three ne pourrait plus la calculer (rayon NaN, message d'erreur, passant jamais écarté hors champ). × 1,6 : les gestes sortent de la pose de repos. */
  const cs = {}; (g.animations || []).forEach(a => { cs[a.name] = a; }); if (!cs.Walk_Loop || !cs.Idle_Loop) return;
  let zf = 0; { const P = mesh.geometry.attributes.position, y1 = b.min.y + 0.40 * h0, y2 = b.min.y + 0.52 * h0, xm = 0.1 * h0; for (let i = 0; i < P.count; i++) { const y = P.getY(i); if (y > y1 && y < y2 && Math.abs(P.getX(i)) < xm) { const z = P.getZ(i); if (z > zf) zf = z; } } } /* avancée du ventre (manteau compris) : le bébé porté se pose juste devant, jamais dans le vêtement */
  let hd = null; try { /* la tête, mesurée sur le modèle (sommets tenus par l'os de la tête) : centre et rayons au niveau du front, pour y poser un bonnet */
    const sk = mesh.skeleton, hi = sk ? sk.bones.findIndex(q => /Head$/i.test(q.name)) : -1, P = mesh.geometry.attributes.position, SI = mesh.geometry.attributes.skinIndex, SW = mesh.geometry.attributes.skinWeight;
    if (hi >= 0 && SI && SW && d[3]) { const I = []; let top = -1e9; for (let i = 0; i < P.count; i++) { const w = [SW.getX(i), SW.getY(i), SW.getZ(i), SW.getW(i)], q = [SI.getX(i), SI.getY(i), SI.getZ(i), SI.getW(i)]; let a = 0, t = 0; for (let c = 0; c < 4; c++) { t += w[c]; if (q[c] === hi) a += w[c]; } if (t > 0 && a / t > 0.6) { I.push(i); const y = P.getY(i); if (y > top) top = y; } }
      const hh = top - sk.bones[hi].getWorldPosition(new THREE.Vector3()).y; /* de la base du crâne au sommet */
      if (I.length > 30 && hh > 0.03 * h0) { const y1 = top - 0.65 * hh, y2 = top - 0.35 * hh; let x1 = 1e9, x2 = -1e9, z1 = 1e9, z2 = -1e9; for (const i of I) { const y = P.getY(i); if (y < y1 || y > y2) continue; const x = P.getX(i), z = P.getZ(i); if (x < x1) x1 = x; if (x > x2) x2 = x; if (z < z1) z1 = z; if (z > z2) z2 = z; }
        const rx = (x2 - x1) / 2, rz = Math.min((z2 - z1) / 2, rx * 1.3); /* une queue de cheval n'allonge pas le bonnet : il reste calé sur le front */ if (rx > 0.02 * h0) hd = { x: (x1 + x2) / 2 / h0, y: (top - 0.52 * hh - b.min.y) / h0, z: (z2 - rz) / h0, rx: rx / h0, rz: rz / h0, hh: hh / h0 }; } } } catch (e) { hd = null; }
  LR3.src[d[0]] = { sc, cs, h0, y0: b.min.y, zf: zf / h0, hd, m: d[1], age: d[2], row }; }
/* bonnets d'hiver et bonnets de Père Noël (le jeu en donne à ses passants du 1er décembre au 6 janvier) : une seule pièce par bonnet, couleurs aux sommets, un matériau pour tous. Rayon 1 au bord, origine au centre du bord. c < 0 : Père Noël. */
function lr3HatGeo(c) { const K = "g" + c; if (LR3.hg[K]) return LR3.hg[K]; const U = THREE.BufferGeometryUtils; if (!U || !U.mergeBufferGeometries) return null;
  const col = (g, hex, k) => { const g2 = g.index ? g.toNonIndexed() : g, n = g2.attributes.position.count, a = new Float32Array(n * 3), C = new THREE.Color(hex); for (let i = 0; i < n; i++) { a[i * 3] = C.r * k; a[i * 3 + 1] = C.g * k; a[i * 3 + 2] = C.b * k; } g2.setAttribute("color", new THREE.BufferAttribute(a, 3)); return g2; };
  const parts = [], pts = [];
  if (c < 0) { /* le bas épouse le crâne, la pointe retombe sur le côté avec son pompon */
    for (let i = 0; i <= 12; i++) { const y = -0.05 + 2.35 * i / 12, yy = Math.max(0, y); pts.push(new THREE.Vector2(Math.max(1.0 * (1 - yy / 2.3) + 0.06, 1.06 * Math.sqrt(Math.max(0, 1 - (yy / 1.22) * (yy / 1.22)))), y)); }
    const cg = new THREE.LatheGeometry(pts, 18), pa = cg.attributes.position; for (let k = 0; k < pa.count; k++) { const f = Math.max(0, (pa.getY(k) / 2.3 - 0.3) / 0.7); pa.setZ(k, pa.getZ(k) - f * f * 0.75); pa.setX(k, pa.getX(k) + f * f * 1.25); pa.setY(k, pa.getY(k) - f * f * f * 1.1); } cg.computeVertexNormals(); parts.push(col(cg, 0xc8102e, 1));
    const rim = new THREE.TorusGeometry(1.05, 0.17, 8, 20); rim.rotateX(Math.PI / 2); parts.push(col(rim, 0xf4f2ec, 1));
    const pom = new THREE.IcosahedronGeometry(0.3, 1); pom.translate(1.25, 1.2, -0.75); parts.push(col(pom, 0xf4f2ec, 1)); }
  else { const hex = LR3.hc[c % LR3.hc.length]; /* bonnet à revers et pompon */
    for (let i = 0; i <= 8; i++) { const a = i / 8 * Math.PI / 2; pts.push(new THREE.Vector2(Math.max(0.001, 1.07 * Math.cos(a)), 1.3 * Math.sin(a))); } parts.push(col(new THREE.LatheGeometry(pts, 18), hex, 1));
    const cuff = new THREE.CylinderGeometry(1.13, 1.13, 0.42, 20, 1, true); cuff.translate(0, 0.09, 0); parts.push(col(cuff, hex, 0.78));
    const pom = new THREE.IcosahedronGeometry(0.3, 1); pom.translate(0, 1.5, 0); parts.push(col(pom, hex === 0xeee6d8 ? 0xff6fb5 : 0xf4f2ec, 1)); }
  let g = null; try { g = U.mergeBufferGeometries(parts); } catch (e) { g = null; } if (!g) return null; g.computeBoundingSphere(); LR3.hg[K] = g; return g; }
/* les silhouettes lointaines : un rectangle par passant, tourné vers la caméra, qui lit sa case dans la planche (direction de vue × image de marche) */
function lr3Far(tex) { tex.encoding = THREE.LinearEncoding; tex.anisotropy = 1; tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping;
  const g = new THREE.PlaneGeometry(1, 1); g.translate(0, 0.5, 0); const a = new THREE.InstancedBufferAttribute(new Float32Array(LR3.cap * 4), 4); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute("aLr", a);
  const m = new THREE.MeshLambertMaterial({ map: tex, alphaTest: 0.4, color: LR3.farC }); m.userData.noSnow = true; m.customProgramCacheKey = () => "lr3far" + LR3.rev; /* clé propre : jamais le programme d'un autre matériau, et aucun autre ne prend celui-ci */
  m.onBeforeCompile = function (sh) { /* LR3 lointains, révision 2 */ const v = sh.vertexShader; if (v.indexOf("#include <begin_vertex>") < 0 || v.indexOf("#include <uv_vertex>") < 0 || v.indexOf("#include <beginnormal_vertex>") < 0) return;
    sh.vertexShader = "attribute vec4 aLr;\n" + v.replace("#include <uv_vertex>", "#include <uv_vertex>\n#if defined(USE_UV) && defined(USE_INSTANCING)\nvec3 lrC = -vec3(dot(viewMatrix[0].xyz, viewMatrix[3].xyz), dot(viewMatrix[1].xyz, viewMatrix[3].xyz), dot(viewMatrix[2].xyz, viewMatrix[3].xyz)); /* position de la caméra : three r128 ne remplit pas cameraPosition pour un matériau Lambert */\nvec2 lrD = normalize(lrC.xz - instanceMatrix[3].xz + vec2(0.00001, 0.0));\n{ float lsec = mod(floor((atan(lrD.x, lrD.y) - aLr.x) / 0.78539816 + 0.5), 8.0), lcol = lsec * 4.0 + floor(fract(aLr.y / 6.2831853) * 4.0), lrow = aLr.z;\n  if (aLr.y < 0.0) { float li = aLr.z * 8.0 + lsec; lcol = mod(li, 32.0); lrow = 11.0 + floor(li / 32.0); } /* debout : 8 cases par personnage, rangées à partir de la ligne 11 */\n  vUv = vec2((lcol + uv.x) / 32.0, 1.0 - (lrow + 1.0 - uv.y * 0.97 - 0.015) / 16.0); }\n#endif")
      .replace("#include <beginnormal_vertex>", "#ifdef USE_INSTANCING\nvec3 objectNormal = normalize(vec3(lrD.x, " + LR3.farN.toFixed(2) + ", lrD.y)); /* éclairé comme un corps debout vu par la caméra */\n#else\nvec3 objectNormal = vec3(0.0, 1.0, 0.0);\n#endif")
      .replace("#include <begin_vertex>", "#ifdef USE_INSTANCING\nvec3 transformed = vec3(lrD.y * position.x * aLr.w * 0.53, (position.y * 1.06 - 0.02) * aLr.w, -lrD.x * position.x * aLr.w * 0.53);\n#else\nvec3 transformed = vec3(position);\n#endif"); };
  const im = new THREE.InstancedMesh(g, m, LR3.cap), M = im.instanceMatrix.array; for (let i = 0; i < LR3.cap; i++) { M[i * 16] = M[i * 16 + 5] = M[i * 16 + 10] = M[i * 16 + 15] = 1; }
  im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); im.count = 0; im.visible = false; im.frustumCulled = false; im.castShadow = false; im.receiveShadow = false; im.matrixAutoUpdate = false; im.userData.lr3 = 1; scene.add(im); LR3.im = im; }
function lr3Load() { LR3.p = 1; try { if (!THREE.GLTFLoader || !THREE.SkeletonUtils || typeof LODS === "undefined") { LR3.on = 0; return; }
    const L = new THREE.GLTFLoader(); let i = 0;
    const next = () => { if (!LR3.on) return; if (i >= LR3.list.length) { LR3.ok = 1; return; } const row = i, d = LR3.list[i++];
      try { L.load("assets/lr3/" + d[0] + ".glb", g => { try { lr3Src(d, row, g); } catch (e) {} setTimeout(next, 300); }, undefined, () => setTimeout(next, 300)); } catch (e) { setTimeout(next, 300); } };
    new THREE.TextureLoader().load("assets/lr3/lointains.webp", t => { try { lr3Far(t); } catch (e) { LR3.on = 0; } next(); }, undefined, () => { LR3.on = 0; }); } catch (e) { LR3.on = 0; } }
/* habille un passant : même groupe, nouveau corps. k = clé du modèle. */
function lr3Dress(h, k, t) { const S = LR3.src[k], u = h && h.userData; if (!S || !u || u.lr3 || !u.q || !u.model || !u.model.parent || !LR3.im) return false;
  const old = u.model, par = old.parent, clip0 = u.clip, ts0 = u.act ? u.act.timeScale : 1, bb = u.baby || null, cup = u.cup || null, V = new THREE.Vector3();
  const p0 = h.position.clone(), r0 = h.rotation.y; h.position.set(0, 0, 0); h.rotation.y = 0; h.updateMatrixWorld(true);
  const bw = bb ? bb.getWorldScale(new THREE.Vector3()) : null, ps = par.getWorldScale(new THREE.Vector3());
  const model = THREE.SkeletonUtils.clone(S.sc), H = S.m * LR3.U * (0.97 + ((LR3.n++ * 7) % 11) * 0.006), sc = H / S.h0;
  model.scale.set(sc / (ps.x || 1), sc / (ps.y || 1), sc / (ps.z || 1)); model.position.set(0, -S.y0 * sc / (ps.y || 1), 0);
  const bone = re => { let b = null; model.traverse(o => { if (!b && o.isBone && re.test(o.name)) b = o; }); return b; };
  par.remove(old); par.add(model); h.updateMatrixWorld(true);
  if (bb) { const ch = bone(/Spine2$/i); if (ch) { const ws = ch.getWorldScale(new THREE.Vector3()), wq = ch.getWorldQuaternion(new THREE.Quaternion());
      bb.scale.set(bw.x / ws.x, bw.y / ws.y, bw.z / ws.z); bb.position.copy(ch.worldToLocal(V.set(0, 0.455 * H, S.zf * H + 0.07))); bb.quaternion.copy(wq.invert()); ch.add(bb); } else bb.visible = false; }
  if (cup) { const hand = bone(/RightHand$/i), mid = bone(/RightHandMiddle1$/i); /* le verre : 9 cm au-delà du poignet, dans l'axe de la main, comme sur les corps du jeu */
    if (hand) { const s2 = hand.getWorldScale(new THREE.Vector3()), w = hand.getWorldPosition(new THREE.Vector3()), wq = hand.getWorldQuaternion(new THREE.Quaternion()), Y = new THREE.Vector3(0, 1, 0), d = mid ? mid.getWorldPosition(new THREE.Vector3()).sub(w).normalize() : Y.clone().transformDirection(hand.matrixWorld);
      cup.scale.set(1 / s2.x, 1 / s2.y, 1 / s2.z); cup.position.copy(hand.worldToLocal(w.clone().addScaledVector(d, 0.09).add(V.set(0, 0, 0.03)))); cup.quaternion.copy(wq.invert()).multiply(new THREE.Quaternion().setFromUnitVectors(Y, d)); hand.add(cup); } else cup.visible = false; }
  try { const hv = LR3.hf != null ? LR3.hf : (LR3.n * 37 + 11) % 100; /* comme dans le jeu : un peu plus d'un passant sur deux, 1 bonnet sur 5 est un bonnet de Père Noël */
    if (S.hd && LR3.hat && hv < 55 && typeof xmasDay === "function" && xmasDay()) { const hb = bone(/Head$/i), geo = hb && lr3HatGeo(hv % 5 === 0 ? -1 : hv);
      if (geo) { if (!LR3.hm) LR3.hm = new THREE.MeshLambertMaterial({ vertexColors: true }); const hat = new THREE.Mesh(geo, LR3.hm), ws = hb.getWorldScale(new THREE.Vector3()).x || 1, wq = hb.getWorldQuaternion(new THREE.Quaternion()), rx = S.hd.rx * H * 1.07, rz = S.hd.rz * H * 1.07;
        hat.scale.set(rx / ws, (rx + rz) / 2 / ws, rz / ws); hat.position.copy(hb.worldToLocal(V.set(S.hd.x * H, S.hd.y * H, S.hd.z * H))); hat.quaternion.copy(wq.invert()).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -0.16)); hat.castShadow = false; hb.add(hat); u.lr3h = hat; } } } catch (e) {}
  try { old.traverse(m => { if (m.isMesh && m.material && m.material.userData && m.material.userData.u) m.material.dispose(); }); } catch (e) {}
  u.model = model; u.rig = {}; u.binds = []; model.traverse(b => { if (b.isBone) u.binds.push([b, b.quaternion.clone(), b.position.clone()]); });
  u.mixer = new THREE.AnimationMixer(model); u.clipSet = S.cs; u.clip = null; u.act = null; delete u.calfB; delete u.jb;
  u.armL = [bone(/LeftArm$/i), bone(/LeftForeArm$/i)]; u.armR = [bone(/RightArm$/i), bone(/RightForeArm$/i)]; if (u.hold) delete u.hold.loRest;
  h.position.copy(p0); h.rotation.y = r0; h.updateMatrixWorld(true);
  try { if (u.shS && typeof SUNSH !== "undefined" && SUNSH.on && !SUNSH.cut) model.traverse(o => { if (o.isSkinnedMesh) { o.castShadow = SUNSH.act; SUNSH.cast.push(o); } }); } catch (e) {} /* l'ombre du soleil, comme le corps qu'il remplace (un passant pas encore recensé le sera par sunShadowScan) */
  try { setClip(h, clip0 && S.cs[clip0] ? clip0 : "Idle_Loop", ts0, 0); } catch (e) {}
  /* au loin : un repère sans géométrie remplace la silhouette en tubes. lodSync et lodGuard continuent de le montrer et de le cacher, lr3Tick le dessine. */
  const O = () => new THREE.Object3D(), px = O(); px.visible = false; const jr = t === 3 ? LR3.run.indexOf(k) : -1; px.userData = { lL: O(), lR: O(), aL: O(), aR: O(), phase: Math.random() * 6.283, lodOne: true, row: jr >= 0 ? 14 + jr : S.row, row0: S.row, H }; /* lignes 14 et 15 de la planche : la course */
  if (u.lod) { const l0 = u.lod; l0.visible = false; if (l0.parent) l0.parent.remove(l0); const e = LODS.find(e => e[0] === h); if (e) e[1] = px; else LODS.push([h, px]); u.lod = px; LR3.prox.push(px); }
  u.lr3 = k; u.lr3d = px.userData; u.lr3a = S.age; return true; }
/* choix du modèle : stable pour un même passant (son rang dans sa liste), jamais deux voisins de rang identiques */
function lr3Key(h, i, t) { const u = h.userData; if (u.kid) return LR3.kids[i % LR3.kids.length]; if (t === 3) return LR3.run[i % LR3.run.length]; const A = LR3.adults; return A[(i * 3 + t * 5 + (t === 2 ? 1 : 0)) % A.length]; }
function lr3Scan() { const c = camera.position, Q = LR3.q; Q.length = 0; if (!LR3.fr) { LR3.fr = new THREE.Frustum(); LR3.pm = new THREE.Matrix4(); LR3.v = new THREE.Vector3(); }
  LR3.pm.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse); LR3.fr.setFromProjectionMatrix(LR3.pm);
  const add = (h, i, t) => { const u = h && h.userData; if (!u || u.lr3 || !u.q || !u.model || !u.mixer || !h.parent) return; const k = lr3Key(h, i, t); if (!LR3.src[k]) return;
    const dx = h.position.x - c.x, dz = h.position.z - c.z, d2 = dx * dx + dz * dz; if (h.visible && d2 < 3600 && !LR3.all) { LR3.v.set(h.position.x, h.position.y + 1.1, h.position.z); if (LR3.fr.containsPoint(LR3.v)) return; }
    Q.push([d2, h, k, t]); };
  if (typeof peds !== "undefined") for (let i = 0; i < peds.length; i++) add(peds[i].mesh, i, 0);
  if (typeof CROSS !== "undefined") for (let i = 0; i < CROSS.list.length; i++) add(CROSS.list[i].h, i, 1);
  if (typeof WALKERS !== "undefined") for (let i = 0; i < WALKERS.length; i++) add(WALKERS[i].h, i, 2);
  if (typeof joggers !== "undefined") for (let i = 0; i < joggers.length; i++) add(joggers[i].mesh, i, 3);
  if (typeof STREET !== "undefined") for (let i = 0; i < STREET.list.length; i++) { const pr = STREET.list[i].pair; add(pr[0], i * 2, 4); add(pr[1], i * 2 + 1, 4); }
  Q.sort((a, b) => b[0] - a[0]); }
function lr3Tick() { if (!LR3.on) return; try { const now = performance.now();
    if (!LR3.p) { if (typeof G === "undefined" || !G || G.mode !== "play" || typeof HQ === "undefined" || !HQ.ready) return; if (!LR3.t0) LR3.t0 = now; if (now - LR3.t0 > 4000) lr3Load(); return; }
    if (!LR3.im) return;
    if (!(LR3.k++ % 12)) lr3Scan(); const Q = LR3.q; for (let n = LR3.all ? 8 : 1; n > 0 && Q.length; n--) { const e = Q.pop(); try { lr3Dress(e[1], e[2], e[3]); } catch (er) {} }
    /* silhouettes lointaines : les repères rendus visibles par lodSync, et les promeneurs au-delà de LR3.far (leur corps est alors caché pour cette image) */
    const im = LR3.im, A = im.geometry.attributes.aLr.array, M = im.instanceMatrix.array, c = camera.position, f2 = LR3.far * LR3.far; let n = 0;
    const put = (x, y, z, ry, ph, d, still) => { if (n >= LR3.cap) return; const o = n * 16, a = n * 4; M[o + 12] = x; M[o + 13] = y; M[o + 14] = z; A[a] = ry; A[a + 1] = still ? -1 : ph % 6283.1853; A[a + 2] = still ? d.row0 : d.row; A[a + 3] = d.H; n++; };
    for (const px of LR3.prox) if (px.visible) put(px.position.x, px.position.y, px.position.z, px.rotation.y, px.userData.phase, px.userData, px.userData.lL.rotation.x === 0); /* animHuman laisse les jambes du repère à 0 quand le passant est à l'arrêt */
    if (typeof WALKERS !== "undefined") { const t = now / 1000; for (const W of WALKERS) { const h = W.h, u = h.userData; if (!u.lr3 || !h.visible) continue; const dx = h.position.x - c.x, dz = h.position.z - c.z; if (dx * dx + dz * dz < f2) continue;
        h.visible = false; put(h.position.x, h.position.y, h.position.z, h.rotation.y, t * 4.6 * Math.abs(W.v || 1) + u.lr3d.phase, u.lr3d, false); } }
    im.count = n; im.visible = n > 0; if (n) { im.instanceMatrix.needsUpdate = true; im.geometry.attributes.aLr.needsUpdate = true; } } catch (e) {} }
