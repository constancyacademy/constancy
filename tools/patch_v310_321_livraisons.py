# V310.321 (lot LM1 de la file : les livraisons) · base V310.320 (main-320 3c508b8), GAME_V inchangé
#   Chaque commande a un colis qu'on voit (siège passager ou toit), un client à elle et une phrase.
#   À partir de la 4e livraison : une petite jauge propre au colis (fragile, chaud ou froid, qui tangue) fait le pourboire (0 à 150 $) et la note sur 5 étoiles.
#   À l'arrivée : le colis part de la voiture vers le client, qui le prend puis réagit selon la jauge (saut de joie ou danse, grand signe, dépit). La paie de base ne change jamais.
#   Les 3 premières commandes du Jour 1 gardent leur ordre, leur distance, leur paie et leurs textes (validés) : le colis et le client se voient, sans jauge.
#   Poids et dessins : un seul colis chargé à la fois, à la commande (1 dessin de plus pendant le trajet) · 4 nouveaux clients légers chargés à la demande.
#   Témoin : ?lm1=0 retire tout le lot.
# usage : python3 tools/patch_v310_321_livraisons.py index.html   (assets/i18n/*.json à côté de index.html, clés ajoutées sans en écraser aucune)
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# ---------- 1 · les clients gardent leur nom et tous leurs gestes ----------
rep('CLW.src.push({ sc, clip, s: 1.75 / h, y0: bb.min.y });',
    'CLW.src.push({ sc, clip, s: 1.75 / h, y0: bb.min.y, k, an: g.animations || [] }); /* V310.321 (LM1) : nom et gestes gardés */')
# le client de la commande (chargé à la demande) plutôt que le suivant de la liste
rep('if (key !== CLW.key) { clwDrop(); CLW.key = key; const S = CLW.src[(CLW.n++) % CLW.src.length];',
    'if (key !== CLW.key) { clwDrop(); const S0 = cmdCli(M); if (S0 === 0) return; /* V310.321 (LM1) : le client de cette commande arrive, chargé à la demande */ CLW.key = key; const S = S0 || CLW.src[(CLW.n++) % CLW.src.length]; M.cli = S.k;')

# ---------- 2 · les 3 premières commandes du Jour 1 : le vrai colis remplace la boîte dans les mains du client ----------
rep('J.box = new THREE.Mesh(L0B.bg, L0B.bm); scene.add(J.box); }',
    'J.box = cmdBox() || new THREE.Mesh(L0B.bg, L0B.bm); /* V310.321 (LM1) : le vrai colis quand il est chargé */ if (J.box.userData.from) { J.fx = J.box.userData.from[0]; J.fy = J.box.userData.from[1]; J.fz = J.box.userData.from[2]; } scene.add(J.box); }')
rep('J.box.position.set(J.fx + (hx - J.fx) * e, J.fy + (hy - J.fy) * e + Math.sin(e * Math.PI) * 0.9, J.fz + (hz - J.fz) * e);',
    'J.box.position.set(J.fx + (hx - J.fx) * e, J.fy + (hy - (J.box.userData.dy || 0) * J.k - J.fy) * e + Math.sin(e * Math.PI) * 0.9, J.fz + (hz - J.fz) * e); if (J.box.userData.k0) J.box.scale.setScalar(J.box.userData.k0 + (J.box.userData.k - J.box.userData.k0) * e); /* V310.321 (LM1) : le vrai colis a son origine au pied et passe de sa taille sur la voiture à sa taille en main */')
rep('if (J.box) J.box.scale.setScalar(sc); } }',
    'if (J.box) J.box.scale.setScalar(sc * (J.box.userData.k || 1)); } }')
rep('function l0bJoyEnd() { const J = L0B.joy; if (!J) return; try { scene.remove(J.w); if (J.box) scene.remove(J.box); } catch (e) {} L0B.joy = null; }',
    'function l0bJoyEnd() { const J = L0B.joy; if (!J) return; try { scene.remove(J.w); if (J.box) scene.remove(J.box); } catch (e) {} L0B.joy = null; try { cmdBoxEnd(J.box); } catch (e) {} }')

