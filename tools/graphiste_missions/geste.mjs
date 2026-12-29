// Dépendances (hors dépôt) : npm i @gltf-transform/core@4 @gltf-transform/extensions@4 @gltf-transform/functions@4 meshoptimizer sharp
// Les 4 clients refaits sont dans tools/graphiste_clients/ (proposition, rien n'est remplacé dans assets/3d).
// • Graphiste · Gestes : reporte les clips d'un personnage à squelette mixamorig sur un autre personnage (poses de repos différentes),
// puis allège le maillage et les textures si demandé. Les clips sortent en rotations seules (plus la translation des hanches), à cadence fixe.
// usage : node pipe/geste.mjs source.glb cible.glb sortie.glb --clips "nom=motif[@début-fin][!][~][+][*|*D|*G][^0.3];…" [--garde "bow,greet_01"] [--fps 12] [--doigts 0] [--tris 7500] [--tex 512] [--q 80] [--couleur 1] [--compare nomCible=motifSource]
//   motif = début du nom du clip dans la source (sans tenir compte de la casse) · @2-6.5 = extrait en secondes · ! = sur place (hanches sans dérive au sol)
//   ~ = boucle sans à-coup (la fin revient en fondu sur la première pose) · ^0.3 = un saut ajouté, haut de 0.3 fois la hauteur des hanches
//   + = pieds au sol (le point le plus bas des pieds sur tout le clip revient à sa hauteur de repos) · * = doigts gardés pour ce clip même avec --doigts 0 (pouce levé, poing), *D = main droite seule, *G = main gauche seule : Seuls les doigts qui bougent prennent une piste (DOIGTS_VOIR=1 affiche leurs écarts)
//   La source peut être le fichier d'animations des passants du jeu (assets/anims.json, squelette « pelvis, spine_01… » sans maillage), avec --json assets/anims_mixamo.json pour ses clips au format de three · --liste 1 = liste les clips de la source et s'arrête
//   --source2 fichier --clips2 "…" = une deuxième source de gestes, cuite à la suite de la première (même écriture que --clips)
//   --doigts 0 = pas de piste pour les doigts : leur pose détendue est écrite dans la pose de repos (fichier bien plus léger)
//   Les positions sortent en nombres flottants, à la vraie taille : la boîte du maillage est juste (le jeu s'en sert pour régler la taille du personnage).
//   --garde = clips de la cible à garder, repassés dans le même format léger (sinon ils sont retirés) · « nom=motif[@début-fin][!][~][+] » renomme et recoupe le clip gardé (motif sans virgule)
//   --mix "nom=bas|haut;…" = geste composé : Hanches et jambes figées dans la première pose du clip « bas » (assis, par exemple), le reste du corps joue le clip « haut » et garde son orientation monde (buste penché d'un clip déjà assis). « nom=bas|haut|debout » : Pour un clip « haut » joué debout (qui tourne sur lui-même), le buste part de la pose assise du clip « bas » et n'ajoute que ses propres flexions. Un clip dont le nom commence par « _ » est un ingrédient : Il est cuit mais pas écrit dans le fichier.
//   --couche "nom=clip[|clip2[|D ou |G]];…" = le clip joué allongé sur le dos (jambes droites et immobiles, genou gauche à peine relevé ; avec clip2 : les bras, ou le seul bras droit ou gauche, le cou et la tête jouent clip2) : Corps tourné de 90° autour des hanches (visage vers le haut, tête vers −z, pieds vers +z), hanches fixes au-dessus de l'origine, point le plus bas du dos posé à y = 0 (mesuré sur le maillage en pose de liaison)
//   --couleur 1 = version légère : La texture de couleur seule (relief et brillance retirés, leur moyenne passe dans les réglages du matériau), pose de repos arrondie au millionième
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { EXTMeshoptCompression } from '@gltf-transform/extensions';
import { weld, simplify, textureCompress, prune, dedup, reorder, quantize } from '@gltf-transform/functions';
// matrices 4×4 en colonnes (comme glTF) : produit et inverse
const mat4 = { create: () => new Float32Array(16),
  multiply: (o, a, b) => { const r = new Float64Array(16); for (let c = 0; c < 4; c++) for (let l = 0; l < 4; l++) { let v = 0; for (let k = 0; k < 4; k++) v += a[k * 4 + l] * b[c * 4 + k]; r[c * 4 + l] = v; } for (let i = 0; i < 16; i++) o[i] = r[i]; return o; },
  invert: (o, m) => { const a = Array.from(m), inv = new Float64Array(16);
    inv[0] = a[5] * a[10] * a[15] - a[5] * a[11] * a[14] - a[9] * a[6] * a[15] + a[9] * a[7] * a[14] + a[13] * a[6] * a[11] - a[13] * a[7] * a[10]; inv[4] = -a[4] * a[10] * a[15] + a[4] * a[11] * a[14] + a[8] * a[6] * a[15] - a[8] * a[7] * a[14] - a[12] * a[6] * a[11] + a[12] * a[7] * a[10];
    inv[8] = a[4] * a[9] * a[15] - a[4] * a[11] * a[13] - a[8] * a[5] * a[15] + a[8] * a[7] * a[13] + a[12] * a[5] * a[11] - a[12] * a[7] * a[9]; inv[12] = -a[4] * a[9] * a[14] + a[4] * a[10] * a[13] + a[8] * a[5] * a[14] - a[8] * a[6] * a[13] - a[12] * a[5] * a[10] + a[12] * a[6] * a[9];
    inv[1] = -a[1] * a[10] * a[15] + a[1] * a[11] * a[14] + a[9] * a[2] * a[15] - a[9] * a[3] * a[14] - a[13] * a[2] * a[11] + a[13] * a[3] * a[10]; inv[5] = a[0] * a[10] * a[15] - a[0] * a[11] * a[14] - a[8] * a[2] * a[15] + a[8] * a[3] * a[14] + a[12] * a[2] * a[11] - a[12] * a[3] * a[10];
    inv[9] = -a[0] * a[9] * a[15] + a[0] * a[11] * a[13] + a[8] * a[1] * a[15] - a[8] * a[3] * a[13] - a[12] * a[1] * a[11] + a[12] * a[3] * a[9]; inv[13] = a[0] * a[9] * a[14] - a[0] * a[10] * a[13] - a[8] * a[1] * a[14] + a[8] * a[2] * a[13] + a[12] * a[1] * a[10] - a[12] * a[2] * a[9];
    inv[2] = a[1] * a[6] * a[15] - a[1] * a[7] * a[14] - a[5] * a[2] * a[15] + a[5] * a[3] * a[14] + a[13] * a[2] * a[7] - a[13] * a[3] * a[6]; inv[6] = -a[0] * a[6] * a[15] + a[0] * a[7] * a[14] + a[4] * a[2] * a[15] - a[4] * a[3] * a[14] - a[12] * a[2] * a[7] + a[12] * a[3] * a[6];
    inv[10] = a[0] * a[5] * a[15] - a[0] * a[7] * a[13] - a[4] * a[1] * a[15] + a[4] * a[3] * a[13] + a[12] * a[1] * a[7] - a[12] * a[3] * a[5]; inv[14] = -a[0] * a[5] * a[14] + a[0] * a[6] * a[13] + a[4] * a[1] * a[14] - a[4] * a[2] * a[13] - a[12] * a[1] * a[6] + a[12] * a[2] * a[5];
    inv[3] = -a[1] * a[6] * a[11] + a[1] * a[7] * a[10] + a[5] * a[2] * a[11] - a[5] * a[3] * a[10] - a[9] * a[2] * a[7] + a[9] * a[3] * a[6]; inv[7] = a[0] * a[6] * a[11] - a[0] * a[7] * a[10] - a[4] * a[2] * a[11] + a[4] * a[3] * a[10] + a[8] * a[2] * a[7] - a[8] * a[3] * a[6];
    inv[11] = -a[0] * a[5] * a[11] + a[0] * a[7] * a[9] + a[4] * a[1] * a[11] - a[4] * a[3] * a[9] - a[8] * a[1] * a[7] + a[8] * a[3] * a[5]; inv[15] = a[0] * a[5] * a[10] - a[0] * a[6] * a[9] - a[4] * a[1] * a[10] + a[4] * a[2] * a[9] + a[8] * a[1] * a[6] - a[8] * a[2] * a[5];
    const det = a[0] * inv[0] + a[1] * inv[4] + a[2] * inv[8] + a[3] * inv[12]; if (!det) throw new Error('matrice non inversible'); for (let i = 0; i < 16; i++) o[i] = inv[i] / det; return o; } };
