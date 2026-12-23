// • Graphiste · Bébé Rex : squelette fait main (corps, cou, tête, mâchoire, 4 os de queue, 2 pattes de 3 os, 2 bras), poids de peau par capsules puis lissés, 5 gestes écrits à la main
// usage : node w7/rex_rig.mjs entrée.glb sortie.glb   (entrée = export Tripo avec son squelette automatique, qui est retiré)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import fs from 'fs';
const [src, dst] = process.argv.slice(2);
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS), doc = await io.read(src), root = doc.getRoot(), buf = root.listBuffers()[0];
const CFG = JSON.parse(process.env.REX || '{}');

// ---------- squelette (repère du modèle : +Z devant, +Y haut, +X à gauche du bébé, longueur totale 1) ----------
const J = {   // nom : [parent, position de l'articulation, bout de l'os pour les poids, rayon de la capsule]
  Hips: [null, [0, 0.21, 0.03], [[0, 0.20, -0.04], [0, 0.23, 0.10]], 0.14],
  Spine: ['Hips', [0, 0.24, 0.12], [[0, 0.24, 0.12], [0, 0.31, 0.20]], 0.12],
  Neck: ['Spine', [0, 0.31, 0.20], [[0, 0.31, 0.20], [0, 0.38, 0.24]], 0.10],
  Head: ['Neck', [0, 0.38, 0.24], [[0, 0.41, 0.27], [0, 0.42, 0.42]], 0.13],
  Jaw: ['Head', [0, 0.345, 0.275], [[0, 0.33, 0.31], [0, 0.29, 0.45]], 0.05],
  Tail1: ['Hips', [0, 0.20, -0.06], [[0, 0.20, -0.06], [0, 0.175, -0.17]], 0.09],
  Tail2: ['Tail1', [0, 0.175, -0.17], [[0, 0.175, -0.17], [0, 0.185, -0.28]], 0.075],
  Tail3: ['Tail2', [0, 0.185, -0.28], [[0, 0.185, -0.28], [0, 0.225, -0.39]], 0.06],
  Tail4: ['Tail3', [0, 0.225, -0.39], [[0, 0.225, -0.39], [0, 0.29, -0.50]], 0.045],
};
for (const [S, sx] of [['Left', 1], ['Right', -1]]) {
  J[S + 'UpLeg'] = ['Hips', [0.115 * sx, 0.19, 0.06], [[0.115 * sx, 0.19, 0.06], [0.135 * sx, 0.10, 0.11]], 0.075];
  J[S + 'Leg'] = [S + 'UpLeg', [0.135 * sx, 0.10, 0.11], [[0.135 * sx, 0.10, 0.11], [0.14 * sx, 0.045, 0.07]], 0.055];
  J[S + 'Foot'] = [S + 'Leg', [0.14 * sx, 0.045, 0.07], [[0.14 * sx, 0.04, 0.07], [0.15 * sx, 0.01, 0.16]], 0.05];
  J[S + 'Arm'] = ['Spine', [0.085 * sx, 0.255, 0.215], [[0.085 * sx, 0.255, 0.215], [0.115 * sx, 0.175, 0.30]], 0.032];
}
const NAMES = Object.keys(J), IDX = Object.fromEntries(NAMES.map((n, i) => [n, i])), NB = NAMES.length;