# ---------- 3 · le module ----------
rep('/* PR4b : le faisceau au-dessus des toits (260 m', r'''/* V310.321 · LOT LM1 (file du jeu) : LES LIVRAISONS · chaque commande a un colis qu'on voit dans la voiture ou sur le toit, un client à elle et, à partir de la 4e livraison, une petite jauge (fragile, chaud ou froid, qui tangue) qui fait le pourboire et la note du client · les 3 premières commandes du Jour 1 gardent leur ordre, leur distance, leur paie et leurs textes (validés) : le colis et le client se voient, sans jauge · un seul colis chargé à la fois, à la commande (1 dessin de plus pendant le trajet) · la paie de base ne change jamais · ?lm1=0 pour tout retirer */
const CMD = { off: /[?&]lm1=0\b/.test(location.search), src: {}, pk: null, n: -1, joy: null, tag: null, pv: 0, ph: null, wk: null, cw: {}, cs: [], L: new THREE.Matrix4(), m1: new THREE.Matrix4(), v1: new THREE.Vector3(), v2: new THREE.Vector3(), v3: new THREE.Vector3(), q1: new THREE.Quaternion(), e1: new THREE.Euler() };
/* [colis, client, phrase, jauge, place, taille] · 0 = le kebab de la 1re commande (sac isotherme, texte validé inchangé) · ry : la belle face du modèle tournée vers la caméra du jeu · sk : modèle aminci (carton de télé) · tx : penché vers la caméra */
const CMD_T = [
  { k: "sac", cli: null, txt: "", jg: "", at: "seat", sz: 0.62 },
  { k: "gateau", cli: "client_mariee", txt: "Gâteau de mariage : Pas un choc", jg: "frag", at: "seat", sz: 0.7 },
  { k: "aquarium", cli: "client_grandpere", txt: "Aquarium : Freine doux", jg: "tang", at: "seat", sz: 0.64, br: 1.5, tu: 0.6, ry: 1 },
  { k: "pizzas", cli: "client2", txt: "Pizzas brûlantes : 60 s", jg: "chaud", at: "seat", sz: 0.76 },
  { k: "bouquet", cli: "client3", txt: "Bouquet géant : Pas trop vite", jg: "tang", at: "roof", sz: 1.3, br: 0.7, tu: 0.8, vmax: 1, ry: 1, tx: -0.16 },
  { k: "tele", cli: "client4", txt: "Télé géante : Évite les trottoirs", jg: "frag", at: "roof", sz: 1.62, walk: 1, sk: [1, 0.75, 0.36], pic: 1 },
  { k: "plante", cli: "client1", txt: "Plante verte : Doucement dans les virages", jg: "tang", at: "seat", sz: 0.78, br: 0.6, tu: 1.5, up: 0.3 },
  { k: "carton", cli: "client_touriste", txt: "Colis fragile : Personne ne sait ce que c'est", jg: "frag", at: "seat", sz: 0.62 },
  { k: "sac", cli: "client_chef", txt: "Glaces : Elles fondent", jg: "froid", at: "seat", sz: 0.62 } ];
/* quelle commande pour cette mission ? choisie une fois · null : pas une commande du lot (courses de Mamie, kebab de l'histoire) */
function cmdOf(M) { if (CMD.off || !M || M.type !== "livraison" || M.kebab || M.courses || M.txg) return null; if (M.cmd != null) return M.cmd; let i;
  if (l0bM(M)) i = M.chain ? -1 : 0; /* Jour 1 : le kebab d'abord, puis le colis du client qu'on voit */ else if (M.eclair) i = 3; else { const R = [1, 2, 4, 5, 6, 7, 8]; CMD.n = (CMD.n + 1) % R.length; i = R[CMD.n]; } /* jamais deux fois le même colis de suite : 7 commandes, 7 colis */
  M.cmd = i; M.jg = 1; if (i > 0) { try { stat("colis-" + (i === 8 ? "glaces" : CMD_T[i].k)); } catch (e) {} } return i; }
function cmdGauge(M) { return !!(M && M.cmd > 0 && CMD_T[M.cmd].jg && !l0bM(M)); }
function cmdTxt(M) { try { return !CMD.off && M && M.cmd > 0 && !l0bM(M) ? CMD_T[M.cmd].txt : ""; } catch (e) { return ""; } }
const CMD_PIC = { /* V310.321 (LM1) : pictos de jauge du • Graphiste (traits simples, sans texte), un par famille de colis */
  frag: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="17" height="17" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M9.5 4.5h13c0 6.5-2.4 12-6.5 12s-6.5-5.5-6.5-12ZM16 16.5v11M11.2 27.5h9.6" stroke="#f6f3ee" stroke-width="1.7" opacity=".9"/><path d="M17.8 4.5 15 8.2l3.1 2-2.3 3.6" stroke="#ff2d55" stroke-width="1.7"/></svg>',
  chaud: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="17" height="17" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M16 28c-4.4 0-7.5-3.1-7.5-7.3 0-5.6 6-7.9 6-16.2 3.6 2.3 5.5 5.4 5.9 9.1 1-.7 1.6-1.7 1.8-3 1.6 2.4 2.8 5.3 2.8 8.4 0 5.3-3.7 9-9 9Z" stroke="#ff9f1a" stroke-width="1.8"/><path d="M16 24.4c-1.9 0-3.3-1.3-3.3-3.1 0-2.1 1.9-3.1 2.9-5.5 1.9 1.8 3.7 3.4 3.7 5.5 0 1.8-1.4 3.1-3.3 3.1Z" stroke="#ffc83d" stroke-width="1.6"/></svg>',
  froid: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="17" height="17" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M16 16 16 4.6M13.3 6.4 16 8.9 18.7 6.4M16 16 25.87 10.3M22.96 8.86 22.15 12.45 25.66 13.54M16 16 25.87 21.7M25.66 18.46 22.15 19.55 22.96 23.14M16 16 16 27.4M18.7 25.6 16 23.1 13.3 25.6M16 16 6.13 21.7M9.04 23.14 9.85 19.55 6.34 18.46M16 16 6.13 10.3M6.34 13.54 9.85 12.45 9.04 8.86" stroke="#34e0ff" stroke-width="1.7"/></svg>',
  tang: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="17" height="17" fill="none" stroke-linecap="round" stroke-linejoin="round"><g transform="rotate(-12 16 17.5)" stroke="#c77dff" stroke-width="1.8"><rect x="8.6" y="10.6" width="14.8" height="4.2" rx="1"/><path d="M10 14.8v8.4c0 .8.5 1.3 1.3 1.3h9.4c.8 0 1.3-.5 1.3-1.3v-8.4M14 18.6h4"/></g><path d="M4.8 13.5c-1.5 3-1.5 6.4 0 9.4M27.2 9.5c1.5 3 1.5 6.4 0 9.4" stroke="#f6f3ee" stroke-width="1.7" opacity=".9"/></svg>' };
function cmdBar(M) { try { if (CMD.off || !cmdGauge(M)) return ""; const g = clamp(M.jg == null ? 1 : M.jg, 0, 1), pic = CMD_PIC[CMD_T[M.cmd].jg] || ""; return '<div style="display:flex;align-items:center;justify-content:center;gap:6px;margin-top:5px">' + (pic ? '<span style="width:17px;height:17px;flex:none;display:block">' + pic + "</span>" : "") + '<div class="catch" style="margin:0"><i style="width:' + Math.round(g * 100) + "%;background:" + (g > 0.6 ? "var(--env)" : g > 0.3 ? "#ffc24a" : "var(--danger)") + '"></i></div></div>'; } catch (e) { return ""; } }
function cmdKey(M) { try { return !CMD.off && M && M.cmd != null ? "|j" + M.cmd + ":" + Math.round(clamp(M.jg == null ? 1 : M.jg, 0, 1) * 25) : ""; } catch (e) { return ""; } }
/* le client d'une commande : chargé à la demande (4 modèles légers) · rend 0 tant qu'il charge, null si la commande n'a pas de client à elle */
function cmdSrc(k) { return CLW.src.find(q => q.k === k) || CMD.cs.find(q => q.k === k) || null; } /* les 4 clients du jeu, puis les clients légers des commandes, rangés à part : le tour de rôle du jeu ne change pas */
function cmdCliWant(k) { if (CMD.cw[k] || cmdSrc(k) || !THREE.GLTFLoader || !THREE.SkeletonUtils) return; CMD.cw[k] = 1;
  try { new THREE.GLTFLoader().load("assets/3d/" + k + ".glb", g => { try { const sc = g.scene; sc.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(sc), h = bb.max.y - bb.min.y, clip = (g.animations || []).find(a => /greet/i.test(a.name)) || (g.animations || [])[0];
      if (h > 0.01 && clip) { sc.traverse(o => { if (o.isMesh) { o.frustumCulled = false; o.castShadow = false; } }); CMD.cs.push({ sc, clip, s: 1.75 / h, y0: bb.min.y, k, an: g.animations || [] }); CMD.cw[k] = 2; } else CMD.cw[k] = 3; } catch (e) { CMD.cw[k] = 3; } }, undefined, () => { CMD.cw[k] = 3; }); } catch (e) { CMD.cw[k] = 3; } }
function cmdCli(M) { try { const i = cmdOf(M); if (i == null || i <= 0 || l0bM(M)) return null; const k = CMD_T[i].cli; if (!k) return null; const S = cmdSrc(k); if (S) return S; if (/^client\d$/.test(k)) { if (!CLW.p) return 0; if (!CLW.pd) { if (!CLW.pw) { CLW.pw = 1; CLW.p.then(() => { CLW.pd = 1; }); } return 0; } return null; } /* un des 4 clients du jeu : on attend que sa liste soit arrivée en entier (un autre client ne prend pas sa place), absent seulement si son fichier manque */ cmdCliWant(k); return CMD.cw[k] === 3 ? null : 0; /* fichier absent : un client de la liste */ } catch (e) { return null; } }
/* un geste pour ce client : le sien, ou celui d'un client léger reporté sur ses os (mêmes 65 os, hanches remises à sa hauteur) */
function cmdGest(tk, name) { const S = cmdSrc(tk); if (!S) return null; S.gc = S.gc || {}; if (S.gc[name]) return S.gc[name]; let clip = (S.an || []).find(a => a.name === name) || null;
  if (!clip) { const D = CMD.cs.find(q => q.an && q.an.some(a => a.name === name)) || CLW.src.find(q => q.an && q.an.some(a => a.name === name)); if (!D) return null; const src = D.an.find(a => a.name === name), hy = c => { const tr = c && c.tracks.find(x => /Hips\.position$/.test(x.name)); return tr ? tr.values[1] : 0; }, a = hy(S.clip), b = hy(D.an.find(q => /greet/i.test(q.name)) || src), kk = a > 0.05 && b > 0.05 ? a / b : 1;
    clip = new THREE.AnimationClip(name + "@" + tk, src.duration, src.tracks.map(t => { const t2 = t.clone(); if (/\.position$/.test(t2.name)) for (let q = 0; q < t2.values.length; q++) t2.values[q] *= kk; return t2; })); }
  S.gc[name] = clip; return clip; }
/* le colis : un modèle d'une pièce, chargé à la commande, posé sur la voiture par sa matrice (il n'entre pas dans la voiture : ni ses mesures ni ses chocs ne le voient) */
function cmdPkLoad(k) { const S = CMD.src[k] = { p: 1, mesh: null }; if (!THREE.GLTFLoader) return S;
  try { new THREE.GLTFLoader().load("assets/3d/colis_" + k + ".glb", gl => { try { let me = null; gl.scene.updateMatrixWorld(true); gl.scene.traverse(o => { if (!me && o.isMesh) me = o; }); if (!me) return; const geo = me.geometry, T = CMD_T.find(q => q.k === k) || {}; dqGeo(geo); /* positions compressées en entiers : remises en vraies longueurs */ geo.applyMatrix4(me.matrixWorld); if (T.ry) geo.rotateY(Math.PI); if (T.sk) geo.scale(T.sk[0], T.sk[1], T.sk[2]); geo.computeBoundingBox(); const bb = geo.boundingBox, sz = bb.getSize(new THREE.Vector3()), m = Math.max(sz.x, sz.y, sz.z); if (!(m > 0.001)) return;
      geo.translate(-(bb.min.x + bb.max.x) / 2, -bb.min.y, -(bb.min.z + bb.max.z) / 2); let map = me.material.map || null; if (T.pic && map) { try { map = cmdTvPrint(geo, map, sz) || map; } catch (e) {} } geo.computeBoundingBox(); geo.computeBoundingSphere(); const mt = new THREE.MeshLambertMaterial({ map, color: map ? 0xffffff : me.material.color }); mt.userData.noSnow = true;
      const o = new THREE.Mesh(geo, mt); o.name = "colis_" + k; o.matrixAutoUpdate = false; o.frustumCulled = false; o.castShadow = false; o.userData.keepCPU = true; o.visible = false; o.onBeforeRender = function () { const K = CMD.pk; if (K && K.mesh === this && (K.mode === "car" || K.mode === "joie") && K.cm) this.matrixWorld.multiplyMatrices(K.cm.matrixWorld, CMD.L); };
      S.mesh = o; S.m = m; S.h = sz.y; S.w = sz.x; S.d = sz.z; S.p = 2; } catch (e) { S.p = 3; } }, undefined, () => { S.p = 3; }); } catch (e) { S.p = 3; } return S; }
/* la télé : un écran imprimé sur les 2 grandes faces du carton · l'image du modèle et l'imprimé partagent une seule texture, le colis reste 1 dessin */
function cmdTvPrint(geo, map, sz) { const img = map.image, uv0 = geo.attributes.uv; if (!img || !uv0 || !geo.index) return null; const cv = document.createElement("canvas"); cv.width = 1024; cv.height = 512; const x = cv.getContext("2d"); x.drawImage(img, 0, 0, 512, 512);
  let cr = 192, cg = 138, cb = 85; try { const d = x.getImageData(0, 0, 512, 512).data; let r = 0, g = 0, b = 0, n = 0; for (let i = 0; i < d.length; i += 4 * 97) { r += d[i]; g += d[i + 1]; b += d[i + 2]; n++; } cr = r / n; cg = g / n; cb = b / n; } catch (e) {}
  const ink = "rgb(" + Math.round(cr * 0.24) + "," + Math.round(cg * 0.2) + "," + Math.round(cb * 0.16) + ")", fw = sz.x * 0.86, fh = sz.y * 0.8, A = fw / fh; /* l'imprimé couvre 86 % × 80 % de la face */
  x.save(); x.translate(512, 0); x.fillStyle = "rgb(" + Math.round(cr) + "," + Math.round(cg) + "," + Math.round(cb) + ")"; x.fillRect(0, 0, 512, 512); x.scale(1 / A, 1); const VW = 512 * A; /* repère sans déformation : VW × 512 */
  const rr = (X, Y, w, h, r) => { x.beginPath(); x.moveTo(X + r, Y); x.lineTo(X + w - r, Y); x.quadraticCurveTo(X + w, Y, X + w, Y + r); x.lineTo(X + w, Y + h - r); x.quadraticCurveTo(X + w, Y + h, X + w - r, Y + h); x.lineTo(X + r, Y + h); x.quadraticCurveTo(X, Y + h, X, Y + h - r); x.lineTo(X, Y + r); x.quadraticCurveTo(X, Y, X + r, Y); x.closePath(); };
  const tw = Math.min(VW * 0.6, 600), th = tw * 0.58, tx = 44, ty = 70; x.fillStyle = ink; rr(tx, ty, tw, th, 16); x.fill(); x.fillRect(tx + tw / 2 - 16, ty + th, 32, 34); rr(tx + tw / 2 - tw * 0.2, ty + th + 30, tw * 0.4, 16, 8); x.fill();
  const g = x.createLinearGradient(tx, ty, tx + tw, ty + th); g.addColorStop(0, "#24d2ff"); g.addColorStop(0.55, "#7b5cff"); g.addColorStop(1, "#ff3fa4"); x.fillStyle = g; rr(tx + 14, ty + 14, tw - 28, th - 28, 8); x.fill();
  x.save(); rr(tx + 14, ty + 14, tw - 28, th - 28, 8); x.clip(); x.fillStyle = "rgba(255,255,255,0.3)"; x.beginPath(); x.moveTo(tx + tw * 0.16, ty); x.lineTo(tx + tw * 0.36, ty); x.lineTo(tx + tw * 0.1, ty + th); x.lineTo(tx - tw * 0.1, ty + th); x.closePath(); x.fill(); x.restore();
  x.fillStyle = ink; x.textAlign = "center"; x.textBaseline = "middle"; const cx = tx + tw + (VW - tx - tw) / 2; x.font = "900 " + Math.round(Math.min(150, (VW - tx - tw) * 0.5)) + "px Arial, Helvetica, sans-serif"; x.fillText("85\u2033", cx, 170);
  x.lineWidth = 9; x.strokeStyle = ink; rr(cx - 78, 268, 156, 92, 16); x.stroke(); x.font = "900 66px Arial, Helvetica, sans-serif"; x.fillText("8K", cx, 318);
  for (const ax of [cx - 44, cx + 44]) { x.beginPath(); x.moveTo(ax, 392); x.lineTo(ax + 30, 430); x.lineTo(ax + 11, 430); x.lineTo(ax + 11, 474); x.lineTo(ax - 11, 474); x.lineTo(ax - 11, 430); x.lineTo(ax - 30, 430); x.closePath(); x.fill(); } /* « haut » */
  x.lineWidth = 7; x.strokeRect(12 * A, 12, VW - 24 * A, 488); x.restore();
  const nv = geo.attributes.position.count, hw = fw / 2, y0 = sz.y * 0.1, y1 = sz.y * 0.9, zf = sz.z / 2 + 0.004, PZ = [hw, y0, -zf, -hw, y0, -zf, -hw, y1, -zf, hw, y1, -zf, -hw, y0, zf, hw, y0, zf, hw, y1, zf, -hw, y1, zf], UV = [0.5, 1, 1, 1, 1, 0, 0.5, 0];
  for (let i = 0; i < uv0.count; i++) uv0.setX(i, uv0.getX(i) * 0.5); /* l'image du modèle tient dans la moitié gauche */
  Object.keys(geo.attributes).forEach(n => { const a = geo.attributes[n], F = new a.array.constructor((nv + 8) * a.itemSize); F.set(a.array); const o = nv * a.itemSize; if (n === "position") F.set(PZ, o); else if (n === "normal") { for (let q = 0; q < 8; q++) F[o + q * 3 + 2] = q < 4 ? -1 : 1; } else if (n === "uv") { F.set(UV, o); F.set(UV, o + 8); } const b = new THREE.BufferAttribute(F, a.itemSize, a.normalized); geo.setAttribute(n, b); });
  const I = geo.index.array, I2 = new (nv + 8 > 65535 ? Uint32Array : Uint16Array)(I.length + 12); I2.set(I); I2.set([nv, nv + 1, nv + 2, nv, nv + 2, nv + 3, nv + 4, nv + 5, nv + 6, nv + 4, nv + 6, nv + 7], I.length); geo.setIndex(new THREE.BufferAttribute(I2, 1));
  const t = new THREE.CanvasTexture(cv); t.flipY = false; t.encoding = map.encoding; t.anisotropy = 4; try { map.dispose(); } catch (e) {} return t; }
function cmdPkHide() { const K = CMD.pk; if (!K) return; try { if (K.mesh) { K.mesh.visible = false; scene.remove(K.mesh); } } catch (e) {} CMD.pk = null; }
/* où poser le colis sur cette voiture : siège passager (à côté du conducteur, visible par les vitres) ou toit · mesuré une fois par voiture */
function cmdCarFit(cm) { const f = {}, u = cm.userData, low = u.wheelR === 0.37 || !!u.lowCar; let hgt = low ? 1.24 : 1.6; cm.traverse(o => { if (o.userData && o.userData.key && MODELS[o.userData.key] && MODELS[o.userData.key].size) hgt = MODELS[o.userData.key].size.y; }); f.low = low; f.roof = null;
  try { const rc = new THREE.Raycaster(), parts = [], dn = new THREE.Vector3(0, -1, 0), pr = carParts(cm), zc = (low ? -0.15 : -0.1) + (pr.seatDz || 0) + (pr.seatFw || 0) - 0.3; rc.camera = camera; cm.updateMatrixWorld(true); cm.traverse(o => { if (o.isMesh && !o.isSkinnedMesh && o.visible) parts.push(o); });
    for (const dz of [0, -0.3, 0.3]) { rc.set(new THREE.Vector3(0, 6, zc + dz).applyMatrix4(cm.matrixWorld), dn); const H = rc.intersectObjects(parts, false); if (H.length) { const y = H[0].point.y - cm.position.y; if (y > 0.7 && y < 3.4 && (f.roof == null || y > f.roof)) f.roof = y; } } f.zc = zc;
    /* le haut du dossier du siège passager : seul ce qui dépasse au-dessus se voit par la lunette arrière */
    if (f.roof != null) { const sx = -(low ? 0.36 : 0.44), zs = zc + 0.3; let hb = null; for (const dz of [-0.1, -0.24, -0.38, -0.52]) { rc.set(new THREE.Vector3(sx, f.roof - 0.2, zs + dz).applyMatrix4(cm.matrixWorld), dn); const H = rc.intersectObjects(parts, false); if (H.length) { const y = H[0].point.y - cm.position.y; if (y > 0.3 && y < f.roof - 0.25 && (hb == null || y > hb)) hb = y; } } f.hb = hb;
      /* le colis à la place du passager se verrait-il depuis la caméra du jeu ? vitres peintes, habitacle fermé : non, il voyagera sur le toit */
      const he = hb != null ? hb : (pr.seatY != null ? pr.seatY + SEATK.head - 0.42 : f.roof - 0.7), A = new THREE.Vector3(0, 1.7, zs - 6.9).applyMatrix4(cm.matrixWorld), D = new THREE.Vector3(sx, he + 0.3, zs + 0.04).applyMatrix4(cm.matrixWorld).sub(A), far = D.length(); rc.set(A, D.normalize()); rc.far = far; f.see = !rc.intersectObjects(parts, false).some(q => { const m = Array.isArray(q.object.material) ? q.object.material[q.face ? q.face.materialIndex : 0] : q.object.material; return !(m && m.transparent && m.opacity < 0.9); }); rc.far = Infinity; } } catch (e) {}
  f.ok = f.roof != null; if (!f.ok) f.roof = Math.min(hgt, low ? 1.2 : 1.5); /* voiture sans pièces lisibles : sa hauteur de fiche */ return f; }
function cmdPkPlace(K) { const cm = carMesh, me = K.mesh, T = K.T, S = K.S; if (!cm || G.onFoot || !cm.visible) { me.visible = false; return; } const R = G.ride && RIDES[G.ride.kind]; if (R && (R.plane || R.boat || R.gyro)) { me.visible = false; return; }
  const pr = carParts(cm), two = !!(R && !R.car); if (!two && pr.seatY == null) { me.visible = false; return; } /* le siège du conducteur n'est pas encore mesuré */ if (K.cm !== cm) { K.f = null; K.fn = 0; K.cm = cm; } if (!K.f || ((K.fn < 2 || (!K.f.ok && K.fn < 12)) && (K.ft += 1) > 40)) { const nf = cmdCarFit(cm); if (nf.ok || !K.f || !K.f.ok) K.f = nf; K.fn += 1; K.ft = 0; } /* mesuré à la commande, une 2e fois quand le siège est réglé, et tant que le modèle de la voiture n'est pas lisible (12 essais) */ const f = K.f; if (!two && !f.ok && K.fn < 12) { me.visible = false; return; } let x, y, z, k = T.sz / S.m;
  if (two) { k = Math.min(k, 0.62 / S.m); x = 0; if (R.seat) { y = 0.95; z = -0.82; } else { y = 1.02; z = -0.4; } } /* deux-roues : sur le porte-bagages · trottinette : dans le dos, comme un sac de livreur */
  else if (T.at === "roof") { k = Math.min(k, 1.9 / Math.max(S.w, 0.01)); x = 0; y = f.roof - 0.02; z = f.zc != null ? f.zc : -0.4; }
  else { const hb = clamp(f.hb != null ? f.hb : pr.seatY + SEATK.head - 0.42, pr.seatY + SEATK.pel, f.roof - 0.2), room = f.roof - 0.12 - hb; x = -(f.low ? 0.36 : 0.44); z = (f.low ? -0.15 : -0.1) + (pr.seatDz || 0) + (pr.seatFw || 0) + 0.04;
    if (room < 0.3 || !f.see) { k = Math.min(k, 0.9 / Math.max(S.w, 0.01)); x = 0; y = f.roof - 0.02; z = f.zc != null ? f.zc : -0.4; } /* dossier jusqu'au plafond, vitres peintes ou habitacle fermé : on ne verrait rien, le colis voyage sur le toit */
    else { k = Math.min(k, 0.64 / Math.max(S.w, 0.01), 0.74 / Math.max(S.d, 0.01), room / (0.82 * Math.max(S.h, 0.01))); y = hb - 0.18 * S.h * k; } } /* à la place du passager : son pied reste caché derrière le dossier, le reste se voit par la lunette arrière */
  K.k = k; me.userData.k = k; const wob = K.hit > 0 ? Math.sin(performance.now() / 38) * 0.09 * Math.min(1, K.hit) : 0; /* il tremble après un choc */
  CMD.L.compose(CMD.v1.set(x, y, z), CMD.q1.setFromEuler(CMD.e1.set((two ? 0 : T.tx || 0) + K.sx + wob * 0.6, 0, K.sz + wob)), CMD.v2.set(k, k, k)); K.mode = "car"; me.visible = true; }
/* le colis penche : en avant au freinage, vers l'extérieur du virage (ressort amorti) */
function cmdSway(K, T, dt, v) { const h = G.car.h || 0; dt = Math.min(dt, 0.05); if (!(dt > 0)) return; let dh = K.h0 == null ? 0 : h - K.h0; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); K.h0 = h; const a = clamp((v - (K.v0 == null ? v : K.v0)) / dt, -90, 90); K.v0 = v; const lat = clamp(v * dh / dt, -70, 70), amp = (T.at === "roof" ? 1 : 0.45) * (T.jg === "tang" ? 1 : 0.4);
  const tx = clamp(-a / CMD_SA, -0.3, 0.3) * amp, tz = clamp(lat / CMD_SL, -0.32, 0.32) * amp; K.vx += ((tx - K.sx) * 70 - K.vx * 9) * dt; K.vz += ((tz - K.sz) * 70 - K.vz * 9) * dt; K.sx = clamp(K.sx + K.vx * dt, -0.4, 0.4); K.sz = clamp(K.sz + K.vz * dt, -0.4, 0.4); }
function cmdPkShow(T) { let K = CMD.pk; if (K && K.T !== T) { cmdPkHide(); K = null; } const S = CMD.src[T.k] || cmdPkLoad(T.k); if (S.p !== 2) return; if (!K) { K = CMD.pk = { T, S, mesh: S.mesh, mode: "car", cm: null, f: null, fn: 0, ft: 0, k: 1, hit: 0, sx: 0, sz: 0, vx: 0, vz: 0, h0: null, v0: null }; S.mesh.scale.setScalar(1); scene.add(S.mesh); } if (K.mode === "car") cmdPkPlace(K); }
/* le colis quitte la voiture : rendu à la joie des 3 premières commandes (elle le fait voler vers le client) */
function cmdBox() { const K = CMD.pk; if (!K || !K.mesh || (K.mode !== "car" && K.mode !== "joie")) return null; const me = K.mesh; if (me.visible && K.cm) { const fp = CMD.v1.setFromMatrixPosition(CMD.m1.multiplyMatrices(K.cm.matrixWorld, CMD.L)); me.userData.from = [fp.x, fp.y, fp.z]; me.userData.k0 = K.k; } else { me.userData.from = null; me.userData.k0 = 0; } /* il part de sa place sur la voiture, à sa taille */ K.mode = "l0b"; me.onBeforeRender = function () {}; me.matrixAutoUpdate = true; me.frustumCulled = false; me.visible = true; me.userData.k = Math.min(K.k, 0.95 / K.S.m, 0.62 / Math.max(0.01, K.S.h)); me.userData.dy = Math.max(0.14, K.S.h * me.userData.k - 0.35 - (K.T.up || 0)); /* tenu plus bas quand il est grand : son haut reste sous le menton du client */ me.scale.setScalar(me.userData.k); try { scene.remove(me); } catch (e) {} K.S.p = 0; delete CMD.src[K.T.k]; /* ce modèle part avec le client : il sera rechargé (cache du navigateur) à la prochaine commande du même colis */ CMD.pk = null; return me; }
function cmdBoxEnd(b) { if (b && b.userData && b.userData.k0 != null) { try { b.geometry.dispose(); if (b.material.map) b.material.map.dispose(); b.material.dispose(); } catch (e) {} } } /* le vrai colis, parti avec le client : sa mémoire est rendue (la boîte de la 316 est partagée, elle reste) */
/* trottoir : hors des deux bandes de chaussée, en ville */
function cmdWalk(x, z) { if (Math.abs(x) > HALF - 2 || Math.abs(z) > HALF - 2) return false; const a = (x + HALF) - Math.floor((x + HALF) / STEP) * STEP, b = (z + HALF) - Math.floor((z + HALF) / STEP) * STEP; return a > ROAD + 0.4 && b > ROAD + 0.4; }
function cmdHit(M, d, K) { M.jg = clamp((M.jg == null ? 1 : M.jg) - d, 0, 1); if (K) K.hit = 1; try { navigator.vibrate && navigator.vibrate(18); } catch (e) {} }
function cmdTick(dt) { try { cmdJoyTick(dt); } catch (e) {} if (CMD.off) return; const M = G.mission, play = G.mode === "play" && !CINE.on; let i = play ? cmdOf(M) : null;
  if (i === -1) { if (M.cli) i = M.cmd = ({ client1: 6, client2: 3, client3: 4, client4: 5 })[M.cli] || 7; } /* 2e et 3e commandes du Jour 1 : le colis du client qu'on voit */
  if (i == null || i < 0) { if (CMD.pk && (CMD.pk.mode === "car" || (CMD.pk.mode === "joie" && !L0B.joy))) cmdPkHide(); CMD.ph = null; return; }
  const T = CMD_T[i], c = G.car, v = G.onFoot ? 0 : (c.v || 0); cmdPkShow(T); const K = CMD.pk; if (K && K.hit > 0) K.hit = Math.max(0, K.hit - dt * 2.2); if (K && K.mode === "car" && !G.onFoot) cmdSway(K, T, dt, v);
  if (!cmdGauge(M)) { CMD.pv = v; CMD.ph = null; return; }
  if (/^client\d$/.test(T.cli || "")) cmdCliWant("client_chef"); /* ses gestes de fin viennent d'un client léger */
  if (!P.cmdSeen && !M.jSay && (M.jt0 = (M.jt0 || 0) + dt) > 2.6 && !(G.helpTimer > 0)) { M.jSay = 1; P.cmdSeen = 1; help("<b>Garde la jauge pleine :</b> le client laisse un pourboire.", 5); }
  if (T.jg === "chaud") { M.jg = clamp((M.eclair ? M.eclair.t : 0) / 30, 0, 1); }
  if (T.jg === "chaud" || T.jg === "froid") { try { cmdWatch(M, dt); } catch (e) {} }
  else if (T.jg === "froid") { if (M.jT == null) { const o = target(); M.jT = 9 + Math.hypot(o.x - M.dx, o.z - M.dz) / 13; M.jt = 0; } M.jt += dt; M.jg = clamp(1 - (M.jt - M.jT) / (M.jT * 1.3 + 10), 0, 1); }
  else if (!G.onFoot && dt > 0) { const nb = G.bumps || 0; if (M.jb == null) { M.jb = nb; CMD.wk = null; } M.jh = Math.max(0, (M.jh || 0) - dt);
    if (nb > M.jb) { M.jb = nb; if (!(M.jh > 0)) { M.jh = 0.9; const sv = clamp(Math.abs(CMD.pv) / 26, 0.2, 1); cmdHit(M, T.jg === "frag" ? 0.14 + 0.26 * sv : 0.08 * sv, K); } } /* un accrochage = un seul choc compté (0,9 s) */
    if (T.walk) { const w = cmdWalk(c.x, c.z); if (CMD.wk === false && w && Math.abs(v) > 4 && !(M.jh > 0)) { M.jh = 0.9; cmdHit(M, 0.2, K); } CMD.wk = w; }
    if (T.jg === "tang") { const h = c.h || 0, av = Math.abs(v); let dh = CMD.ph == null ? 0 : h - CMD.ph; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); CMD.ph = h; const lat = av * Math.abs(dh) / dt; M.jl = (M.jl || 0) + (lat - (M.jl || 0)) * Math.min(1, dt * 6);
      let d = 0; const inp = input(); if (v > 0.5 && (inp.fwd < 0 || inp.brake)) d += (T.br || 1) * CMD_BK * clamp((av - CMD_BV) / 25, 0, 1.6); /* coup de frein à vive allure · lever le pied ne coûte rien */
      if (M.jl > CMD_L0) d += (T.tu || 1) * Math.min(1.2, (M.jl - CMD_L0) / CMD_L1); /* virage serré à vive allure */
      if (T.vmax && av > CMD_VM) d += 0.07 * clamp((av - CMD_VM) / 8, 0.15, 1); /* au-dessus de 108 km/h */
      if (d > 0) { M.jg = clamp((M.jg == null ? 1 : M.jg) - d * dt, 0, 1); if (K) K.hit = Math.max(K.hit, Math.min(1, 0.35 + d * 2)); } } }
  CMD.pv = v; }
/* pizzas et glaces : quand le chrono presse (jauge sous la moitié), le client qui attend regarde sa montre entre deux signes */
function cmdWatch(M, dt) { const w = CLW.obj, mx = CLW.mix; if (!w || !mx || !w.visible || !(M.jg < 0.5)) return; const u = w.userData; u.wq = (u.wq == null ? 0.4 : u.wq) - dt; if (u.wq > 0) return; const S = cmdSrc(M.cli), cw = cmdGest(M.cli, "watch"); if (!S || !cw) { u.wq = 1; return; }
  mx.stopAllAction(); if (!u.won) { u.won = 1; u.wq = cw.duration / 1.25; const a = mx.clipAction(cw); a.reset(); a.setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = true; a.timeScale = 1.25; a.play(); } else { u.won = 0; u.wq = 2.4; const a = mx.clipAction(S.clip); a.reset(); a.setLoop(THREE.LoopRepeat, Infinity); a.play(); } }
const CMD_BK = 0.5, CMD_BV = 8, CMD_L0 = 34, CMD_L1 = 110, CMD_VM = 30, CMD_SA = 110, CMD_SL = 90; /* jauge du colis qui tangue, mesurée dans le jeu le 23.12 : freinage 34 par seconde, virage à fond = 40 (à 47 km/h), 54 (76 km/h), 71 (126 km/h) · un coup de frein de 120 à 30 km/h coûte 0,18 (× br), un virage à fond à 85 km/h 0,05 à 0,1 (× tu), rien sous 45 km/h · 30 = 108 km/h · CMD_SA et CMD_SL : ce qui fait pencher le colis */
/* l'arrivée : note, pourboire, et le client prend son colis puis réagit (3,4 s, le joueur garde la main) */
function cmdPaid(M) { if (CMD.off || !M || M.cmd == null || M.cmd < 0) return; const T = CMD_T[M.cmd]; if (l0bM(M) || M.cmd === 0) { const K0 = CMD.pk; if (K0 && K0.mesh && K0.mode === "car" && K0.mesh.visible && L0B.joy) K0.mode = "joie"; /* il reste sur la voiture jusqu'à ce que le client le prenne (la mission est déjà finie) */ return; } /* les 3 premières commandes du Jour 1 : la joie de la 316, avec le vrai colis */
  const jg = !!T.jg, g = clamp(M.jg == null ? 1 : M.jg, 0, 1), stars = !jg ? 0 : g >= 0.9 ? 5 : g >= 0.7 ? 4 : g >= 0.45 ? 3 : g >= 0.2 ? 2 : 1, tip = !jg ? 0 : stars === 5 ? 150 : Math.round(150 * g / 10) * 10;
  if (jg) { try { stat("colis-etoiles-" + stars); } catch (e) {} if (tip > 0) setTimeout(() => { try { if (G.started) addCash(tip, true); } catch (e) {} }, 1700); }
  cmdJoyEnd(); const w = CLW.obj, K = CMD.pk; let J = null;
  if (w && w.visible) { const o = target(); let run = null; try { const sp = G.onFoot ? 0 : Math.abs(G.car.v || 0); if (sp < 9) { let tx, tz; if (G.onFoot) { const ex = w.position.x - o.x, ez = w.position.z - o.z, el = Math.hypot(ex, ez) || 1; tx = o.x + ex / el * 2.4; tz = o.z + ez / el * 2.4; } else { const h = G.car.h || 0, fx = Math.sin(h), fz = Math.cos(h), sd = ((w.position.x - o.x) * -fz + (w.position.z - o.z) * fx) >= 0 ? 1 : -1; tx = o.x + fx * (5 + sp * 0.5) - fz * 3 * sd; tz = o.z + fz * (5 + sp * 0.5) + fx * 3 * sd; } if (Math.hypot(tx - w.position.x, tz - w.position.z) > 1.5 && !collide({ x: tx, z: tz }, 0.45)) run = [w.position.x, w.position.z, tx, tz]; } } catch (e) {}
    let inner = w.children[0] || null, hb = null, hd = null; if (inner) inner.traverse(q => { if (!q.isBone) return; if (!hb && /Hips/i.test(q.name)) hb = q; if (!hd && /Head$/i.test(q.name)) hd = q; });
    J = CMD.joy = { w, mix: CLW.mix, inner, hb, hd, t: 0, T: 3.4, run, k0: w.scale.x || 1, y0: w.userData.y0 != null ? w.userData.y0 : w.position.y, g, jg, n: (CMD.jn = (CMD.jn || 0) + 1), cli: M.cli, ph: 0, pk: null };
    CLW.obj = null; CLW.mix = null; CLW.key = ""; }
  if (K && K.mesh && K.mode === "car" && K.S.p === 2) { const me = K.mesh; if (J) { const F = new THREE.Matrix4(); if (me.visible && K.cm && !G.onFoot) F.multiplyMatrices(K.cm.matrixWorld, CMD.L); else { const o = target(), bm = G.onFoot ? meMesh : carMesh; F.makeTranslation(o.x, ((bm && bm.position.y) || 0) + 1.1, o.z); } /* colis pas visible (à pied, avion, bateau) : il part du joueur */ me.matrixWorld.copy(F); J.pk = { me, F, from: new THREE.Vector3().setFromMatrixPosition(F), k: K.k, kh: Math.min(K.k, 1.0 / K.S.m), h: Math.max(0.01, K.S.h), up: K.T.up || 0 }; me.onBeforeRender = function () { this.matrixWorld.copy(F); }; K.S.p = 0; delete CMD.src[K.T.k]; CMD.pk = null; /* ce colis part avec le client : la commande suivante charge le sien (cache du navigateur) */ } else cmdPkHide(); }
  if (jg) cmdTagShow(stars, tip, J); }
function cmdJoyEnd() { const J = CMD.joy; if (!J) return; try { scene.remove(J.w); } catch (e) {} if (J.pk) { const me = J.pk.me; try { scene.remove(me); me.geometry.dispose(); if (me.material.map) me.material.map.dispose(); me.material.dispose(); } catch (e) {} } CMD.joy = null; }
function cmdPlay(J, name, speed, once) { try { const clip = cmdGest(J.cli, name); if (!clip || !J.mix) return false; J.mix.stopAllAction(); const ac = J.mix.clipAction(clip); ac.reset(); ac.setLoop(once ? THREE.LoopOnce : THREE.LoopRepeat, Infinity); ac.clampWhenFinished = true; ac.timeScale = speed || 1; ac.play(); J.cur = name; return true; } catch (e) { return false; } }
function cmdJoyTick(dt) { if (CMD.tag) cmdTagTick(dt); const J = CMD.joy; if (!J) return; J.t += dt; const w = J.w, t = J.t; if (t > J.T || !G.started) { cmdJoyEnd(); return; }
  const o = target(), want = Math.atan2(o.x - w.position.x, o.z - w.position.z); let dh = want - w.rotation.y; while (dh > Math.PI) dh -= 2 * Math.PI; while (dh < -Math.PI) dh += 2 * Math.PI; w.rotation.y += dh * Math.min(1, dt * 6);
  if (J.run) { const k = Math.min(1, t / 0.6), e = k * (2 - k); w.position.x = J.run[0] + (J.run[2] - J.run[0]) * e; w.position.z = J.run[1] + (J.run[3] - J.run[1]) * e; J.y0 = l0bGY(w.position.x, w.position.z); }
  /* les gestes : il prend le colis (1 s), puis réagit selon la jauge · sans jauge : toujours la joie */
  const hi = !J.jg || J.g >= 0.7, lo = J.jg && J.g < 0.45; if (J.ph === 0) { J.ph = 1; J.ok = cmdPlay(J, "take_box", 1.6, true); }
  if (J.ph === 1 && t > 1.0) { J.ph = 2; J.ok = hi ? cmdPlay(J, J.n % 2 ? "jump" : "dance", 1, false) : lo ? cmdPlay(J, "defeat", 1.6, true) : (cmdPlay(J, "thumb", 1.45, true) || cmdPlay(J, "greet_big", 1.3, false)); }
  w.position.y = J.y0 + (!J.ok && !lo && t > 0.9 && t < 2.6 ? Math.abs(Math.sin((t - 0.9) / 0.55 * Math.PI)) * (hi ? 0.5 : 0.2) : 0); /* gestes pas encore chargés : il sautille */
  if (J.mix) { J.mix.update(dt); if (w.userData.hb) { w.userData.hb.position.x = 0; w.userData.hb.position.z = 0; } }
  const sc = t > J.T - 0.4 ? Math.max(0.01, (J.T - t) / 0.4) : 1; w.scale.setScalar(sc * J.k0);
  const B = J.pk; if (B) { const me = B.me, k = Math.min(1, Math.max(0, (t - 0.12) / 0.5)), e = k * k * (3 - 2 * k); w.updateMatrixWorld(true); const hp = CMD.v1; if (J.hb) J.hb.getWorldPosition(hp); else hp.set(w.position.x, w.position.y + 1.0 * J.k0, w.position.z);
    let top = w.position.y + 1.42 * sc; if (J.hd) top = J.hd.getWorldPosition(CMD.v3).y; top += (B.up - 0.03) * sc; /* le haut du colis reste sous le menton du client (os de la tête) : on voit son visage · les feuilles et les fleurs montent un peu plus */
    const low = hp.y - 0.25 * sc, kh = Math.min(B.kh * sc, Math.max(0.2, top - low) / B.h), s = B.k * sc + (kh - B.k * sc) * e, hx = hp.x + Math.sin(w.rotation.y) * 0.42 * J.k0, hz = hp.z + Math.cos(w.rotation.y) * 0.42 * J.k0, hy = Math.min(hp.y + 0.02, Math.max(low, top - B.h * kh)); /* un grand colis se tient plus bas (jamais sous la mi-cuisse) et rétrécit s'il le faut */
    B.F.compose(CMD.v2.set(B.from.x + (hx - B.from.x) * e, B.from.y + (hy - B.from.y) * e + Math.sin(e * Math.PI) * 0.9, B.from.z + (hz - B.from.z) * e), CMD.q1.setFromEuler(CMD.e1.set(0, w.rotation.y + (1 - e) * 4, 0)), CMD.v3.set(s, s, s)); me.visible = true; } }
/* la note et le pourboire, au-dessus du client (ou en haut de l'écran s'il n'est pas dans l'image) */
function cmdTagShow(stars, tip, J) { let d = document.getElementById("cmdTag"); if (!d) { d = document.createElement("div"); d.id = "cmdTag"; document.body.appendChild(d); const st = document.createElement("style"); st.textContent = "#cmdTag{position:fixed;left:50%;top:26%;transform:translate(-50%,-50%);z-index:60;pointer-events:none;white-space:nowrap;padding:5px 14px 6px;border-radius:999px;background:rgba(12,10,18,.8);border:1px solid rgba(255,214,120,.55);box-shadow:0 0 18px rgba(255,200,90,.35);font:800 clamp(14px,2.7vw,20px)/1.2 Inter,system-ui,sans-serif;color:#fff;opacity:0;transition:opacity .25s}#cmdTag.on{opacity:1}#cmdTag .cmdst{color:#ffd36e;letter-spacing:2px;margin-right:9px;text-shadow:0 0 10px rgba(255,200,90,.55)}#cmdTag .cmdst i{display:inline;font-style:normal;color:rgba(255,255,255,.28);text-shadow:none}#cmdTag .cmdtp{color:var(--cash)}body.inmenu #cmdTag,body.ufoon #cmdTag,body:has(#guide) #cmdTag{visibility:hidden!important}"; document.head.appendChild(st); }
  d.innerHTML = '<span class="cmdst">' + "★".repeat(stars) + "<i>" + "★".repeat(5 - stars) + '</i></span><span class="cmdtp">' + (tip > 0 ? "Pourboire +" + fmtSp(tip) + " $" : "Pas de pourboire") + "</span>"; void d.offsetWidth; d.classList.add("on"); CMD.tag = { d, t: 0, J }; cmdTagTick(0); }
function cmdTagTick(dt) { const A = CMD.tag; if (!A) return; A.t += dt; if (A.t > 3 || !G.started || G.mode !== "play") { A.d.classList.remove("on"); CMD.tag = null; return; } if (A.t > 2.6) A.d.classList.remove("on");
  let x = innerWidth / 2, y = innerHeight * 0.26; try { const J = A.J; if (J && CMD.joy === J && J.w) { const v = CMD.v1.set(J.w.position.x, J.w.position.y + 2.25 * J.k0, J.w.position.z).project(camera); if (v.z < 1 && Math.abs(v.x) < 0.86 && v.y < 0.8 && v.y > -0.5) { x = (v.x * 0.5 + 0.5) * innerWidth; y = Math.max(96, (-v.y * 0.5 + 0.5) * innerHeight); } } } catch (e) {}
  A.d.style.left = Math.round(x) + "px"; A.d.style.top = Math.round(y) + "px"; }
/* PR4b : le faisceau au-dessus des toits (260 m''')