import { MeshoptDecoder, MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
import sharp from 'sharp';
import fs from 'fs';

const args = process.argv.slice(2), [srcP, tgtP, outP] = args;
const opt = { clips: '', garde: '', fps: 12, tris: 0, tex: 0, q: 80, compare: '', doigts: 1, err: 0.02, fondu: 0.3, couleur: 0, json: '', liste: 0, source2: '', clips2: '', mix: '', couche: '', os: 0 };
for (let i = 3; i < args.length; i += 2) { const k = args[i].replace(/^--/, ''); opt[k] = args[i + 1] !== '' && !isNaN(+args[i + 1]) ? +args[i + 1] : args[i + 1]; }
await MeshoptDecoder.ready; await MeshoptEncoder.ready; await MeshoptSimplifier.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });

// --- quaternions [x, y, z, w] ---
const qmul = (a, b) => [a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1], a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0], a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3], a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]];
const qinv = q => [-q[0], -q[1], -q[2], q[3]];
const qnorm = q => { const l = Math.hypot(q[0], q[1], q[2], q[3]) || 1; return [q[0] / l, q[1] / l, q[2] / l, q[3] / l]; };
const qrot = (q, v) => { const [x, y, z, w] = q, ix = w * v[0] + y * v[2] - z * v[1], iy = w * v[1] + z * v[0] - x * v[2], iz = w * v[2] + x * v[1] - y * v[0], iw = -x * v[0] - y * v[1] - z * v[2]; return [ix * w + iw * -x + iy * -z - iz * -y, iy * w + iw * -y + iz * -x - ix * -z, iz * w + iw * -z + ix * -y - iy * -x]; };
const vnorm = v => { const l = Math.hypot(v[0], v[1], v[2]); return l > 1e-9 ? [v[0] / l, v[1] / l, v[2] / l] : null; };
const qarc = (u, v) => { const d = u[0] * v[0] + u[1] * v[1] + u[2] * v[2]; if (d > 0.999999) return [0, 0, 0, 1];
  if (d < -0.999999) { let a = Math.abs(u[0]) < 0.9 ? [1, 0, 0] : [0, 1, 0]; const c = vnorm([u[1] * a[2] - u[2] * a[1], u[2] * a[0] - u[0] * a[2], u[0] * a[1] - u[1] * a[0]]); return [c[0], c[1], c[2], 0]; }
  return qnorm([u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0], 1 + d]); };
const qslerp = (a, b, t) => { let d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3], s = 1; if (d < 0) { d = -d; s = -1; } let ka, kb; if (d > 0.9995) { ka = 1 - t; kb = t; } else { const th = Math.acos(d), sn = Math.sin(th); ka = Math.sin((1 - t) * th) / sn; kb = Math.sin(t * th) / sn; } kb *= s; return qnorm([a[0] * ka + b[0] * kb, a[1] * ka + b[1] * kb, a[2] * ka + b[2] * kb, a[3] * ka + b[3] * kb]); };
const qang = (a, b) => { const d = Math.abs(a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]); return 2 * Math.acos(Math.min(1, d)) * 180 / Math.PI; };

// --- squelette : os, parents, pose de repos (locale et monde) ---
// noms du squelette des passants du jeu (assets/anims.json, mannequin « pelvis, spine_01, upperarm_l… ») traduits vers les noms mixamorig
const UE = { root: 'Root', pelvis: 'Hips', spine_01: 'Spine', spine_02: 'Spine1', spine_03: 'Spine2', neck_01: 'Neck', Head: 'Head' };
for (const [c, L] of [['l', 'Left'], ['r', 'Right']]) { Object.assign(UE, { ['clavicle_' + c]: L + 'Shoulder', ['upperarm_' + c]: L + 'Arm', ['lowerarm_' + c]: L + 'ForeArm', ['hand_' + c]: L + 'Hand', ['thigh_' + c]: L + 'UpLeg', ['calf_' + c]: L + 'Leg', ['foot_' + c]: L + 'Foot', ['ball_' + c]: L + 'ToeBase' });
  for (const [f, F] of [['thumb', 'Thumb'], ['index', 'Index'], ['middle', 'Middle'], ['ring', 'Ring'], ['pinky', 'Pinky']]) for (let k = 1; k <= 4; k++) UE[`${f}_0${k}${k === 4 ? '_leaf' : ''}_${c}`] = `${L}Hand${F}${k}`; }