// ---------- maillage ----------
const mesh = root.listMeshes()[0], prim = mesh.listPrimitives()[0], P = prim.getAttribute('POSITION').getArray(), nV = P.length / 3, I = prim.getIndices().getArray();
const dseg = (p, a, b) => { const ab = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], ap = [p[0] - a[0], p[1] - a[1], p[2] - a[2]], t = Math.max(0, Math.min(1, (ap[0] * ab[0] + ap[1] * ab[1] + ap[2] * ab[2]) / (ab[0] * ab[0] + ab[1] * ab[1] + ab[2] * ab[2]))); return Math.hypot(ap[0] - ab[0] * t, ap[1] - ab[1] * t, ap[2] - ab[2] * t); };
// sommets soudés par position (les coutures de la texture dédoublent les sommets)
const key = i => `${Math.round(P[i * 3] * 2e4)},${Math.round(P[i * 3 + 1] * 2e4)},${Math.round(P[i * 3 + 2] * 2e4)}`, uid = new Int32Array(nV), map = new Map(); let nU = 0;
for (let i = 0; i < nV; i++) { const k = key(i); let u = map.get(k); if (u === undefined) { u = nU++; map.set(k, u); } uid[i] = u; }
const UP = new Float64Array(nU * 3); for (let i = 0; i < nV; i++) { UP[uid[i] * 3] = P[i * 3]; UP[uid[i] * 3 + 1] = P[i * 3 + 1]; UP[uid[i] * 3 + 2] = P[i * 3 + 2]; }
const nb = Array.from({ length: nU }, () => new Set()); for (let f = 0; f < I.length; f += 3) { const a = uid[I[f]], b = uid[I[f + 1]], c = uid[I[f + 2]]; if (a !== b) { nb[a].add(b); nb[b].add(a); } if (b !== c) { nb[b].add(c); nb[c].add(b); } if (a !== c) { nb[a].add(c); nb[c].add(a); } }
// les morceaux séparés (dents, griffes, yeux) qui se touchent sans partager de sommet : voisins par proximité, pour que le lissage passe aussi par eux
{ const cell = 0.012, grid = new Map(), ck = (x, y, z) => `${Math.floor(x / cell)},${Math.floor(y / cell)},${Math.floor(z / cell)}`; for (let u = 0; u < nU; u++) { const k = ck(UP[u * 3], UP[u * 3 + 1], UP[u * 3 + 2]); (grid.get(k) || grid.set(k, []).get(k)).push(u); }
  let extra = 0; for (let u = 0; u < nU; u++) { if (nb[u].size > 2) continue; const x = UP[u * 3], y = UP[u * 3 + 1], z = UP[u * 3 + 2]; for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) { const L = grid.get(`${Math.floor(x / cell) + dx},${Math.floor(y / cell) + dy},${Math.floor(z / cell) + dz}`); if (!L) continue; for (const v of L) if (v !== u && Math.hypot(UP[v * 3] - x, UP[v * 3 + 1] - y, UP[v * 3 + 2] - z) < cell) { nb[u].add(v); nb[v].add(u); extra++; } } } }

// ---------- poids : distance à la capsule de chaque os, rapportée à son rayon ----------
const POW = CFG.pow || 6, W = new Float64Array(nU * NB), plan = z => 0.345 - 0.118 * (z - 0.30);   /* plan de la bouche : au-dessus la tête, en dessous la mâchoire */
for (let u = 0; u < nU; u++) { const p = [UP[u * 3], UP[u * 3 + 1], UP[u * 3 + 2]]; let s = 0;
  for (let b = 0; b < NB; b++) { const [, , seg, r] = J[NAMES[b]]; const dn = dseg(p, seg[0], seg[1]) / r; let w = 1 / (Math.pow(dn, POW) + 1e-4); const n = NAMES[b];
    if (p[2] > 0.30 && p[1] > 0.22) { const cote = p[1] - plan(p[2]); if (n === 'Jaw' && cote > 0) w = 0; if (n === 'Head' && cote < 0) w *= 0.02; if ((n === 'Neck' || n === 'Spine') && p[2] > 0.33) w = 0; }
    if (n === 'Jaw' && (p[2] < 0.27 || p[1] < 0.24)) w = 0;
    if (/Arm$/.test(n) && p[0] * (n.startsWith('Left') ? 1 : -1) < 0.03) w = 0;   /* un bras ne tire pas la poitrine */
    if (/(UpLeg|Leg|Foot)$/.test(n) && p[0] * (n.startsWith('Left') ? 1 : -1) < 0.0) w = 0;   /* une patte ne tire pas l'autre côté */
    if (/^Tail/.test(n) && p[2] > 0.02) w = 0;
    if ((n === 'Head' || n === 'Neck' || n === 'Jaw') && p[2] < 0.10) w = 0;
    W[u * NB + b] = w; s += w; }
  for (let b = 0; b < NB; b++) W[u * NB + b] /= s; }