# ---------- 4 · branchements ----------
rep('try { l0bTick(dt); } catch (e) { if (!L0B.err) { L0B.err = 1; console.warn("l0b", e); } } /* V310.316 */',
    'try { l0bTick(dt); } catch (e) { if (!L0B.err) { L0B.err = 1; console.warn("l0b", e); } } /* V310.316 */ try { cmdTick(dt); } catch (e) { if (!CMD.err) { CMD.err = 1; console.warn("colis", e); } } /* V310.321 (LM1) */')
rep(' + (M.done || 0) + (M.carry ? "c" : "");',
    ' + (M.done || 0) + (M.carry ? "c" : "") + cmdKey(M); /* V310.321 (LM1) : la jauge du colis */')
rep('<div class="s">${M.courses ? "Mamie t\'attend · Suis le point violet" : M.r3 ? (l0bArrow(M) ? "Un client t\'attend · Suis la flèche violette" /* V310.316 (PR4d) */ : "Un client t\'attend · Suis le point violet") : "Livre le colis au point violet"}</div>`',
    '<div class="s">${cmdTxt(M) /* V310.321 (LM1) : le colis en une ligne */ || (M.courses ? "Mamie t\'attend · Suis le point violet" : M.r3 ? (l0bArrow(M) ? "Un client t\'attend · Suis la flèche violette" /* V310.316 (PR4d) */ : "Un client t\'attend · Suis le point violet") : "Livre le colis au point violet")}</div>${cmdBar(M)}`')