function skel(doc) {
  const sk = doc.getRoot().listSkins()[0], ue = !sk || sk.listJoints().some(j => j.getName() === 'pelvis');
  const js = sk ? sk.listJoints() : doc.getRoot().listNodes().filter(n => UE[n.getName()] !== undefined); if (!js.length) throw new Error('pas de squelette');
  const idx = new Map(js.map((j, i) => [j, i])), name = js.map(j => j.getName()), short = name.map(n => ue && UE[n] !== undefined ? UE[n] : n.replace(/^mixamorig:?/, ''));
  const par = js.map(j => { const p = j.getParentNode(); return p && idx.has(p) ? idx.get(p) : -1; });
  const kids = js.map(() => []); par.forEach((p, i) => { if (p >= 0) kids[p].push(i); });
  const order = []; const walk = i => { order.push(i); kids[i].forEach(walk); }; par.forEach((p, i) => { if (p < 0) walk(i); });
  const rl = js.map(j => qnorm(Array.from(j.getRotation()))), tl = js.map(j => Array.from(j.getTranslation())), rw = js.map(j => qnorm(Array.from(j.getWorldRotation()))), pw = js.map(j => Array.from(j.getWorldTranslation()));
  const rootW = js.map((j, i) => { if (par[i] >= 0) return null; const p = j.getParentNode(); return p ? qnorm(Array.from(p.getWorldRotation())) : [0, 0, 0, 1]; });
  // enfant principal : celui qui donne la direction de l'os
  const main = js.map((j, i) => { const k = kids[i]; if (!k.length) return -1; if (k.length === 1) return k[0]; const want = /Hips$/.test(short[i]) ? /^Spine$/ : /Spine2$/.test(short[i]) ? /^Neck$/ : /Hand$/.test(short[i]) ? /HandMiddle1$/ : null; const f = want ? k.find(c => want.test(short[c])) : undefined; return f === undefined ? -1 : f; });
  const dir = js.map((j, i) => main[i] < 0 ? null : vnorm([pw[main[i]][0] - pw[i][0], pw[main[i]][1] - pw[i][1], pw[main[i]][2] - pw[i][2]]));
  const hips = short.findIndex(n => n === 'Hips'), minY = Math.min(...pw.map(p => p[1])), hipH = hips >= 0 ? pw[hips][1] - minY : 1;
  return { doc, js, idx, name, short, par, kids, order, rl, tl, rw, pw, rootW, main, dir, hips, hipH, byName: new Map(short.map((n, i) => [n, i])), aw: js.map(() => [0, 0, 0, 1]) };
}
function tracks(anim, S) { const tr = S.js.map(() => ({})); let dur = 0;
  for (const ch of anim.listChannels()) { const i = S.idx.get(ch.getTargetNode()); if (i === undefined) continue; const sm = ch.getSampler(), p = ch.getTargetPath(), inp = sm.getInput(), o = sm.getOutput(), n = inp.getCount(), t = new Float32Array(n), w = p === 'rotation' ? 4 : 3, v = new Float32Array(n * w), e = [];
    if (p !== 'rotation' && p !== 'translation') continue; const step = sm.getInterpolation() === 'STEP'; if (sm.getInterpolation() === 'CUBICSPLINE') throw new Error('interpolation CUBICSPLINE non gérée : ' + anim.getName());
    for (let k = 0; k < n; k++) { t[k] = inp.getScalar(k); o.getElement(k, e); for (let c = 0; c < w; c++) v[k * w + c] = e[c]; } dur = Math.max(dur, t[n - 1]); tr[i][p] = { t, v, w, step }; }
  return { tr, dur }; }
function sample(tk, time) { const { t, v, w } = tk, n = t.length; let a = 0, b = n - 1; if (time <= t[0]) b = 0; else if (time >= t[n - 1]) a = n - 1; else { while (b - a > 1) { const m = (a + b) >> 1; if (t[m] <= time) a = m; else b = m; } }
  if (b <= a) { const k = time <= t[0] ? 0 : n - 1; return Array.from(v.subarray(k * w, k * w + w)); }
  const f = tk.step ? 0 : (time - t[a]) / (t[b] - t[a] || 1), A = v.subarray(a * w, a * w + w), B = v.subarray(b * w, b * w + w); return w === 4 ? qslerp(A, B, f) : [A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f, A[2] + (B[2] - A[2]) * f]; }