const IT = CFG.it === undefined ? 10 : CFG.it; let A = W, B2 = new Float64Array(nU * NB);
for (let it = 0; it < IT; it++) { for (let u = 0; u < nU; u++) { const n = nb[u].size; for (let b = 0; b < NB; b++) { let s = 0; for (const v of nb[u]) s += A[v * NB + b]; B2[u * NB + b] = n ? 0.5 * A[u * NB + b] + 0.5 * s / n : A[u * NB + b]; } } [A, B2] = [B2, A]; }
const JA = new Uint8Array(nV * 4), WA = new Float32Array(nV * 4), use = new Float64Array(NB);
for (let i = 0; i < nV; i++) { const u = uid[i], o = []; for (let b = 0; b < NB; b++) o.push([A[u * NB + b], b]); o.sort((x, y) => y[0] - x[0]); let s = 0; for (let k = 0; k < 4; k++) s += o[k][0]; for (let k = 0; k < 4; k++) { const w = o[k][0] / s; JA[i * 4 + k] = w > 0.004 ? o[k][1] : o[0][1]; WA[i * 4 + k] = w > 0.004 ? w : 0; }
  let s2 = 0; for (let k = 0; k < 4; k++) s2 += WA[i * 4 + k]; for (let k = 0; k < 4; k++) { WA[i * 4 + k] /= s2; use[JA[i * 4 + k]] += WA[i * 4 + k]; } }

// ---------- on retire le squelette automatique, on pose le nôtre ----------
for (const a of root.listAnimations()) { for (const c of a.listChannels()) c.dispose(); for (const s of a.listSamplers()) s.dispose(); a.dispose(); }
const scene = root.listScenes()[0]; let meshNode = root.listNodes().find(n => n.getMesh() === mesh);
for (const s of root.listSkins()) s.dispose(); for (const n of root.listNodes()) if (n !== meshNode) n.dispose();
meshNode.setName('BebeRex').setTranslation([0, 0, 0]).setRotation([0, 0, 0, 1]).setScale([1, 1, 1]); for (const c of scene.listChildren()) scene.removeChild(c); scene.addChild(meshNode);
const arm = doc.createNode('Armature'); scene.addChild(arm); const N = {};
for (const n of NAMES) { const [par, pos] = J[n], pp = par ? J[par][1] : [0, 0, 0]; N[n] = doc.createNode(n).setTranslation([pos[0] - pp[0], pos[1] - pp[1], pos[2] - pp[2]]); (par ? N[par] : arm).addChild(N[n]); }
const ibm = new Float32Array(NB * 16); NAMES.forEach((n, b) => { const p = J[n][1]; ibm.set([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -p[0], -p[1], -p[2], 1], b * 16); });
const skin = doc.createSkin('BebeRex').setInverseBindMatrices(doc.createAccessor('ibm').setType('MAT4').setArray(ibm).setBuffer(buf)).setSkeleton(N.Hips); for (const n of NAMES) skin.addJoint(N[n]); meshNode.setSkin(skin);
prim.setAttribute('JOINTS_0', doc.createAccessor('joints').setType('VEC4').setArray(JA).setBuffer(buf)).setAttribute('WEIGHTS_0', doc.createAccessor('weights').setType('VEC4').setArray(WA).setBuffer(buf));

