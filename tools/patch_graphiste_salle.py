#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · SALG1 : les gestes de la salle, pour la fiche 14 (rien n'est appelé tant que la salle ne s'en sert pas).
Le personnage entier fait l'exercice, la barre dans les mains, et le geste suit un nombre k de 0 (bas de l'effort) à 1 (haut) : donc le doigt.
6 exercices : curl, couche, squat, hanches, traction, dips. Homme et femme, corps de départ compris.
Mode d'emploi : tools/graphiste_missions/LISEZMOI_SALLE.txt · Usage : python3 tools/patch_graphiste_salle.py index.html · rejouable. Se pose seul ou après patch_graphiste_persos.py."""
import re, sys, os
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const SALG = " in s:
    print("SALG1 : déjà posé"); sys.exit(0)
IK = ""
if "function ikDeux(" not in s:
    p = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_graphiste_persos.py"), encoding="utf-8").read()
    IK = p[p.index("/* deux os posés sur un point du monde"):p.index("/* le colis tenu à deux mains")]
BLOC = IK + r'''/* ---------- SALG1 · les gestes de la salle ----------
   salgDebut(g, ex, x, y, z, h) · salgMonte(k) · salgCam(ex) · salgFin() */
const SALG = { g: null, ex: "", k: 0, kk: 0, bar: null, v: {}, L: {
  curl: { clip: "Idle_Loop", prise: 0.21, sup: 1, disque: 0.13 }, couche: { clip: "Laying_On_Back", prise: 0.36, disque: 0.225, banc: 0.47 }, squat: { clip: "Back_Squat", prise: 0.4, disque: 0.225 },
  hanches: { clip: "Laying_On_Back", prise: 0.34, disque: 0.225, banc: 0.45 }, traction: { clip: "Hanging_Idle", prise: 0.3, fixe: 2.32 }, dips: { clip: "Idle_Loop", prise: 0.3, fixe: 1.18 } } };
function salgV(n) { return SALG.v[n] || (SALG.v[n] = new THREE.Vector3()); }
/* la barre et ses disques : 1 dessin */
function salgBarre(r) { const U = THREE.BufferGeometryUtils, P = [], met = (ra, l, c, x) => { let g = new THREE.CylinderGeometry(ra, ra, l, ra > 0.05 ? 20 : 8); g = g.toNonIndexed(); g.rotateZ(Math.PI / 2); g.translate(x, 0, 0); g.deleteAttribute("uv"); const n = g.attributes.position.count, a = new Float32Array(n * 3), k = new THREE.Color(c); for (let i = 0; i < n; i++) { a[i * 3] = k.r; a[i * 3 + 1] = k.g; a[i * 3 + 2] = k.b; } g.setAttribute("color", new THREE.BufferAttribute(a, 3)); P.push(g); };
  const L = r < 0.2 ? 1.3 : 1.9, d = L / 2 - 0.16; met(0.014, L, 0xc4c9d2, 0); [-1, 1].forEach(q => { met(r, 0.045, 0xff2d55, q * d); met(r * 0.55, 0.055, 0x1a1a20, q * d); met(r * 0.78, 0.03, 0x24242c, q * (d - 0.045)); met(0.026, 0.05, 0x9aa0aa, q * (d + 0.055)); });
  const m = new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 60 }); m.userData.noSnow = true; const o = new THREE.Mesh(U.mergeBufferGeometries(P), m); o.castShadow = false; return o; }
function salgDebut(g, ex, x, y, z, h) { const X = SALG.L[ex], u = g && g.userData; if (!X || !u || !u.mixer || !u.clipSet || !u.clipSet[X.clip]) return false; salgFin(); if (!u.sgB) { const B = u.sgB = {}; g.traverse(o => { if (o.isBone) B[o.name] = o; }); } if (!u.sgB.hand_l || !u.sgB.thigh_l) return false;
  setClip(g, null); if (!setClip(g, X.clip, 0, 0)) return false; u.act.time = 0; Object.assign(SALG, { g, ex, k: 0, kk: 0, t: 0, x, y, z, h, vis: g.visible, r0: g.rotation.clone(), p0: g.position.clone() }); u.salg = 1; g.visible = true;
  if (X.disque) { SALG.bar = salgBarre(X.disque); scene.add(SALG.bar); } /* le poing fermé, le même pour tous */ if (!SALG.doigts) { const c = HQ.clips.m.Idle_Loop; SALG.doigts = c ? c.tracks.filter(t => /^(index|middle|ring|pinky|thumb)_.*quaternion$/.test(t.name)).map(t => [t.name.split(".")[0], Array.from(t.values.slice(0, 4))]) : []; } return true; }
function salgMonte(k) { SALG.k = clamp(k, 0, 1); }
function salgFin() { const g = SALG.g; if (SALG.bar) { scene.remove(SALG.bar); SALG.bar.geometry.dispose(); SALG.bar.material.dispose(); SALG.bar = null; } if (!g) return; SALG.g = null; delete g.userData.salg; setClip(g, null); g.rotation.copy(SALG.r0); g.position.copy(SALG.p0); g.visible = SALG.vis; }
/* une vue qui montre le personnage entier et la barre : [œil, cible, angle] */
function salgCam(etroit) { const S = SALG, c = Math.cos(S.h), s = Math.sin(S.h), T = { curl: [1.7, 1.45, 2.7, 0, 1.08, 0], couche: [2.3, 1.45, 1.5, 0, 0.68, 0], squat: [2.0, 1.4, 2.7, 0, 1.1, 0], hanches: [2.4, 1.2, 1.3, 0, 0.5, 0.25], traction: [1.0, 1.95, 3.4, 0, 1.62, 0], dips: [2.0, 1.5, 2.8, 0, 1.3, 0] }[S.ex], z = etroit ? 1.35 : 1, P = (a, b) => [S.x + a * c + b * s, S.z - a * s + b * c], o = P(T[0] * z, T[2] * z), q = P(T[3], T[5]); return [o[0], S.y + T[1], o[1], q[0], S.y + T[4], q[1], 50]; }
/* la main prend la barre : p le point de la barre, ax son axe vers l'extérieur du corps, sup : paume vers le haut, w0 : le coude part de ce côté */
function salgPrise(B, c, p, dehors, sup, pole) { const a = B["upperarm_" + c], b = B["lowerarm_" + c], m = B["hand_" + c], i1 = B["index_01_" + c], p1 = B["pinky_01_" + c], T = salgV("T" + c).copy(p), I = salgV("I"), Q = salgV("Q"), H = salgV("H"), F = salgV("F"), K = salgV("K"), D = salgV("D"), q = SALG.q || (SALG.q = new THREE.Quaternion()), w = SALG.w || (SALG.w = new THREE.Quaternion()), pq = SALG.pq || (SALG.pq = new THREE.Quaternion());
  for (let n = 0; n < 4; n++) { ikDeux(a, b, m, T, pole, 1); const lire = () => { i1.getWorldPosition(I); p1.getWorldPosition(Q); m.getWorldPosition(H); };
    /* le poignet droit dans l'axe de l'avant-bras, puis les phalanges le long de la barre, moitié avant-bras, moitié main */
    [b, m].forEach((os, e) => { lire(); b.getWorldPosition(F); F.subVectors(H, F).normalize(); K.subVectors(Q, I); K.addScaledVector(F, -K.dot(F)).normalize(); D.copy(dehors); if (sup) D.negate(); D.addScaledVector(F, -D.dot(F)); if (D.lengthSq() < 1e-4) return; D.normalize(); let an = Math.acos(clamp(K.dot(D), -1, 1)); if (salgV("X").crossVectors(K, D).dot(F) < 0) an = -an; q.setFromAxisAngle(F, e ? an : an * 0.5); os.getWorldQuaternion(w); w.premultiply(q); os.parent.getWorldQuaternion(pq); os.quaternion.copy(pq.invert().multiply(w)); os.updateMatrixWorld(true); });
    lire(); I.lerp(Q, 0.5); H.lerp(I, 0.86); /* le creux de la main */ T.add(H.subVectors(p, H)); } }
/* appelé juste après l'animation du personnage : il prend la pose de l'effort */
function salgPose(g, dt) { const S = SALG, X = S.L[S.ex]; if (g !== S.g || !X) return; const u = g.userData, B = u.sgB, ex = S.ex; S.kk += (S.k - S.kk) * Math.min(1, dt * 11); S.t += dt; const k = S.kk, e = k * k * (3 - 2 * k), souf = Math.sin(S.t * 2.2) * 0.004, tr = Math.sin(S.t * 31) * 0.0035 * k * (1 - k) * 4; /* il souffle, et tremble au milieu de l'effort */
  if (u.act) { u.act.timeScale = 0; u.act.time = ex === "squat" ? u.act.getClip().duration * (0.5 - 0.5 * e) : 0; u.mixer.update(0); rigScales(g); } for (const [n, v] of S.doigts) if (B[n]) B[n].quaternion.fromArray(v); for (const n of ["hand_l", "hand_r"]) if (!B["r" + n]) { const z = (u.binds || []).find(q => q[0] === B[n]); B["r" + n] = z ? z[1] : B[n].quaternion.clone(); } B.hand_l.quaternion.copy(B.rhand_l); B.hand_r.quaternion.copy(B.rhand_r); /* poignets droits */
  const c = Math.cos(S.h), s = Math.sin(S.h), W = (o, a, y, b) => o.set(S.x + a * c + b * s, S.y + y, S.z - a * s + b * c), dg = salgV("dg").set(c, 0, -s), dd = salgV("dd").set(-c, 0, s), pos = (n, v) => B[n].getWorldPosition(salgV(v)), av = salgV("av").set(s, 0, c), pole = (l, y, a) => salgV("po").set(dg.x * l + av.x * a, y, dg.z * l + av.z * a), bar = salgV("bar"), pt = salgV("pt");
  const vent = u.belly ? Math.max(0, u.belly.scale.z - 1) : 0; /* 0 mince, 0,35 au départ */ g.rotation.order = "YXZ"; g.rotation.set(0, S.h, 0); W(g.position, 0, 0, 0);
  const deux = (y, a, sup, pl) => { W(bar, 0, y + tr, a); ["l", "r"].forEach((q, i) => { const d = i ? dd : dg; pt.copy(bar).addScaledVector(d, X.prise); salgPrise(B, q, pt, d, sup, pole(i ? -pl[0] : pl[0], pl[1], pl[2])); }); };
  /* le pied à plat, la pointe devant */
  const plat = (q, sg) => { const o = B["foot_" + q], b = B["ball_" + q]; if (!b) return; const F = salgV("F"), H = salgV("H"), K = salgV("K"), w = SALG.w || (SALG.w = new THREE.Quaternion()), pq = SALG.pq || (SALG.pq = new THREE.Quaternion()), t = SALG.q || (SALG.q = new THREE.Quaternion()); o.getWorldPosition(F); b.getWorldPosition(H); K.subVectors(H, F).normalize(); H.copy(av).multiplyScalar(sg).addScaledVector(dg, q === "l" ? 0.2 : -0.2); H.y = -0.5; t.setFromUnitVectors(K, H.normalize()); o.getWorldQuaternion(w); w.premultiply(t); o.parent.getWorldQuaternion(pq); o.quaternion.copy(pq.invert().multiply(w)); o.updateMatrixWorld(true); };
  /* la vraie longueur de ses bras, main comprise */
  const bras = () => pos("upperarm_l", "b1").distanceTo(pos("lowerarm_l", "b2")) + salgV("b2").distanceTo(pos("hand_l", "b3")) + 0.075, tete = f => ["neck_01", "Head"].forEach(n => { const z = (u.binds || []).find(q => q[0] === B[n]); if (z) B[n].quaternion.slerp(z[1], f); });
  const pieds = (l, a, y, py, pa) => ["l", "r"].forEach((q, i) => { ikDeux(B["thigh_" + q], B["calf_" + q], B["foot_" + q], W(pt, i ? -l : l, y, a), pole(i ? -0.25 : 0.25, py, pa), 1); plat(q, Math.sign(pa) || 1); });
  if (ex === "curl") { g.updateMatrixWorld(true); const sh = pos("upperarm_l", "sh"), th = 0.42 + e * 1.95, ye = sh.y - S.y - 0.27, r = 0.31; let y = ye - Math.cos(th) * r, a = 0.03 + Math.sin(th) * r; const ha = clamp(1 - Math.abs(y - 1.02) / 0.3, 0, 1); a = Math.max(a, 0.17 + (0.13 + vent * 0.34) * Math.sqrt(ha)); deux(y + souf, a, 1, [0.35, -1, -0.45]); }
  else if (ex === "couche" || ex === "hanches") { g.updateMatrixWorld(true); const pv = pos("pelvis", "pv"), nk = pos("neck_01", "nk"), dos = 0.115, ax = salgV("ax").subVectors(nk, pv), sens = ax.x * s + ax.z * c > 0 ? 1 : -1; /* de quel côté va la tête */
    if (ex === "couche") { g.position.y += S.y + X.banc + dos - pv.y; g.updateMatrixWorld(true); pos("upperarm_l", "sh"); pos("upperarm_r", "sb"); const sh = salgV("sh").lerp(salgV("sb"), 0.5), ya = sh.y - S.y, za = (sh.x - S.x) * s + (sh.z - S.z) * c, pvz = (pos("pelvis", "pv").x - S.x) * s + (salgV("pv").z - S.z) * c; pieds(0.27, pvz - sens * 0.5, 0.1, 1, -sens * 0.4);
      const Lb = bras(), ec = X.prise - 0.17, ht = Math.sqrt(Math.max(0.05, Lb * Lb - ec * ec)) * 0.985, bas = 0.17 + vent * 0.12; deux(ya + bas + e * (ht - bas) + souf, za - sens * (0.14 - e * 0.12), 0, [1, -0.5, -sens * 0.35]); }
    else { /* le haut du dos sur le banc, le bassin monte */ const ph = 0.62 * (1 - e) - 0.03; g.rotation.set(-sens * ph, S.h, 0); g.updateMatrixWorld(true); pos("upperarm_l", "sh"); pos("upperarm_r", "sb"); const sh = salgV("sh").lerp(salgV("sb"), 0.5); g.position.y += S.y + X.banc + 0.09 - sh.y; W(pt, 0, 0, 0); g.position.x += pt.x - sh.x; g.position.z += pt.z - sh.z; g.updateMatrixWorld(true); const p = pos("pelvis", "pv"), pz = (p.x - S.x) * s + (p.z - S.z) * c, py = p.y - S.y; pieds(0.19, -sens * 0.98, 0.1, 1, -sens * 0.3);
      deux(Math.max(0.235, py + 0.16 + vent * 0.1), pz - sens * 0.1, 0, [1, -0.2, sens * 0.4]); } }
  else if (ex === "squat") { g.updateMatrixWorld(true); const n = pos("neck_01", "nk"), sp = pos("spine_03", "sp"); const y = n.y - S.y - 0.05, a = (n.x - S.x) * s + (n.z - S.z) * c - 0.1; deux(y, a, 0, [0.5, -1, -0.7]); }
  else if (ex === "traction") { g.updateMatrixWorld(true); tete(0.55 + 0.35 * e); const sh = pos("upperarm_l", "sh"), Lb = bras(), ec = X.prise - 0.17, bas = Math.sqrt(Math.max(0.05, Lb * Lb - ec * ec)) * 0.985; g.position.y += S.y + X.fixe - bas - sh.y + e * (bas - 0.08); const re = 0.04 + (0.12 + vent * 0.2) * e; g.position.x -= s * re; g.position.z -= c * re; g.rotation.x = -0.12 * e; g.updateMatrixWorld(true); deux(X.fixe, 0, 0, [0.8, -1, -0.15]); }
  else if (ex === "dips") { g.updateMatrixWorld(true); const sh = pos("upperarm_l", "sh"), larg = X.prise + 0.03, Lb = bras() * 0.975 - 0.02; g.position.y += S.y + X.fixe + Lb - 0.25 * (1 - e) - sh.y; g.rotation.x = 0.2 * (1 - e); g.updateMatrixWorld(true); const hy = pos("pelvis", "pv").y - S.y; ["l", "r"].forEach((q, i) => { ikDeux(B["thigh_" + q], B["calf_" + q], B["foot_" + q], W(pt, i ? -0.09 : 0.09, hy - 0.52, -0.42), pole(0, -0.2, 1), 1); const d = i ? dd : dg; W(pt, i ? -larg : larg, X.fixe, 0.02); salgPrise(B, q, pt, av, 1, pole(i ? -0.35 : 0.35, 0.1, -1)); }); }
  if (S.bar) { S.bar.position.copy(bar); S.bar.rotation.set(0, S.h, 0); } }
'''
A = "/* Salle */\nfunction gymClip3d("
assert s.count(A) == 1; s = s.replace(A, BLOC + A)
H = "u.mixer.update(dt); rigScales(g); "
assert s.count(H) == 1; s = s.replace(H, H + "if (u.salg) { salgPose(g, dt); continue; } ")
open(f, "w", encoding="utf-8").write(s); print("SALG1 : posé")