// --- report d'un clip de S (source) sur T (cible) ---
function corr(S, T) { const C = T.js.map(() => [0, 0, 0, 1]); for (const i of T.order) { const si = S.byName.get(T.short[i]); if (si === undefined || !T.dir[i] || !S.dir[si]) { C[i] = T.par[i] >= 0 ? C[T.par[i]] : [0, 0, 0, 1]; continue; } C[i] = S === T ? [0, 0, 0, 1] : qarc(T.dir[i], S.dir[si]); } return C; }
function bake(S, T, C, tk, t0, t1, fps, inPlace, loop = false, hop = 0, sol = false) {
  const sPW = S.hips < 0 ? [0, 0, 0, 1] : S.par[S.hips] >= 0 ? S.rw[S.par[S.hips]] : S.rootW[S.hips], tPW = T.hips < 0 ? [0, 0, 0, 1] : T.par[T.hips] >= 0 ? T.rw[T.par[T.hips]] : T.rootW[T.hips];
  const n = Math.max(2, Math.round((t1 - t0) * fps) + 1), times = new Float32Array(n), rot = T.js.map(() => new Float32Array(n * 4)), pos = new Float32Array(n * 3), k0 = T.hipH / (S.hipH || 1), sh = S.hips, th = T.hips, aw = S.js.map(() => [0, 0, 0, 1]), bw = T.js.map(() => [0, 0, 0, 1]); let p0 = null;
  for (let k = 0; k < n; k++) { const t = t0 + (t1 - t0) * k / (n - 1); times[k] = (t1 - t0) * k / (n - 1);
    for (const i of S.order) { const L = tk[i].rotation ? sample(tk[i].rotation, t) : S.rl[i]; aw[i] = qnorm(S.par[i] < 0 ? qmul(S.rootW[i], L) : qmul(aw[S.par[i]], L)); }
    for (const i of T.order) { const si = S.byName.get(T.short[i]), pw = T.par[i] < 0 ? T.rootW[i] : bw[T.par[i]]; const A = si === undefined ? qmul(pw, T.rl[i]) : qmul(qmul(qmul(aw[si], qinv(S.rw[si])), C[i]), T.rw[i]); bw[i] = qnorm(A);
      let L = qnorm(qmul(qinv(pw), bw[i])); if (k) { const o = rot[i], j = (k - 1) * 4; if (o[j] * L[0] + o[j + 1] * L[1] + o[j + 2] * L[2] + o[j + 3] * L[3] < 0) L = [-L[0], -L[1], -L[2], -L[3]]; } rot[i].set(L, k * 4); }
    if (sh >= 0 && th >= 0) { const ps = tk[sh].translation ? sample(tk[sh].translation, t) : S.tl[sh], dw = qrot(sPW, [ps[0] - S.tl[sh][0], ps[1] - S.tl[sh][1], ps[2] - S.tl[sh][2]]); if (!p0) p0 = dw;
      const lt = qrot(qinv(tPW), [inPlace ? 0 : (dw[0] - p0[0]) * k0, dw[1] * k0, inPlace ? 0 : (dw[2] - p0[2]) * k0]); pos[k * 3] = T.tl[th][0] + lt[0]; pos[k * 3 + 1] = T.tl[th][1] + lt[1]; pos[k * 3 + 2] = T.tl[th][2] + lt[2]; } }
  if (sol && th >= 0 && T.par[th] < 0) {   /* pieds au sol : le point le plus bas des pieds sur tout le clip revient à sa hauteur de repos (décalage constant, les sauts restent des sauts) */
    const up = qrot(qinv(T.rootW[th]), [0, 1, 0]), feet = T.short.map((n, i) => /(Foot|ToeBase|Toe_End)$/.test(n) ? i : -1).filter(i => i >= 0), P = T.js.map(() => [0, 0, 0]), R = T.js.map(() => [0, 0, 0, 1]);
    const low = (rotOf, hip) => { for (const i of T.order) { const L = rotOf(i), tl = i === th ? hip : T.tl[i]; if (T.par[i] < 0) { R[i] = L; P[i] = tl; } else { const pr = T.par[i], v = qrot(R[pr], tl); R[i] = qnorm(qmul(R[pr], L)); P[i] = [P[pr][0] + v[0], P[pr][1] + v[1], P[pr][2] + v[2]]; } } let m = Infinity; for (const i of feet) m = Math.min(m, P[i][0] * up[0] + P[i][1] * up[1] + P[i][2] * up[2]); return m; };
    if (feet.length) { const h0 = low(i => T.rl[i], T.tl[th]); let hm = Infinity; for (let k = 0; k < n; k++) hm = Math.min(hm, low(i => Array.from(rot[i].subarray(k * 4, k * 4 + 4)), [pos[k * 3], pos[k * 3 + 1], pos[k * 3 + 2]])); const dz = h0 - hm; for (let k = 0; k < n; k++) for (let c = 0; c < 3; c++) pos[k * 3 + c] += up[c] * dz; } }
  if (hop > 0) for (let k = 0; k < n; k++) { const u = k / (n - 1); pos[k * 3 + 1] += hop * T.hipH * 4 * u * (1 - u); }
  if (loop) { const nb = Math.max(1, Math.min(n - 2, Math.round(opt.fondu * fps))); for (let k = n - nb; k < n; k++) { const w = (k - (n - 1 - nb)) / nb; for (const r of rot) { const q = qslerp(r.subarray(k * 4, k * 4 + 4), r.subarray(0, 4), w), j = (k - 1) * 4; if (r[j] * q[0] + r[j + 1] * q[1] + r[j + 2] * q[2] + r[j + 3] * q[3] < 0) { q[0] = -q[0]; q[1] = -q[1]; q[2] = -q[2]; q[3] = -q[3]; } r.set(q, k * 4); } for (let c = 0; c < 3; c++) pos[k * 3 + c] += (pos[c] - pos[k * 3 + c]) * w; } }
  return { n, times, rot, pos, dur: t1 - t0 }; }
let UTIL = null;   /* os utiles de la cible : ceux qui portent des sommets, et leurs ancêtres */
function addClip(doc, T, name, B, fing) { const buf = doc.getRoot().listBuffers()[0], an = doc.createAnimation(name), tA = doc.createAccessor(name + '_t').setType('SCALAR').setArray(B.times).setBuffer(buf), t2 = doc.createAccessor(name + '_t2').setType('SCALAR').setArray(new Float32Array([0, B.dur])).setBuffer(buf); let fixes = 0, used2 = false;
  const put = (node, path, arr, w) => { let flat = true; for (let k = 1; k < B.n && flat; k++) for (let c = 0; c < w; c++) if (Math.abs(arr[k * w + c] - arr[c]) > (w === 4 ? 0.0015 : 0.0004)) { flat = false; break; }
    let inp = tA, out = arr; if (flat) { fixes++; used2 = true; inp = t2; out = new Float32Array(w * 2); out.set(arr.subarray(0, w), 0); out.set(arr.subarray(0, w), w); }
    const o = doc.createAccessor().setType(w === 4 ? 'VEC4' : 'VEC3').setArray(out).setBuffer(buf), s = doc.createAnimationSampler().setInput(inp).setOutput(o).setInterpolation('LINEAR'), c = doc.createAnimationChannel().setTargetNode(node).setTargetPath(path).setSampler(s); an.addSampler(s).addChannel(c); };
  T.js.forEach((j, i) => { if (UTIL && !UTIL.has(j)) return;   /* os de bout (sans poids de peau ni descendant qui en a) : Sa piste ne déplace aucun sommet */
    if (!opt.doigts && /Hand(Thumb|Index|Middle|Ring|Pinky)/.test(T.short[i])) { if (!fing || !T.short[i].includes(fing.main)) return;   /* clip marqué * (les deux mains), *D (main droite) ou *G (main gauche) : Un doigt garde sa piste s'il bouge de plus de 8° dans le clip, ou s'il reste à plus de 25° de la pose détendue (poing tenu) */
      const r0 = fing.ref[i], r = B.rot[i], ang = (k, q) => 2 * Math.acos(Math.min(1, Math.abs(r[k * 4] * q[0] + r[k * 4 + 1] * q[1] + r[k * 4 + 2] * q[2] + r[k * 4 + 3] * q[3]))) * 180 / Math.PI, q0 = r.subarray(0, 4); let mv = 0, ec = 0; for (let k = 0; k < B.n; k++) { mv = Math.max(mv, ang(k, q0)); ec = Math.max(ec, ang(k, r0)); } if (process.env.DOIGTS_VOIR) console.error(name, T.short[i], mv.toFixed(0), ec.toFixed(0)); if (mv < 8 && ec < 25) return; }
    put(j, 'rotation', B.rot[i], 4); }); if (T.hips >= 0) put(T.js[T.hips], 'translation', B.pos, 3); if (!used2) t2.dispose(); return fixes; }