// ---------- gestes ----------
const D = Math.PI / 180, qmul = (a, b) => [a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1], a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0], a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3], a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]];
const qax = (ax, deg) => { const h = deg * D / 2, s = Math.sin(h); return [ax === 0 ? s : 0, ax === 1 ? s : 0, ax === 2 ? s : 0, Math.cos(h)]; };
const qe = ([p = 0, y = 0, r = 0]) => qmul(qmul(qax(1, y), qax(0, p)), qax(2, r));   /* tangage (X, + = nez vers le bas), lacet (Y, + = vers la gauche du bébé), roulis (Z) */
const qrot = (q, v) => { const [x, y, z, w] = q, ix = w * v[0] + y * v[2] - z * v[1], iy = w * v[1] + z * v[0] - x * v[2], iz = w * v[2] + x * v[1] - y * v[0], iw = -x * v[0] - y * v[1] - z * v[2]; return [ix * w + iw * -x + iy * -z - iz * -y, iy * w + iw * -y + iz * -x - ix * -z, iz * w + iw * -z + ix * -y - iy * -x]; };
const qinv = q => [-q[0], -q[1], -q[2], q[3]], sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
const TAU = Math.PI * 2, sin = Math.sin, cos = Math.cos, ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
// patte : deux os dans le plan avant-arrière, genou vers l'avant, pied à plat (plus un angle voulu)
function leg(S, hipsPos, hipsE, target, footDeg = 0) { const sx = S === 'Left' ? 1 : -1, H0 = J[S + 'UpLeg'][1], K0 = J[S + 'Leg'][1], A0 = J[S + 'Foot'][1], qh = qe(hipsE), Hw = add(hipsPos, qrot(qh, sub(H0, J.Hips[1]))), tl = qrot(qinv(qh), sub(target, Hw));
  const t0 = [K0[2] - H0[2], K0[1] - H0[1]], s0 = [A0[2] - K0[2], A0[1] - K0[1]], l1 = Math.hypot(...t0), l2 = Math.hypot(...s0); let d = [tl[2], tl[1]], L = Math.hypot(...d); const Lc = Math.max(Math.abs(l1 - l2) + 1e-4, Math.min(l1 + l2 - 1e-4, L)); d = [d[0] * Lc / L, d[1] * Lc / L];
  const al = Math.atan2(d[1], d[0]), ph = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + Lc * Lc - l2 * l2) / (2 * l1 * Lc)))), k1 = [l1 * cos(al + ph), l1 * sin(al + ph)], k2 = [l1 * cos(al - ph), l1 * sin(al - ph)], K = k1[0] > k2[0] ? k1 : k2;
  const d1 = Math.atan2(K[1], K[0]) - Math.atan2(t0[1], t0[0]), d2 = Math.atan2(d[1] - K[1], d[0] - K[0]) - Math.atan2(s0[1], s0[0]), a1 = -d1 / D, a2 = -(d2 - d1) / D;
  return { [S + 'UpLeg']: [a1, 0, 0], [S + 'Leg']: [a2, 0, 0], [S + 'Foot']: [-(hipsE[0] || 0) - a1 - a2 + footDeg, 0, 0] }; }
const ANK = { Left: J.LeftFoot[1], Right: J.RightFoot[1] };
// une pose = { hp : décalage des hanches, he : [tangage, lacet, roulis] des hanches, os : { nom : [t, l, r] }, pied : { Left : [dx, dy, dz, angle], Right : … } }
function pose(p) { const hp = add(J.Hips[1], p.hp || [0, 0, 0]), he = p.he || [0, 0, 0], R = { Hips: qe(he) }, out = { pos: hp };
  for (const S of ['Left', 'Right']) { const f = (p.pied && p.pied[S]) || [0, 0, 0, 0], L = leg(S, hp, he, add(ANK[S], f), f[3] || 0); for (const k in L) R[k] = qe(L[k]); }
  for (const n of NAMES) if (!R[n]) R[n] = qe((p.os && p.os[n]) || [0, 0, 0]); out.rot = R; return out; }
const queue = (f, A = [8, 11, 14, 17], ph = 0.7) => Object.fromEntries([1, 2, 3, 4].map(k => ['Tail' + k, f(k, A[k - 1], ph * k)]));
const regard = (t, T, amp) => { const s = sin(TAU * t / T); return amp * Math.sign(s) * Math.pow(Math.abs(s), 0.6); };

