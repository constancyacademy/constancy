#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · PERSOS1 : les personnages des missions principales et leurs gestes neufs (fiche 17).
À poser après patch_graphiste_vis1.py. ?persos1=0 : les fonctions rendent null, les scènes se passent des personnages neufs.
Rien n'est chargé ni dessiné tant qu'une mission n'appelle pas prsVeut ou prsActeur : 0 dessin hors mission.
Fichiers : assets/3d/client_vendeur.glb, client_gardienne.glb (personnages neufs), gestes_*.glb (gestes seuls, ajoutés aux personnages déjà en jeu).
Mode d'emploi pour les missions : tools/graphiste_missions/LISEZMOI.txt
Usage : python3 tools/patch_graphiste_persos.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const PRS = " in s:
    print("PERSOS1 : déjà posé"); sys.exit(0)
assert "const VIS1 = " in s, "poser d'abord patch_graphiste_vis1.py"
A = "function lcsClear() {"
assert s.count(A) == 1
BLOC = r'''/* ---------- PERSOS1 · les personnages des missions principales, leurs gestes et ce qu'ils tiennent · ?persos1=0 ----------
   prsVeut(clé) : le charge en fond, dès l'annonce de la mission · prsActeur(clé, x, z, geste, taille) : { w, mx, k } comme lcsActor, ou null tant qu'il n'est pas prêt
   prsGeste(A, geste, { une, fondu, suite }) : passe à un autre geste en fondu · prsTient(A, "cles" | "telephone" | "colis" | null) : dans sa main droite */
const PRS = { on: !/[?&]persos1=0\b/.test(location.search), g: {}, avec: ["repartitrice", "chefcrew", "responsable", "josette", "touriste", "grandpere", "conductrice"], neufs: ["vendeur", "gardienne"], o: {} };
function prsVeut(k, objet) { if (objet && !PRS.o["p" + objet]) { PRS.o["p" + objet] = 1; prsObjet(objet, m => prsChauffe(m)); } const c = k.replace("client_", ""); if (!PRS.on && PRS.neufs.includes(c)) return; lcsWant(k); if (!PRS.on || PRS.g[k] || !PRS.avec.includes(c)) return; PRS.g[k] = 1;
  try { new THREE.GLTFLoader().load("assets/3d/gestes_" + c + ".glb", g => { PRS.g[k] = g.animations || []; }, undefined, () => { PRS.g[k] = []; }); } catch (e) { PRS.g[k] = []; } }
function prsPret(k) { const S = LCS.src[k]; if (!S || !S.sc) return false; const G = PRS.g[k]; if (PRS.on && PRS.avec.includes(k.replace("client_", ""))) { if (!Array.isArray(G)) return false; if (!S.prs) { S.prs = 1; S.an = S.an.concat(G); } } if (!S.prc) { S.prc = 1; prsChauffe(S.sc); } return true; }
/* son programme et son image partent en fond, avant qu'il entre en scène : pas d'à-coup à sa première image */
function prsChauffe(sc) { const L = [], N = []; sc.traverse(o => { if (o.isMesh) L.push(o); }); scene.traverseVisible(o => { if (o.isLight) N.push(o); }); try { L.forEach(o => { if (o.material.map) renderer.initTexture(o.material.map); }); if (typeof chgLance === "function") chgLance(L, N, 5).catch(() => 0); } catch (e) {} }
function prsActeur(k, x, z, geste, sz) { prsVeut(k); if (!prsPret(k)) return null; const A = lcsActor(k, x, z, geste, sz); if (A) { const i = LCS.act.indexOf(A); if (i >= 0) LCS.act.splice(i, 1); A.gst = geste; } return A; }
function prsGeste(A, nom, o) { if (!A) return false; const S = LCS.src[A.k], a = S && S.an.find(q => q.name === nom); if (!a) return false; o = o || {}; const n = A.mx.clipAction(a); if (A.act === n && !o.une) return true; const f = o.fondu == null ? 0.3 : o.fondu;
  let v = A.act; if (!v) { const a0 = S.an.find(q => q.name === A.gst) || S.an[0]; v = a0 && A.mx.clipAction(a0); } n.reset(); n.setLoop(o.une ? THREE.LoopOnce : THREE.LoopRepeat, Infinity); n.clampWhenFinished = !!o.une; n.play(); if (v && v !== n) { if (f > 0) n.crossFadeFrom(v, f, false); else v.stop(); } A.act = n; A.gst = nom;
  if (A.fin) { A.mx.removeEventListener("finished", A.fin); A.fin = null; } if (o.une && o.suite) { A.fin = e => { if (e.action === n) prsGeste(A, o.suite, { fondu: 0.35 }); }; A.mx.addEventListener("finished", A.fin); } return true; }
function prsOte(A) { if (!A) return; try { prsTient(A, null); A.mx.stopAllAction(); scene.remove(A.w); } catch (e) {} }
/* leur matière : la même lumière de scène que les personnages (VIS1), sans neige */
function prsMat(o) { const m = new THREE.MeshStandardMaterial(Object.assign({ roughness: 0.8, metalness: 0 }, o)); m.userData.noSnow = true; if (VIS1.on) m.onBeforeCompile = vis1Perso; return m; }
/* un objet dans la main : 1 dessin, sans marque */
function prsObjet(q, cb) { const D = PRS.o; if (q === "colis") { acxMod("colis_carton", 0.42, m => { if (!D.cm) { D.cm = prsMat({ map: m.material.map, color: m.material.color, vertexColors: m.material.vertexColors }); } m.material = D.cm; cb(m); }); return; } if (!D[q]) { const U = THREE.BufferGeometryUtils, P = [], met = (g, c, x, y, z, rx, rz) => { g = g.index ? g.toNonIndexed() : g; if (rx) g.rotateX(rx); if (rz) g.rotateZ(rz); g.translate(x, y, z); g.deleteAttribute("uv"); const n = g.attributes.position.count, a = new Float32Array(n * 3), k = new THREE.Color(c); for (let i = 0; i < n; i++) { a[i * 3] = k.r; a[i * 3 + 1] = k.g; a[i * 3 + 2] = k.b; } g.setAttribute("color", new THREE.BufferAttribute(a, 3)); P.push(g); };
    if (q === "cles") { met(new THREE.TorusGeometry(0.018, 0.0028, 5, 14), 0xd8dce4, 0, 0, 0); met(new THREE.BoxGeometry(0.036, 0.062, 0.013), 0x15161b, 0, -0.05, 0); met(new THREE.BoxGeometry(0.018, 0.008, 0.015), 0x7d8492, 0, -0.036, 0); met(new THREE.BoxGeometry(0.018, 0.008, 0.015), 0x7d8492, 0, -0.054, 0); met(new THREE.BoxGeometry(0.009, 0.05, 0.003), 0xe8c45a, 0.022, -0.04, 0.004, 0, 0.45); }
    else { met(new THREE.BoxGeometry(0.072, 0.15, 0.009), 0x101116, 0, 0, 0); met(new THREE.BoxGeometry(0.064, 0.138, 0.002), 0x9fd4ff, 0, 0, 0.0055); }
    D.m = D.m || prsMat({ vertexColors: true }); D[q] = { g: U.mergeBufferGeometries(P), m: D.m }; } const m = new THREE.Mesh(D[q].g, D[q].m); m.castShadow = false; cb(m); }
function prsTient(A, q) { if (!A) return; if (A.obj && A.obj.parent) A.obj.parent.remove(A.obj); A.obj = null; A.tient = q; if (!q) return; prsObjet(q, m => { if (A.tient !== q || !A.w.parent) return; A.obj = m; if (q === "colis") { A.w.add(m); m.visible = false; A.don = 0; return; } A.w.add(m); m.visible = false; }); }
/* deux os posés sur un point du monde : a épaule, b coude, c poignet · p le point, pl le côté où part le coude, w la force · sert aussi à la salle (barre, tractions) */
const IK2 = {}; function ikDeux(a, b, c, p, pl, w) { if (!a || !b || !c) return; const V = IK2, v = k => V[k] || (V[k] = new THREE.Vector3()), q = k => V[k] || (V[k] = new THREE.Quaternion()); a.updateWorldMatrix(true, false); b.updateWorldMatrix(false, false); c.updateWorldMatrix(false, false);
  const A = v("A").setFromMatrixPosition(a.matrixWorld), B = v("B").setFromMatrixPosition(b.matrixWorld), C = v("C").setFromMatrixPosition(c.matrixWorld), T = v("T").copy(C).lerp(p, w == null ? 1 : w), l1 = A.distanceTo(B), l2 = B.distanceTo(C), D = v("D").subVectors(T, A), d = Math.min(Math.max(D.length(), Math.abs(l1 - l2) + 1e-4), (l1 + l2) * 0.999); D.normalize();
  const k = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), h = Math.sqrt(Math.max(0, 1 - k * k)), N = v("N").copy(pl).addScaledVector(D, -pl.dot(D)).normalize(), E = v("E").copy(A).addScaledVector(D, l1 * k).addScaledVector(N, l1 * h), F = v("F").copy(A).addScaledVector(D, d);
  const tourne = (o, de, vers) => { const Q = q("Q").setFromUnitVectors(de.normalize(), vers.normalize()), W = q("W"), S = v("S"), X = v("X"); o.matrixWorld.decompose(X, W, S); W.premultiply(Q); const Pq = q("P"); o.parent.matrixWorld.decompose(X, Pq, S); o.quaternion.copy(Pq.invert().multiply(W)); o.updateMatrix(); o.updateWorldMatrix(false, true); };
  tourne(a, v("u1").subVectors(B, A), v("u2").subVectors(E, A)); b.updateWorldMatrix(false, false); B.setFromMatrixPosition(b.matrixWorld); C.setFromMatrixPosition(c.matrixWorld); tourne(b, v("u1").subVectors(C, B), v("u2").subVectors(F, B)); }
/* le colis tenu à deux mains : il part du ventre, puis se tend vers toi. A.don : 0 contre lui, 1 tendu · sans rien faire, il se tend seul en 1,2 s */
function prsColis(A) { const m = A.obj; if (!m || A.tient !== "colis") return; const w = A.w, O = A.os || (A.os = ["Left", "Right"].map(c => ["Arm", "ForeArm", "Hand"].map(n => w.getObjectByName("mixamorig" + c + n)))), e = A.don * A.don * (3 - 2 * A.don), v = PRS.v1 || (PRS.v1 = new THREE.Vector3()), u = PRS.v2 || (PRS.v2 = new THREE.Vector3());
  const hy = 0.94 + 0.12 * e, hz = 0.34 + 0.2 * e; m.position.set(0, hy - 0.13, hz); m.visible = true; const R = w.matrixWorld.elements; O.forEach((B, i) => { const s = i ? -1 : 1; v.set(s * 0.245, hy - 0.03, hz - 0.07); w.localToWorld(v); u.set(R[0] * s * 0.8, -0.75, R[2] * s * 0.8); ikDeux(B[0], B[1], B[2], v, u, 1); }); }
/* le téléphone à l'oreille droite, quel que soit le geste du corps */
function prsOreille(A) { const w = A.w, O = A.or || (A.or = ["RightArm", "RightForeArm", "RightHand", "Head"].map(n => w.getObjectByName("mixamorig" + n))); if (!O[3]) return; w.updateMatrixWorld(true); const v = PRS.v1 || (PRS.v1 = new THREE.Vector3()), u = PRS.v2 || (PRS.v2 = new THREE.Vector3()), h = PRS.v3 || (PRS.v3 = new THREE.Vector3()), R = w.matrixWorld.elements;
  O[3].getWorldPosition(h); u.set(R[0], 0, R[2]); v.copy(h).addScaledVector(u, -0.19); v.y -= 0.03; v.x += R[8] * 0.05; v.z += R[10] * 0.05; u.set(-R[0] * 0.7 + R[8] * 0.3, -0.8, -R[2] * 0.7 + R[10] * 0.3); ikDeux(O[0], O[1], O[2], v, u, 1);
  /* la main monte le long de la joue, l'écran contre l'oreille */ const q = PRS.q1 || (PRS.q1 = new THREE.Quaternion()), f = w.getObjectByName("mixamorigRightHandMiddle1"); if (f) { f.updateWorldMatrix(true, false); const a = f.getWorldPosition(new THREE.Vector3()), b = O[2].getWorldPosition(new THREE.Vector3()), d = a.sub(b).normalize(), Q = q.setFromUnitVectors(d, u.set(R[0] * 0.25, 1, R[2] * 0.25).normalize()), W = new THREE.Quaternion(), P = new THREE.Quaternion(); O[2].getWorldQuaternion(W); O[2].parent.getWorldQuaternion(P); O[2].quaternion.copy(P.invert().multiply(W.premultiply(Q))); O[2].updateMatrixWorld(true); }
  A.obj.visible = true; O[3].getWorldPosition(h); w.worldToLocal(h); A.obj.position.set(h.x - 0.155, h.y + 0.03, h.z + 0.05); A.obj.rotation.set(-0.25, Math.PI / 2, 0); }
/* les clés pendent au bout des doigts, l'anneau entre le pouce et l'index, face à celui à qui il les tend */
function prsCles(A) { const w = A.w, O = A.oc || (A.oc = ["Index4", "Thumb4", "Index3", "Thumb3"].map(n => w.getObjectByName("mixamorigRightHand" + n))), a = O[0] || O[2], b = O[1] || O[3], v = PRS.v1 || (PRS.v1 = new THREE.Vector3()), u = PRS.v2 || (PRS.v2 = new THREE.Vector3()); if (!a) return; w.updateMatrixWorld(true); a.getWorldPosition(v); if (b) v.lerp(b.getWorldPosition(u), 0.35); w.worldToLocal(v); A.obj.visible = true; A.obj.scale.setScalar(1.35); A.obj.position.set(v.x, v.y - 0.012, v.z + 0.02); A.obj.rotation.set(0, 0.35, 0.05 * Math.sin((A.bal = (A.bal || 0) + 0.09))); }
function prsPas(A, dt) { if (!A) return; A.mx.update(dt); if (A.obj && A.tient === "telephone") prsOreille(A); else if (A.obj && A.tient === "cles") prsCles(A); if (A.tient === "colis" && A.obj) { A.don = Math.min(1, (A.don || 0) + dt / 1.2); A.w.updateMatrixWorld(true); prsColis(A); } }
'''
s = s.replace(A, BLOC + A)
open(f, "w", encoding="utf-8").write(s); print("PERSOS1 : posé")