const sdoc = await io.read(srcP), tdoc = srcP === tgtP ? sdoc : await io.read(tgtP), S = skel(sdoc), T = sdoc === tdoc ? S : skel(tdoc), C = corr(S, T);
const manque = T.short.filter(n => !S.byName.has(n)); if (manque.length) console.error('os absents de la source :', manque.join(' '));
// clips d'une source : animations du fichier, plus (pour le squelette des passants du jeu) les clips au format de three de --json : pistes « os.quaternion » et « pelvis.position »
function clipsDe(doc, S) { const An = doc.getRoot().listAnimations().map(a => ({ a, name: a.getName(), ...tracks(a, S) }));
  if (opt.json && S.name.includes('pelvis')) { const J = JSON.parse(fs.readFileSync(opt.json, 'utf8')), byN = new Map(S.name.map((n, i) => [n, i]));
    for (const [nm, cj] of Object.entries(J)) { const tr = S.js.map(() => ({})); let dur = cj.duration > 0 ? cj.duration : 0; for (const t of cj.tracks || []) { const m = /^(.*)\.(quaternion|position)$/.exec(t.name), i = m ? byN.get(m[1]) : undefined; if (i === undefined) continue; const w = m[2] === 'quaternion' ? 4 : 3; tr[i][w === 4 ? 'rotation' : 'translation'] = { t: Float32Array.from(t.times), v: Float32Array.from(t.values), w, step: false }; dur = Math.max(dur, t.times[t.times.length - 1]); } An.push({ a: null, name: nm, tr, dur }); } }
  return An; }
const sAn = clipsDe(sdoc, S);
const tAn = sdoc === tdoc ? sAn : tdoc.getRoot().listAnimations().map(a => ({ a, name: a.getName(), ...tracks(a, T) }));
if (opt.liste) { console.log(sAn.map(x => x.name + ' ' + x.dur.toFixed(2) + ' s').join('\n')); process.exit(0); }
const find = (L, m) => L.find(x => x.name.toLowerCase() === m.toLowerCase()) || L.find(x => x.name.toLowerCase().startsWith(m.toLowerCase()));
const out = [], rep = { cible: tgtP.split('/').pop(), os: T.js.length, hanches: +(T.hipH / S.hipH).toFixed(3) };

// --- contrôle : mon report face au report fait par l'outil d'origine sur la cible (même préréglage) ---
if (opt.compare) { const [tn, sn] = String(opt.compare).split('='), ta = find(tAn, tn), sa = find(sAn, sn || tn);
  if (ta && sa) { const d = Math.min(ta.dur, sa.dur), B1 = bake(S, T, C, sa.tr, 0, d, 15, false), CT = corr(T, T), B2 = bake(T, T, CT, ta.tr, 0, d, 15, false); const err = T.js.map(() => 0), wA = T.js.map(() => [0, 0, 0, 1]), wB = T.js.map(() => [0, 0, 0, 1]); let dmax = 0, dsum = 0, dn = 0;
    for (let k = 0; k < B1.n; k++) { for (const i of T.order) { const pA = T.par[i] < 0 ? T.rootW[i] : wA[T.par[i]], pB = T.par[i] < 0 ? T.rootW[i] : wB[T.par[i]]; wA[i] = qnorm(qmul(pA, Array.from(B1.rot[i].subarray(k * 4, k * 4 + 4)))); wB[i] = qnorm(qmul(pB, Array.from(B2.rot[i].subarray(k * 4, k * 4 + 4))));
        if (T.dir[i]) { const l = qrot(qinv(T.rw[i]), T.dir[i]), a = qrot(wA[i], l), b = qrot(wB[i], l), an = Math.acos(Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2]))) * 180 / Math.PI; err[i] += an / B1.n; if (!/Hand(Thumb|Index|Middle|Ring|Pinky)|Toe/.test(T.short[i])) { dmax = Math.max(dmax, an); dsum += an; dn++; } } } }
    rep.compare = { clip: ta.name, moyenne: +(dsum / dn).toFixed(1), max: +dmax.toFixed(1), os: Object.fromEntries(['Hips', 'Spine2', 'Head', 'LeftArm', 'LeftForeArm', 'LeftHand', 'RightArm', 'RightForeArm', 'RightHand', 'LeftUpLeg', 'LeftLeg', 'RightUpLeg', 'RightLeg'].map(n => [n, +(err[T.byName.get(n)] || 0).toFixed(1)])) }; }
  else rep.compare = 'clip introuvable'; }