const CLIPS = {
  idle: { dur: 4, f: t => { const b = sin(TAU * t / 2), y = regard(t, 4, 24);
    return { hp: [0.004 * sin(TAU * t / 4), 0.003 * b, 0], os: { Spine: [-1.5 * b, 0, 0], Neck: [0, 0.4 * y, 0], Head: [-3 + 3 * sin(TAU * t / 2 + 0.5), 0.6 * y, 7 * sin(TAU * t / 4 + 0.9)], Jaw: [2 + 2 * b, 0, 0],
      ...queue((k, a, ph) => [2 * sin(TAU * t / 4 - 0.5 * k), a * sin(TAU * t / 2 - ph), 0]), LeftArm: [-6 + 6 * sin(TAU * t / 2), 0, 4], RightArm: [-6 + 6 * sin(TAU * t / 2 + Math.PI), 0, -4] } }; } },
  happy: { dur: 1.6, f: t => { const u = (t % 0.8) / 0.8, air = u > 0.25 && u < 0.8, a = air ? (u - 0.25) / 0.55 : 0, h = air ? 0.10 * 4 * a * (1 - a) : 0, c = u >= 0.8 ? 0.035 * sin(Math.PI / 2 * (u - 0.8) / 0.2) : u <= 0.25 ? 0.035 * cos(Math.PI / 2 * u / 0.25) : 0, sa = air ? sin(Math.PI * a) : 0, cote = Math.floor(t / 0.8) % 2 ? -1 : 1, fy = air ? h + 0.02 * sa : 0;
    return { hp: [0, h - c, 0], he: [-8 * sa + 4 * c / 0.035, 0, 0], pied: { Left: [0, fy, 0, 22 * sa], Right: [0, fy, 0, 22 * sa] },
      os: { Spine: [-4 * sa + 3 * c / 0.035, 0, 0], Neck: [-6 - 4 * sa, 0, 0], Head: [-8 - 6 * sa, 0, 8 * cote * sa], Jaw: [9 + 9 * sa, 0, 0], ...queue((k, a2, ph) => [k === 1 ? 10 * sa : 4 * sa, a2 * 1.3 * sin(TAU * t / 0.4 - 0.6 * k), 0]),
        LeftArm: [-10 - 38 * sa, 0, 6 + 20 * sa], RightArm: [-10 - 38 * sa, 0, -6 - 20 * sa] } }; } },
  roar: { dur: 2.6, f: t => { const k = (a, b) => ease((t - a) / (b - a)), prep = k(0, 0.5) * (1 - k(0.5, 0.75)), cri = k(0.5, 0.75) * (1 - k(1.7, 2.3)), fier = k(1.7, 2.1) * (1 - k(2.1, 2.6)), tr = cri * sin(TAU * 9 * t), tr2 = cri * sin(TAU * 7 * t + 1);
    return { hp: [0, -0.02 * prep - 0.012 * cri, 0.015 * cri - 0.01 * prep], he: [-8 * prep + 9 * cri - 3 * fier, 0, 0],
      os: { Spine: [-4 * prep + 7 * cri, 0, 0], Neck: [-12 * prep + 4 * cri - 5 * fier, 2 * tr, 0], Head: [-10 * prep - 12 * cri - 6 * fier, 3 * tr, 2 * tr2], Jaw: [-3 * prep + 30 * cri + 3 * tr, 0, 0],
        ...queue((kk, a2, ph) => [7 * cri + 2 * prep, 3 * cri * sin(TAU * 4 * t - ph), 0]), LeftArm: [8 * prep - 28 * cri, 0, 26 * cri], RightArm: [8 * prep - 28 * cri, 0, -26 * cri] } }; } },
  walk: { dur: 0.8, f: t => { const pL = (t / 0.8) % 1, pR = (pL + 0.5) % 1, s = 0.05, pas = p => { if (p < 0.55) return [0, 0, s - 2 * s * p / 0.55, 0]; const q = (p - 0.55) / 0.45; return [0, 0.035 * sin(Math.PI * q), -s * cos(Math.PI * q), 16 * sin(TAU * q)]; }, c = cos(TAU * (pL - 0.275)), yw = 6 * cos(TAU * (pL - 0.4)), ph2 = TAU * 2 * t / 0.8;
    return { hp: [0.012 * c, -0.006 + 0.006 * cos(ph2), 0], he: [2, yw, -7 * c], pied: { Left: pas(pL), Right: pas(pR) },
      os: { Spine: [0, -0.5 * yw, 3 * c], Neck: [0, -0.3 * yw, 2 * c], Head: [2 * sin(ph2), -0.2 * yw, 2 * c], Jaw: [4 + 2 * sin(ph2), 0, 0], ...queue((k, a2, ph) => [1.5 * sin(ph2 - 0.4 * k), -a2 * 0.9 * cos(TAU * (pL - 0.4) - 0.5 * k), 0], [6, 9, 12, 15]),
        LeftArm: [-5 + 8 * sin(ph2), 0, 5], RightArm: [-5 + 8 * sin(ph2 + Math.PI), 0, -5] } }; } },
  sit: { dur: 4, f: t => { const b = sin(TAU * t / 2), y = regard(t, 4, 28), dz = CFG.sitz === undefined ? 0.125 : CFG.sitz, dy = CFG.sity === undefined ? 0.012 : CFG.sity, drop = CFG.drop === undefined ? 0.075 : CFG.drop, tilt = CFG.tilt === undefined ? -22 : CFG.tilt;
    return { hp: [0, -drop + 0.002 * b, -0.01], he: [tilt, 0, 0], pied: { Left: [0.012, dy, dz, -38 + 5 * sin(TAU * t / 2)], Right: [-0.012, dy, dz, -38 + 5 * sin(TAU * t / 2 + 2)] },
      os: { Spine: [6 - 1.5 * b, 0, 0], Neck: [9, 0.4 * y, 0], Head: [5 + 3 * sin(TAU * t / 2 + 0.5), 0.6 * y, 8 * sin(TAU * t / 4 + 0.9)], Jaw: [2 + 2 * b, 0, 0],
        ...queue((k, a2, ph) => [(k === 1 ? 16 : k === 2 ? 9 : 2), a2 * 0.8 * sin(TAU * t / 2 - ph), 0]), LeftArm: [4 + 5 * sin(TAU * t / 2), 0, 4], RightArm: [4 + 5 * sin(TAU * t / 2 + Math.PI), 0, -4] } }; } },
};
const FPS = 24, rep = { os: NB, sommets: nV, soudes: nU, clips: [] };
for (const [name, c] of Object.entries(CLIPS)) { const n = Math.round(c.dur * FPS) + 1, T = new Float32Array(n), R = Object.fromEntries(NAMES.map(b => [b, new Float32Array(n * 4)])), Tr = new Float32Array(n * 3);
  for (let k = 0; k < n; k++) { const t = k === n - 1 ? 0 : c.dur * k / (n - 1); T[k] = c.dur * k / (n - 1); const p = pose(c.f(k === n - 1 && name !== 'roar' ? 0 : T[k])); Tr.set(p.pos, k * 3);
    for (const b of NAMES) { let q = p.rot[b]; if (k) { const o = R[b], j = (k - 1) * 4; if (o[j] * q[0] + o[j + 1] * q[1] + o[j + 2] * q[2] + o[j + 3] * q[3] < 0) q = q.map(v => -v); } R[b].set(q, k * 4); } }
  const an = doc.createAnimation(name), tA = doc.createAccessor(name + '_t').setType('SCALAR').setArray(T).setBuffer(buf), put = (node, path, arr, type) => { const s = doc.createAnimationSampler().setInput(tA).setOutput(doc.createAccessor().setType(type).setArray(arr).setBuffer(buf)).setInterpolation('LINEAR'); an.addSampler(s).addChannel(doc.createAnimationChannel().setTargetNode(node).setTargetPath(path).setSampler(s)); };
  for (const b of NAMES) put(N[b], 'rotation', R[b], 'VEC4'); put(N.Hips, 'translation', Tr, 'VEC3'); rep.clips.push([name, c.dur, n]); }
rep.poids = Object.fromEntries(NAMES.map((n, b) => [n, Math.round(use[b])]));
await io.write(dst, doc); rep.octets = fs.statSync(dst).size; console.log(JSON.stringify(rep));
