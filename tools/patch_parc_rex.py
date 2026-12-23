#!/usr/bin/env python3
# V310.323 · • Développeur · Parc · LE REX (Thomas, 23.12.2026 17h36 : « Le Rex bug, encore à mort. Le problème n'a pas été réglé. »
# · fichier MODIFICATION : « Au niveau du parc, le dinosaure bugue toujours […] Le dinosaure rebondit sur lui-même. Je parle du Rex ici. »)
#
# CAUSE (mesurée sur la V310.322.2, format iPhone à l'horizontale) : les deux gestes livrés avec le Rex Tripo
# (assets/3d/rex.glb, squelette de bipède posé sur un dinosaure) replient les cuisses de 90 à 140° vers l'arrière. Le jeu jouait
# le geste « Walk » puis recalait le pied le plus bas au sol à chaque image (rex4Feet) : corps couché à plat ventre, pattes en l'air,
# jusqu'à 9 m de saut entre deux images.
#
# CORRECTIF : le Rex garde sa pose debout et le jeu anime ses os lui-même (rex4Rig) : pas réglé sur la distance parcourue (aucun pied
# qui glisse), genou et cheville qui plient au retour, pied d'appui posé sur le sol sous lui, corps qui balance, rugissement tête levée,
# pas sonores calés sur les pieds. Pendant « Le Rex s'échappe », il respire à l'arrêt, rugit vraiment et marche à la vitesse où il avance.
#
# TAILLE : la queue de la maquette n'a pas d'os et le jeu calculait la taille sur les os. Debout, le Rex mesurait 126 m de long et
# 63 m de haut : sa queue traversait le mur de son enclos (54 m de rayon). Ramené à 60 m de long, queue comprise (29 m de haut).
#
# Témoin : ?rexfix=0 remet l'ancien comportement. Aucun dessin en plus, aucun fichier en plus, aucun texte.
# Usage : python3 tools/patch_parc_rex.py index.html
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const REXFIX = " in s:
    print("déjà posé :", p)
    sys.exit(0)


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