// --- clips demandés ---
const lire = txt => String(txt || '').split(';').map(s => s.trim()).filter(Boolean).map(s => { const m = s.match(/^([^=]+)=([^@!~^+*]+)(?:@([\d.]+)-([\d.]+))?([!~+]*(?:\*[DG]?)?[!~+]*)(?:\^([\d.]+))?$/); if (!m) throw new Error('clip mal écrit : ' + s); return { name: m[1].trim(), pat: m[2].trim(), a: m[3] === undefined ? null : +m[3], b: m[4] === undefined ? null : +m[4], inPlace: m[5].includes('!'), loop: m[5].includes('~'), sol: m[5].includes('+'), doigts: m[5].includes('*D') ? 'Right' : m[5].includes('*G') ? 'Left' : m[5].includes('*') ? 'Hand' : '', hop: m[6] === undefined ? 0 : +m[6] }; });
const want = lire(opt.clips);
const baked = [];
const cuire = (W, An, S_, C_) => { for (const w of W) { const sa = find(An, w.pat); if (!sa) { console.error('clip absent de la source :', w.pat); continue; } const t0 = w.a === null ? 0 : w.a, t1 = w.b === null ? sa.dur : Math.min(sa.dur, w.b); baked.push({ name: w.name, doigts: w.doigts, B: bake(S_, T, C_, sa.tr, t0, t1, opt.fps, w.inPlace, w.loop, w.hop, w.sol), de: sa.name.slice(0, 40) + '@' + t0 + '-' + +t1.toFixed(2) }); } };
cuire(want, sAn, S, C);
if (opt.source2) { const d2 = await io.read(opt.source2), S2 = skel(d2); cuire(lire(opt.clips2), clipsDe(d2, S2), S2, corr(S2, T)); }   /* deuxième source de gestes (par exemple les passants du jeu), cuite à la suite de la première */
const keep = String(opt.garde || '').split(',').map(s => s.trim()).filter(Boolean), CT = corr(T, T), kept = [];
if (sdoc !== tdoc) for (const k of keep) { const w = k.includes('=') ? lire(k)[0] : { name: null, pat: k, a: null, b: null, inPlace: false, loop: false, sol: false, hop: 0, doigts: '' }, ta = find(tAn, w.pat); if (!ta) { console.error('clip à garder absent de la cible :', w.pat); continue; }   /* « nom=motif[@début-fin][!][~][+] » renomme et recoupe le clip gardé, comme pour --clips */
  const t0 = w.a === null ? 0 : w.a, t1 = w.b === null ? ta.dur : Math.min(ta.dur, w.b); kept.push({ name: w.name || ta.name, doigts: w.doigts, B: bake(T, T, CT, ta.tr, t0, t1, opt.fps, w.inPlace, w.loop, w.hop, w.sol), de: w.name ? 'cible ' + ta.name.slice(0, 30) + '@' + t0 + '-' + +t1.toFixed(2) : 'cible' }); }
const BAS = /^(Hips|(Left|Right)(UpLeg|Leg|Foot|ToeBase|Toe_End))$/;   /* geste composé : le bas du corps d'un clip, le haut d'un autre */
for (const s of String(opt.mix || '').split(';').map(x => x.trim()).filter(Boolean)) { const m = s.match(/^([^=]+)=([^|]+)\|([^|]+)(\|debout)?$/); if (!m) throw new Error('mélange mal écrit : ' + s);
  const A = [...baked, ...kept].find(x => x.name === m[2].trim()), H = [...baked, ...kept].find(x => x.name === m[3].trim());   /* un clip gardé de la cible (--garde) peut servir de bas ou de haut */ if (!A || !H) { console.error('mélange : clip absent pour', s); continue; }
  const n = H.B.n, hA = T.hips >= 0 ? Array.from(A.B.rot[T.hips].subarray(0, 4)) : [0, 0, 0, 1], rot = T.js.map((_, i) => { const r = new Float32Array(n * 4);
    if (BAS.test(T.short[i])) { for (let k = 0; k < n; k++) r.set(A.B.rot[i].subarray(0, 4), k * 4); return r; }
    if (T.hips < 0 || T.par[i] !== T.hips) return H.B.rot[i];
    if (m[4]) { const base = qmul(Array.from(A.B.rot[i].subarray(0, 4)), qinv(T.rl[i])); for (let k = 0; k < n; k++) { let q = qnorm(qmul(base, Array.from(H.B.rot[i].subarray(k * 4, k * 4 + 4)))); if (k) { const j = (k - 1) * 4; if (r[j] * q[0] + r[j + 1] * q[1] + r[j + 2] * q[2] + r[j + 3] * q[3] < 0) q = q.map(v => -v); } r.set(q, k * 4); } return r; }   /* clip « haut » joué debout : le buste part de la pose assise du clip « bas » et n'ajoute que ses propres flexions */
    /* premier os du haut (colonne) : il garde son orientation monde du clip « haut », réécrite par rapport aux hanches figées */
    for (let k = 0; k < n; k++) { let q = qnorm(qmul(qmul(qinv(hA), Array.from(H.B.rot[T.hips].subarray(k * 4, k * 4 + 4))), Array.from(H.B.rot[i].subarray(k * 4, k * 4 + 4)))); if (k) { const j = (k - 1) * 4; if (r[j] * q[0] + r[j + 1] * q[1] + r[j + 2] * q[2] + r[j + 3] * q[3] < 0) q = q.map(v => -v); } r.set(q, k * 4); } return r; }), pos = new Float32Array(n * 3); for (let k = 0; k < n; k++) pos.set(A.B.pos.subarray(0, 3), k * 3);
  baked.push({ name: m[1].trim(), doigts: H.doigts, B: { n, times: H.B.times, rot, pos, dur: H.B.dur }, de: A.name + ' | ' + H.name }); }