rep('if (M.type === "livraison" && M.r3 && ok) { try { l0bPaid(M); } catch (e) {} /* V310.316 (LM1a) */',
    'if (M.type === "livraison" && M.r3 && ok) { try { l0bPaid(M); } catch (e) {} /* V310.316 (LM1a) */ try { cmdPaid(M); } catch (e) {} /* V310.321 (LM1) */')
rep('  if (M.type === "livraison") {\n    destBeacon.visible = false;\n    if (ok) { const gain',
    '  if (M.type === "livraison") {\n    destBeacon.visible = false; if (ok) { try { cmdPaid(M); } catch (e) {} } /* V310.321 (LM1) */\n    if (ok) { const gain')

open(p, "w", encoding="utf-8").write(s)

# ---------- 5 · dictionnaires (clés ajoutées, aucune écrasée) ----------
EN = {
 "Gâteau de mariage : Pas un choc": "Wedding cake: not a single bump",
 "Aquarium : Freine doux": "Fish tank: brake gently",
 "Pizzas brûlantes : # s": "Piping hot pizzas: # s",
 "Bouquet géant : Pas trop vite": "Giant bouquet: not too fast",
 "Télé géante : Évite les trottoirs": "Giant TV: stay off the sidewalks",
 "Plante verte : Doucement dans les virages": "Houseplant: easy in the corners",
 "Colis fragile : Personne ne sait ce que c'est": "Fragile parcel: nobody knows what's inside",
 "Glaces : Elles fondent": "Ice cream: it's melting",
 "Garde la jauge pleine :": "Keep the gauge full:",
 "le client laisse un pourboire.": "the customer leaves a tip.",
 "Pourboire +# $": "Tip +$#",
 "Pas de pourboire": "No tip",
}
X = {
 "de": {"Wedding cake: not a single bump": "Hochzeitstorte: kein einziger Stoß", "Fish tank: brake gently": "Aquarium: sanft bremsen", "Piping hot pizzas: # s": "Heiße Pizzen: # s", "Giant bouquet: not too fast": "Riesenstrauß: nicht zu schnell", "Giant TV: stay off the sidewalks": "Riesenfernseher: weg von den Bordsteinen", "Houseplant: easy in the corners": "Zimmerpflanze: sanft durch die Kurven", "Fragile parcel: nobody knows what's inside": "Zerbrechliches Paket: Niemand weiß, was drin ist", "Ice cream: it's melting": "Eis: es schmilzt", "Keep the gauge full:": "Halte die Anzeige voll:", "the customer leaves a tip.": "der Kunde gibt Trinkgeld.", "Tip +$#": "Trinkgeld +# $", "No tip": "Kein Trinkgeld"},
 "es": {"Wedding cake: not a single bump": "Tarta de boda: ni un golpe", "Fish tank: brake gently": "Acuario: frena suave", "Piping hot pizzas: # s": "Pizzas ardiendo: # s", "Giant bouquet: not too fast": "Ramo gigante: no tan rápido", "Giant TV: stay off the sidewalks": "Tele gigante: evita las aceras", "Houseplant: easy in the corners": "Planta: suave en las curvas", "Fragile parcel: nobody knows what's inside": "Paquete frágil: nadie sabe qué es", "Ice cream: it's melting": "Helados: se derriten", "Keep the gauge full:": "Mantén la barra llena:", "the customer leaves a tip.": "el cliente deja propina.", "Tip +$#": "Propina +# $", "No tip": "Sin propina"},
 "pt": {"Wedding cake: not a single bump": "Bolo de casamento: nem um solavanco", "Fish tank: brake gently": "Aquário: freie com calma", "Piping hot pizzas: # s": "Pizzas pelando: # s", "Giant bouquet: not too fast": "Buquê gigante: não tão rápido", "Giant TV: stay off the sidewalks": "TV gigante: evite as calçadas", "Houseplant: easy in the corners": "Planta: devagar nas curvas", "Fragile parcel: nobody knows what's inside": "Pacote frágil: ninguém sabe o que é", "Ice cream: it's melting": "Sorvetes: estão derretendo", "Keep the gauge full:": "Mantenha a barra cheia:", "the customer leaves a tip.": "o cliente deixa gorjeta.", "Tip +$#": "Gorjeta +$#", "No tip": "Sem gorjeta"},
 "ru": {"Wedding cake: not a single bump": "Свадебный торт: ни одного удара", "Fish tank: brake gently": "Аквариум: тормози плавно", "Piping hot pizzas: # s": "Горячая пицца: # с", "Giant bouquet: not too fast": "Огромный букет: не гони", "Giant TV: stay off the sidewalks": "Огромный телевизор: не заезжай на тротуары", "Houseplant: easy in the corners": "Комнатное растение: плавнее в поворотах", "Fragile parcel: nobody knows what's inside": "Хрупкая посылка: никто не знает, что внутри", "Ice cream: it's melting": "Мороженое: оно тает", "Keep the gauge full:": "Держи шкалу полной:", "the customer leaves a tip.": "клиент оставит чаевые.", "Tip +$#": "Чаевые +$#", "No tip": "Без чаевых"},
}
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
def add(name, kv):
    f = os.path.join(d, name + ".json")
    if not os.path.exists(f): return
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); new = {k: v for k, v in kv.items() if k not in j}
    if not new: return
    body = raw.rstrip(); assert body.endswith("}")
    multi = "\n" in body.strip()[1:-1]
    extra = ("," + ("\n " if multi else " ")).join(json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) for k, v in new.items())
    body = body[:-1].rstrip() + ("," + ("\n " if multi else " ")) + extra + ("\n}" if multi else "}")
    json.loads(body); open(f, "w", encoding="utf-8").write(body)
if os.path.isdir(d):
    add("en", EN)
    for l, kv in X.items(): add(l, kv)
print("ok")