RIG = r'''/* V310.323 · • Développeur · Parc (Thomas, 23.12.2026 17h36 : « Le Rex bug, encore à mort » · MODIFICATION : « Le dinosaure rebondit sur lui-même ») · CAUSE : les deux gestes livrés avec le Rex Tripo (squelette de bipède posé sur un dinosaure) replient les cuisses de 90 à 140° vers l'arrière, puis rex4Feet recalait le pied le plus bas au sol à chaque image (corps couché, pattes en l'air, 9 m de saut entre deux images) · CORRECTIF : le Rex garde sa pose debout et le jeu anime ses os lui-même · pas réglé sur la distance parcourue (aucun pied qui glisse), genou et cheville qui plient au retour, pied d'appui posé sur le sol sous lui, rugissement tête levée, pas sonores calés sur les pieds · témoin ?rexfix=0 */
const REXFIX = !/[?&]rexfix=0\b/.test(location.search);
function rex4Rig(mi, g) { const u = mi.userData; try { if (u.mixer) u.mixer.stopAllAction(); } catch (e) {} { const k = ANIMATED.indexOf(mi); if (k >= 0) ANIMATED.splice(k, 1); }
  /* la pose debout est celle des os du fichier, relue sur le modèle d'origine · surtout pas skeleton.pose() : les sommets sont quantifiés et leur échelle est rangée dans les matrices de liaison, le Rex doublerait de taille */
  const P0 = MODELS.trex4 && MODELS.trex4.proto; if (!P0) return null; mi.traverse(b => { if (!b.isBone) return; const o = P0.getObjectByName(b.name); if (o && o.isBone) { b.position.copy(o.position); b.quaternion.copy(o.quaternion); b.scale.copy(o.scale); } }); mi.position.y = 0; g.updateMatrixWorld(true);
  /* la maquette debout, mesurée sur ses sommets (au repos, tous les os portent la même matrice) : sa semelle et sa vraie longueur · sa queue n'a pas d'os, la taille calculée sur les os ne la voyait pas : 126 m de long en jeu, la queue sortait de l'enclos · ramenée à 60 m, queue comprise */
  let sole = null; try { let sm = null; mi.traverse(o => { if (o.isSkinnedMesh && !sm) sm = o; }); const at = sm.geometry.attributes.position, ar = at.array, nrm = at.normalized ? (ar instanceof Int16Array ? 32767 : ar instanceof Uint16Array ? 65535 : ar instanceof Int8Array ? 127 : ar instanceof Uint8Array ? 255 : 1) : 1, e = new THREE.Matrix4().multiplyMatrices(sm.skeleton.bones[0].matrixWorld, sm.skeleton.boneInverses[0]).multiply(sm.bindMatrix).premultiply(new THREE.Matrix4().copy(g.matrixWorld).invert()).elements; let y0 = Infinity, z0 = Infinity, z1 = -Infinity; for (let i = 0; i < at.count; i++) { const x = at.getX(i), y = at.getY(i), z = at.getZ(i), wz = (e[2] * x + e[6] * y + e[10] * z) / nrm + e[14]; y0 = Math.min(y0, (e[1] * x + e[5] * y + e[9] * z) / nrm + e[13]); z0 = Math.min(z0, wz); z1 = Math.max(z1, wz); }
    if (isFinite(y0) && z1 > z0) { const f = clamp(60 / ((z1 - z0) * (g.scale.y || 1)), 0.2, 1); mi.scale.multiplyScalar(f); sole = y0 * f; g.updateMatrixWorld(true); } } catch (e) {}
  const gi = new THREE.Matrix4().copy(g.matrixWorld).invert(), gq = g.getWorldQuaternion(new THREE.Quaternion()), pq = new THREE.Quaternion(), q = new THREE.Quaternion(), SC = g.scale.y || 1, AX = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 1, 0) }, B = n => mi.getObjectByName(n);
  const P = b => { g.updateMatrixWorld(true); return b.getWorldPosition(new THREE.Vector3()).applyMatrix4(gi); }; /* position d'un os dans le repère du Rex, en unités du modèle */
  const hip = B("Hip"), head = B("Head"), tL = B("L_ToeBase"), tR = B("R_ToeBase"), fL = B("L_Foot"), fR = B("R_Foot"), thL = B("L_Thigh"), thR = B("R_Thigh"); if (!hip || !head || !tL || !tR || !fL || !fR || !thL || !thR) return null;
  const fz = Math.sign(P(head).z - P(hip).z) || 1 /* +1 : la tête est du côté des z positifs */, J = {};
  /* une articulation = un os qui tourne autour de l'axe X (latéral) ou Y (vertical) du Rex, à partir de sa pose debout · sens + : cuisse, genou et bras = le bas part vers l'arrière · cheville = l'orteil monte · dos, cou et tête = la tête monte */
  const mk = (nm, ax, sg) => { const b = B(nm); if (!b || !b.parent) return null; b.parent.getWorldQuaternion(pq); return { b, r: b.quaternion.clone(), a: AX[ax].clone().applyQuaternion(gq).applyQuaternion(pq.invert()).normalize(), sg, o: 0 }; };
  const set = (j, ang, add) => { if (!j) return; q.setFromAxisAngle(j.a, (ang + j.o) * j.sg); if (add) j.b.quaternion.premultiply(q); else j.b.quaternion.copy(q).multiply(j.r); };
  ["L", "R"].forEach(S => { J[S + "t"] = mk(S + "_Thigh", "x", fz); J[S + "c"] = mk(S + "_Calf", "x", fz); J[S + "f"] = mk(S + "_Foot", "x", -fz); J[S + "a"] = mk(S + "_Upperarm", "x", fz); });
  J.w = mk("Waist", "y", 1); J.s1 = mk("Spine01", "x", -fz); J.s2 = mk("Spine02", "x", -fz); J.n1 = mk("NeckTwist01", "x", -fz); J.n1y = mk("NeckTwist01", "y", 1); J.n2 = mk("NeckTwist02", "x", -fz); J.h = mk("Head", "x", -fz); J.hy = mk("Head", "y", 1); if (!J.Lt || !J.Rt || !J.Lc || !J.Rc) return null;
  /* chaque os de pied garde sa hauteur de repos au-dessus de la semelle */
  const yT = Math.min(P(tL).y, P(tR).y), yF = Math.min(P(fL).y, P(fR).y), oT = sole == null ? 0.3 : clamp((yT - sole) * SC, 0.1, 6), oF = oT + Math.max(0, (yF - yT) * SC), TOE = [[fL, oF], [tL, oT], [fR, oF], [tR, oT]];
  /* la maquette est sculptée en plein pas (un pied devant, l'autre derrière) : chaque cuisse est ramenée à la moyenne des deux, la cheville garde le pied à plat */
  { const dz = [[thL, fL], [thR, fR]].map(([t, f]) => { const a = P(t), b = P(f); return [(b.z - a.z) * fz, Math.max(0.01, a.y - b.y)]; }), m = (dz[0][0] + dz[1][0]) / 2; ["L", "R"].forEach((S, k) => { const b = Math.atan2(dz[k][0] - m, dz[k][1]); J[S + "t"].o = b; if (J[S + "f"]) J[S + "f"].o = b; }); }
  const LEG = Math.max(1, ((P(thL).y + P(thR).y) / 2 - (sole == null ? yT : sole)) * SC) /* hauteur de la patte, en mètres */, TW = clamp(1.35 * Math.sqrt(LEG), 2.5, 9) /* durée d'un cycle de marche lente : plus l'animal est grand, plus il est lent */, TAU = Math.PI * 2, look = Math.random() * 9; let ph = Math.PI / 2, amp = 0;
  const R = { LEG, TW, fz, J, sole: [oT, oF], get ph() { return ph; }, get amp() { return amp; }, update(d, dt, vit, roar) { const now = performance.now() / 1000, go = vit > 0.15;
      /* cadence lente et lourde à la marche, plus vive en poursuite · l'amplitude des cuisses donne exactement la foulée qui correspond à la vitesse, le pied d'appui ne glisse pas */
      const T = clamp(TW * (1 - 0.035 * vit), 0.4 * TW, TW), A0 = go ? Math.asin(Math.min(0.6, vit * T / (4 * LEG))) : Math.min(amp, 0.1); amp += (A0 - amp) * Math.min(1, dt * (go ? 2.2 : 0.6)); let strike = 0; const p0 = ph;
      if (go) ph += Math.min(TAU * dt / (0.3 * TW), TAU * vit * dt / (4 * LEG * Math.sin(Math.max(amp, 0.03)))); else ph = Math.min(ph < Math.PI * 0.5 ? Math.PI * 0.5 : ph < Math.PI * 1.5 ? Math.PI * 1.5 : Math.PI * 2.5, ph + TAU * dt / (0.55 * TW)); /* à l'arrêt, il finit de poser le pied levé puis garde la pose */
      if ((p0 < Math.PI * 1.5 && ph >= Math.PI * 1.5) || (p0 < Math.PI * 0.5 && ph >= Math.PI * 0.5)) strike = 1; /* un pied vient de se poser */ if (ph >= TAU) ph -= TAU;
      const e = roar >= 0 ? Math.pow(Math.sin(Math.PI * clamp(roar, 0, 1)), 0.6) : 0, dip = roar >= 0 && roar < 0.14 ? Math.sin(Math.PI * roar / 0.14) : 0, sL = Math.sin(ph), br = Math.sin(now * 1.25), lk = Math.sin(now * 0.31 + look) * (1 - e);
      [["L", ph], ["R", ph + Math.PI]].forEach(([S, f]) => { const th = amp * Math.sin(f), up = Math.pow(Math.max(0, -Math.cos(f)), 1.15) * Math.min(1, amp / 0.03) * (0.25 + 0.75 * amp) /* patte levée au retour : la cuisse avance, le genou plie */;
        set(J[S + "t"], th - up); set(J[S + "c"], 1.8 * up); set(J[S + "f"], 0.8 * th + 0.6 * up); set(J[S + "a"], -0.5 * th); });
      set(J.w, 0.3 * amp * sL); set(J.s1, 0.012 * br - 0.05 * dip); set(J.s2, 0.1 * amp * Math.sin(2 * ph) + 0.1 * e - 0.06 * dip);
      set(J.n1, 0.03 * Math.sin(2 * ph + 0.6) * Math.min(1, amp / 0.1) + 0.26 * e - 0.1 * dip); set(J.n1y, -0.18 * amp * sL + 0.1 * lk, true); set(J.n2, 0.18 * e); set(J.h, 0.28 * e - 0.08 * dip + 0.015 * br); set(J.hy, 0.14 * lk + 0.07 * e * Math.sin(now * 24), true);
      /* le pied d'appui posé sur le sol, mesuré sous chaque pied · le corps ne tombe ni ne remonte d'un coup (9 m/s en descente, 12 m/s en montée, 0,5 m d'écart au plus) */
      g.updateMatrixWorld(true); const gy = g.position.y + 0.15; let need = -1e9; for (const [b, off] of TOE) { const m = b.matrixWorld.elements; need = Math.max(need, gy + clamp(GH(m[12], m[14]) - gy, -1.5, 1.5) + off - m[13]); } if (need > -1e8) { if (dt > 0) need = need < 0 ? Math.max(need, -9 * dt) : Math.min(need, Math.max(12 * dt, need - 0.5)); mi.position.y += need / SC; } return strike; } };
  R.update(null, 0, 0, -1); return R; }

function rex4Step(d, dt) { /* appelé une fois par pas de calcul, par l'enclos ou par la mission */ const p = d.g.position, now = performance.now() / 1000; let dist = 0; if (d.r4x != null) { dist = Math.hypot(p.x - d.r4x, p.z - d.r4z); if (dist > 25) dist = 0; /* téléportation (départ et fin de mission) */ } d.r4x = p.x; d.r4z = p.z; d.stp = -9; /* les pas sonores suivent les pieds, plus le minuteur */
  if (camera.position.distanceToSquared(p) > 360000) return; /* à plus de 600 m, la pose ne se calcule pas */
  d.r4v = (d.r4v || 0) + ((dt > 0 ? Math.min(22, dist / dt) : 0) - (d.r4v || 0)) * Math.min(1, dt * 5);
  const hit = d.pw.update(d, dt, d.r4v, d.roarU && d.roarU > now ? 1 - (d.roarU - now) / 4.6 : -1); if (hit && G.mode === "play") try { giantStep(Math.hypot(camera.position.x - p.x, camera.position.z - p.z), true); } catch (e) {} }
'''