const JAMBE = /^(Left|Right)(UpLeg|Leg|Foot|ToeBase|Toe_End)$/;
const dosDe = () => { const sk = tdoc.getRoot().listSkins()[0], e = [], v = []; sk.getInverseBindMatrices().getElement(T.hips, e); const Q = mat4.multiply(mat4.create(), sk.listJoints()[T.hips].getWorldMatrix(), e); let mz = Infinity; for (const me of tdoc.getRoot().listMeshes()) for (const p of me.listPrimitives()) { const a = p.getAttribute('POSITION'); if (!a) continue; for (let i = 0; i < a.getCount(); i++) { a.getElement(i, v); mz = Math.min(mz, Q[2] * v[0] + Q[6] * v[1] + Q[10] * v[2] + Q[14]); } } return T.pw[T.hips][2] - mz; };   /* distance des hanches au point le plus en arrière du maillage (pose de liaison, repère monde) */
for (const s of String(opt.couche || '').split(';').map(x => x.trim()).filter(Boolean)) { const m = s.match(/^([^=]+)=([^|]+)(?:\|([^|]+))?(?:\|([DG]))?$/); if (!m) throw new Error('couché mal écrit : ' + s);   /* geste allongé sur le dos */
  const X = [...baked, ...kept].find(x => x.name === m[2].trim()), th = T.hips, Hc = m[3] ? [...baked, ...kept].find(x => x.name === m[3].trim()) : null; if (!X || th < 0 || (m[3] && !Hc)) { console.error('couché : clip absent pour', s); continue; }
  const BRAS = new RegExp('^(' + (m[4] === 'D' ? 'Right' : m[4] === 'G' ? 'Left' : 'Left|Right') + ')(Shoulder|Arm|ForeArm|Hand)|^(Neck|Head)');   /* « nom=clip|clip2[|D ou |G] » : les bras (ou un seul), le cou et la tête jouent clip2, le reste du corps reste celui de clip */
  const tPW = T.par[th] >= 0 ? T.rw[T.par[th]] : T.rootW[th], pre = qmul(qmul(qinv(tPW), [-Math.SQRT1_2, 0, 0, Math.SQRT1_2]), tPW), nX = X.B.n, n = Hc ? Hc.B.n : nX, dos = dosDe();
  const plie = (i, deg) => { const pw = T.rw[T.par[i]], h = deg * Math.PI / 360; return qnorm(qmul(qmul(qmul(qinv(pw), [Math.sin(h), 0, 0, Math.cos(h)]), pw), T.rl[i])); };   /* rotation de repos de l'os, plus une flexion autour de l'axe gauche-droite du personnage */
  const rot = T.js.map((_, i) => { if (JAMBE.test(T.short[i])) { const r = new Float32Array(n * 4), q = T.short[i] === 'LeftUpLeg' ? plie(i, -12) : T.short[i] === 'LeftLeg' ? plie(i, 24) : T.rl[i]; for (let k = 0; k < n; k++) r.set(q, k * 4); return r; }   /* jambes droites et immobiles (celles d'un clip debout passeraient sous le sol), genou gauche à peine relevé */
    if (Hc && BRAS.test(T.short[i])) return Hc.B.rot[i];
    if (i !== th && T.par[i] !== th) { if (!Hc) return X.B.rot[i]; const r = new Float32Array(n * 4); for (let k = 0; k < n; k++) r.set(X.B.rot[i].subarray((k % nX) * 4, (k % nX) * 4 + 4), k * 4); return r; }
    /* hanches au repos (bassin droit : les jambes restent posées au sol), leur mouvement dans le clip passe à la colonne, qui garde ainsi son orientation */
    const r = new Float32Array(n * 4); for (let k = 0; k < n; k++) { const j4 = (k % nX) * 4; let q = i === th ? qnorm(qmul(pre, T.rl[th])) : qnorm(qmul(qmul(qinv(T.rl[th]), Array.from(X.B.rot[th].subarray(j4, j4 + 4))), Array.from(X.B.rot[i].subarray(j4, j4 + 4)))); if (k) { const j = (k - 1) * 4; if (r[j] * q[0] + r[j + 1] * q[1] + r[j + 2] * q[2] + r[j + 3] * q[3] < 0) q = q.map(v => -v); } r.set(q, k * 4); } return r; });
  const lt = qrot(qinv(tPW), [-T.pw[th][0], dos - T.pw[th][1], -T.pw[th][2]]), pos = new Float32Array(n * 3); for (let k = 0; k < n; k++) pos.set([T.tl[th][0] + lt[0], T.tl[th][1] + lt[1], T.tl[th][2] + lt[2]], k * 3);
  baked.push({ name: m[1].trim(), doigts: (Hc || X).doigts, B: { n, times: (Hc || X).B.times, rot, pos, dur: (Hc || X).B.dur }, de: X.name + ' couché' + (Hc ? ' | ' + Hc.name : ''), dos: +dos.toFixed(3) }); }