# 1. le squelette animé par le jeu, posé juste avant spawnRex
rep('function spawnRex() { /* V310.18', RIG + 'function spawnRex() { /* V310.18')
# 3. le Rex Tripo animé par le jeu
rep('let pw = null, yt = null; if (key === "trex" && !T4) try { pw = rexWalk(mi); yt = rexGroundTable(g, mi, pw); } catch (e) { console.warn("rex marche", e); pw = null; yt = null; }',
    'let pw = null, yt = null; if (key === "trex" && !T4) try { pw = rexWalk(mi); yt = rexGroundTable(g, mi, pw); } catch (e) { console.warn("rex marche", e); pw = null; yt = null; } if (T4 && REXFIX) try { pw = rex4Rig(mi, g); } catch (e) { console.warn("rex4 marche", e); pw = null; } /* V310.323 */')
rep('REX.d = { g, cx, cz, r: REX.R * 0.36, a: 0.6, s: 0.045, ci: -1, lw, sp: "trex", rex: true, callT: 4, key, mi, pw, yt, ph: 0 }; JUNGLE.dinos.push(REX.d); if (key === "trex4") { const d4 = REX.d;',
    'const r4 = !!(T4 && pw); /* V310.323 : un vrai pas demande une vraie vitesse (2,6 m/s sur un cercle de 22 m, avant 0,9 m/s sur 19 m : il pivotait sur place) */ REX.d = { g, cx, cz, r: REX.R * (r4 ? 0.4 : 0.36), a: 0.6, s: r4 ? 0.12 : 0.045, ci: -1, lw, sp: "trex", rex: true, callT: 4, key, mi, pw, yt, ph: 0, r4 }; JUNGLE.dinos.push(REX.d); if (key === "trex4" && !r4) { const d4 = REX.d;')
# 4. un seul point d'entrée pour le pas
rep('function rexStep(d, dt) { d.ph = (d.ph + dt * 2.4) % (Math.PI * 2);',
    'function rexStep(d, dt) { if (d.r4) return rex4Step(d, dt); /* V310.323 */ d.ph = (d.ph + dt * 2.4) % (Math.PI * 2);')
# 5. dans l'enclos : le rugissement est une pose du jeu, le cri part avec lui
rep('d.roarT = now; d.roarU = now + 4.6; playModelAnim(d.mi, "Roar");',
    'd.roarT = now; d.roarU = now + 4.6; if (d.r4) d.callT = 0.35; /* V310.323 : le cri part avec la tête qui se lève */ else playModelAnim(d.mi, "Roar");')
rep('{ d.roarU = 0; playModelAnim(d.mi, "Walk"); }', '{ d.roarU = 0; if (!d.r4) playModelAnim(d.mi, "Walk"); }')
# 6. « Le Rex s'échappe » : il respire à l'arrêt et rugit vraiment
rep('function rexRoar(v) { try { jungleSound("roar", v); } catch (e) {}',
    'function rexRoar(v) { try { const d = REXE.d; if (REXE.on && d && d.r4) d.roarU = performance.now() / 1000 + 4.6; } catch (e) {} /* V310.323 */ try { jungleSound("roar", v); } catch (e) {}')
rep('if (REXE.st === "camion") { REXE.idle = (REXE.idle || 0) + dt;',
    'if (REXE.st === "camion") { if (d.r4) rexStep(d, dt); /* V310.323 */ REXE.idle = (REXE.idle || 0) + dt;')
rep('if (moved) { p.y = GH(p.x, p.z) - 0.15; if (d.pw) rexStep(d, dt); d.stp = (d.stp || 0) + dt * 1.25;',
    'if (moved) { p.y = GH(p.x, p.z) - 0.15; if (d.pw && !d.r4) rexStep(d, dt); d.stp = (d.stp || 0) + dt * 1.25;')
rep('if (G.onFoot) { const me = G.me, R2 = d.g.scale.x * 4.2, dd = Math.hypot(me.x - p.x, me.z - p.z);',
    'if (d.r4) rexStep(d, dt); /* V310.323 : à l\'arrêt aussi */ if (G.onFoot) { const me = G.me, R2 = d.g.scale.x * 4.2, dd = Math.hypot(me.x - p.x, me.z - p.z);')

open(p, "w", encoding="utf-8").write(s)
print("Rex posé :", p)