if (outP && outP !== '-') {
  for (const a of tdoc.getRoot().listAnimations()) { for (const c of a.listChannels()) c.dispose(); for (const s of a.listSamplers()) s.dispose(); a.dispose(); }
  { const sk0 = tdoc.getRoot().listSkins()[0], js0 = sk0.listJoints(), pes = new Set(), a4 = [], b4 = []; for (const m of tdoc.getRoot().listMeshes()) for (const p of m.listPrimitives()) { const Ja = p.getAttribute('JOINTS_0'), Wa = p.getAttribute('WEIGHTS_0'); if (!Ja || !Wa) continue; for (let i = 0; i < Ja.getCount(); i++) { Ja.getElement(i, a4); Wa.getElement(i, b4); for (let c = 0; c < 4; c++) if (b4[c] > 0) pes.add(js0[a4[c]]); } }
    if (pes.size) { UTIL = new Set(); for (const n of pes) { let x = n; while (x && !UTIL.has(x)) { UTIL.add(x); x = x.getParentNode(); } } rep.osUtiles = T.js.filter(j => UTIL.has(j)).length; } }
  rep.clips = []; const det = [...kept, ...baked][0]; for (const x of [...baked, ...kept]) { if (x.name.startsWith('_')) continue;   /* les clips reportés d'abord : le premier clip du fichier est celui que le jeu joue par défaut */ const fx = addClip(tdoc, T, x.name, x.B, x.doigts && det ? { main: x.doigts, ref: det.B.rot.map(r => r.subarray(0, 4)) } : null); rep.clips.push({ nom: x.name, de: x.de, s: +x.B.dur.toFixed(2), cles: x.B.n, fixes: fx, ...(x.dos ? { dos: x.dos } : {}) }); }
  let tris0 = 0; for (const m of tdoc.getRoot().listMeshes()) for (const p of m.listPrimitives()) tris0 += (p.getIndices() ? p.getIndices().getCount() : p.getAttribute('POSITION').getCount()) / 3;
  if (opt.tris && tris0 > opt.tris * 1.05) await tdoc.transform(weld(), simplify({ simplifier: MeshoptSimplifier, ratio: opt.tris / tris0, error: opt.err, lockBorder: false }));
  if (opt.couleur) { for (const m of tdoc.getRoot().listMaterials()) { const rm = m.getMetallicRoughnessTexture(); let r = 0.85, me = 0;
      if (rm && rm.getImage()) { try {   /* moyenne lue aux sommets du maillage : Le fond vide de la texture (noir) ne compte pas */ const { data, info } = await sharp(Buffer.from(rm.getImage())).removeAlpha().raw().toBuffer({ resolveWithObject: true }); let sr = 0, sm = 0, n = 0; const uv = [];
          for (const me2 of tdoc.getRoot().listMeshes()) for (const p of me2.listPrimitives()) { if (p.getMaterial() !== m) continue; const a = p.getAttribute('TEXCOORD_0'); if (!a) continue; for (let i = 0; i < a.getCount(); i++) { a.getElement(i, uv); const x = Math.min(info.width - 1, Math.max(0, Math.floor((uv[0] - Math.floor(uv[0])) * info.width))), y = Math.min(info.height - 1, Math.max(0, Math.floor((uv[1] - Math.floor(uv[1])) * info.height))), o = (y * info.width + x) * info.channels; sr += data[o + 1]; sm += data[o + 2]; n++; } }
          if (n) { r = sr / n / 255 * m.getRoughnessFactor(); me = sm / n / 255 * m.getMetallicFactor(); } } catch (e) { console.error('rugosité moyenne non lue :', e.message); } }
      m.setMetallicRoughnessTexture(null).setNormalTexture(null).setOcclusionTexture(null).setRoughnessFactor(+Math.min(1, Math.max(0.45, r)).toFixed(2)).setMetallicFactor(+Math.min(0.5, me).toFixed(2)); }
    const r6 = v => v.map(x => Math.round(x * 1e6) / 1e6); for (const n of tdoc.getRoot().listNodes()) { n.setTranslation(r6(n.getTranslation())).setRotation(r6(n.getRotation())).setScale(r6(n.getScale())); } }
  if (opt.tex) await tdoc.transform(textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [opt.tex, opt.tex], quality: opt.q }));
  // vraie boîte : les positions quantifiées d'un maillage à squelette vivent dans un cube de −1 à 1 (l'échelle est dans les matrices de liaison) → on les remet à la vraie taille, en flottants
  if (!opt.os) { const sk = tdoc.getRoot().listSkins()[0], ibm = sk.getInverseBindMatrices(), js = sk.listJoints(), e = [], qOf = i => { ibm.getElement(i, e); return mat4.multiply(mat4.create(), js[i].getWorldMatrix(), e); }, Q = qOf(Math.max(0, T.hips)); let dev = 0; for (let i = 0; i < js.length; i++) { const q = qOf(i); for (let k = 0; k < 16; k++) dev = Math.max(dev, Math.abs(q[k] - Q[k])); }
    const ident = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1].every((v, k) => Math.abs(Q[k] - v) < 1e-5), unif = Math.abs(Q[0] - Q[5]) < 1e-4 * Math.abs(Q[0]) && Math.abs(Q[0] - Q[10]) < 1e-4 * Math.abs(Q[0]); rep.boite = { ecart: +dev.toExponential(2), echelle: +Q[0].toFixed(5), dejaVraie: ident };
    if (dev > 2e-3 || !unif) throw new Error('pose de repos différente de la pose de liaison : vraie boîte impossible (écart ' + dev + ')');
    const done = new Set(), G = 2048; let lo = Infinity, hi = -Infinity;   /* grille de 1/2048 d'unité (moins d'un millimètre à l'échelle du jeu) : les flottants se compriment presque comme des entiers */ for (const m of tdoc.getRoot().listMeshes()) for (const p of m.listPrimitives()) { const a = p.getAttribute('POSITION'); if (!a || done.has(a)) continue; done.add(a); const nV = a.getCount(), out = new Float32Array(nV * 3), v = [];
        for (let i = 0; i < nV; i++) { a.getElement(i, v); const x = v[0], y = v[1], z = v[2]; out[i * 3] = Math.round((Q[0] * x + Q[4] * y + Q[8] * z + Q[12]) * G) / G; out[i * 3 + 1] = Math.round((Q[1] * x + Q[5] * y + Q[9] * z + Q[13]) * G) / G; out[i * 3 + 2] = Math.round((Q[2] * x + Q[6] * y + Q[10] * z + Q[14]) * G) / G; lo = Math.min(lo, out[i * 3 + 1]); hi = Math.max(hi, out[i * 3 + 1]); }
        a.setArray(out).setNormalized(false); }
    if (!ident) { const Qi = mat4.invert(mat4.create(), Q), nJ = js.length, o = new Float32Array(nJ * 16); for (let i = 0; i < nJ; i++) { ibm.getElement(i, e); o.set(mat4.multiply(mat4.create(), e, Qi), i * 16); } ibm.setArray(o).setNormalized(false); }
    rep.boite.hauteur = [+lo.toFixed(3), +hi.toFixed(3)]; }
  { const all = [...kept, ...baked]; if (!opt.doigts && all.length) T.js.forEach((j, i) => { if (/Hand(Thumb|Index|Middle|Ring|Pinky)/.test(T.short[i])) j.setRotation(Array.from(all[0].B.rot[i].subarray(0, 4))); }); }   /* doigts : pose détendue du premier clip, écrite dans la pose de repos */
  await tdoc.transform(prune({ keepAttributes: false, keepLeaves: true }), dedup(), reorder({ encoder: MeshoptEncoder }), quantize({ pattern: /^(?!POSITION$)\w+$/, quantizeNormal: 10, quantizeTexcoord: 12 }));
  tdoc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER });
  let tris1 = 0; for (const m of tdoc.getRoot().listMeshes()) for (const p of m.listPrimitives()) tris1 += (p.getIndices() ? p.getIndices().getCount() : p.getAttribute('POSITION').getCount()) / 3;
  await io.write(outP, tdoc); rep.triangles = [tris0, tris1]; rep.octets = fs.statSync(outP).size; }
console.log(JSON.stringify(rep));
