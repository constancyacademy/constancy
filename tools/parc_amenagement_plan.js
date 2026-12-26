/* V310.324 · AMÉNAGEMENT DU PARC DES DINOSAURES (Thomas, 24.12.2026 10h30 : « rajouter des attractions, des hôtels… enlever un ou deux enclos… un peu moins enclos sur enclos… les formes ne varient pas beaucoup ») · ?amenage=0 rend le parc d'avant
   LE PLAN, seul : formes des enclos, terrasses, allées. Lu dès le début de la page (le sol en a besoin), sans rien dessiner. */
const PKA = { on: !/[?&](amenage|parc2)=0(&|$)/.test(location.search), ok: false,
  /* enclos neufs : clé = nom d'origine · x, z, demi-largeur, demi-hauteur, carrure (2 = ovale, 4 = presque carré), angle, bosses [rang, force, phase] · bas = clôture basse en bois des herbivores */
  E: {
    "CARNOTAURES": { x: -584, z: -2744, a: 61, b: 50, n: 3.4, r: 0.12 },
    "SPINOSAURES": { x: -566, z: -2893, a: 47, b: 72, n: 2.3, r: -0.1, h: [[3, 0.05, 1]] },
    "MEUTE DE RAPTORS": { x: -486, z: -3083, a: 74, b: 56, n: 2.6, r: -0.35, h: [[3, 0.07, 2.4]], plus: [["dilo_real", 5, 1, 1]] },
    "BARYONYX": { x: -330, z: -3064, a: 34, b: 60, n: 2.4, r: 0, h: [[2, 0.03, 0.4]] },
    "BRACHIOSAURES": { x: 616, z: -2984, a: 68, b: 70, n: 3.6, r: -0.15, bas: 1 },
    "TRICÉRATOPS": { x: 422, z: -2972, a: 97, b: 58, n: 2.8, r: -0.06, bas: 1, plus: [["para_real", 4, 1, 1], ["galli_real", 6, 0.95, 2]] },
    "STÉGOSAURES": { x: 306, z: -3118, a: 66, b: 45, n: 3.8, r: 0.03, bas: 1 },
    "ANKYLOSAURES": { x: 160, z: -3118, a: 51, b: 44, n: 2.1, r: 0, h: [[2, 0.05, 1.2], [3, 0.09, 0.3]], bas: 1 },
    "IGUANODONS": { x: 34, z: -3118, a: 46, b: 37, n: 2.2, r: -0.1, h: [[3, 0.08, 4.2]], bas: 1 } },
  /* deux enclos en moins : leurs bêtes rejoignent la meute et la grande plaine */
  X: ["DILOPHOSAURES", "PARASAUROLOPHUS"],
  /* clairières d'origine, dans l'ordre de JG_CLEAR puis la lagune : la clôture s'écarte, jamais elle ne se rapproche des bêtes · côtés gardés tels quels autour des belvédères et de la porte du T-rex */
  C: [{ a: 86, b: 72, n: 2.8, r: 0.62 }, { a: 64, b: 76, n: 2.4, r: 0.75, bas: 1 }, { a: 61, b: 78, n: 2.3, r: 0.5, bas: 1 }, { a: 57, b: 57, n: 4.6, r: 0.2 }, { a: 78, b: 75, n: 2, r: 0, h: [[2, 0.05, 0.5], [3, 0.045, 2]], bas: 1 }],
  /* terrasses : x, z, demi-longueur, demi-largeur, angle, hauteur du sol, raccord en pente douce, 1 = herbe (pas de pavés) */
  T: [[-450, -2905, 47, 44, 0, 2.6, 20], [-265, -2664, 27, 21, 0, 6.1, 13], [252, -3018, 42, 15, 0, 3.6, 11], [508, -3112, 52, 38, 0, 9.0, 20], [308, -2655, 74, 14, 0, 6.3, 12], [704, -3091, 30, 9, 0, 8.4, 10], [612, -3128, 33, 14, 0, 5.6, 14, 1]],
  /* allées des promeneurs : points, largeur */
  A: [[[[-494, -2688], [-497, -2735], [-502, -2795], [-478, -2845], [-450, -2860.6]], 6], [[[-450, -2949.4], [-438, -2965], [-446, -2989]], 6], [[[-272, -2699], [-268, -2688], [-265, -2685.4]], 7], [[[250, -3043], [251, -3036], [252, -3033.4]], 7],
    [[[508, -3052], [508, -3064], [508, -3073.6]], 7], [[[560.4, -3112], [572, -3104], [600, -3099], [640, -3096], [673.6, -3092]], 6], [[[292, -2697], [300, -2686], [304, -2669.4]], 6], [[[694, -3054], [696, -3068], [698, -3081.6]], 6], [[[210, -2792], [210, -2798], [210, -2804.5]], 8],
    /* du pied de la rampe du Dino Resort à la route du visiteur : on y va enfin par une vraie allée */ [[[-61, -2913], [-52, -2914], [-40, -2921], [-29, -2933], [-23, -2944]], 8]],
  /* volcan et sa rivière · montagnes russes · gradins de la lagune (angles, profondeur) */
  V: [700, -3121, 36], M: [612, -3128, 33, 14], G: [1.0, 2.12, 14] };
/* rayon d'une forme dans une direction */
function pkaR(s, a) { const t = a - (s.r || 0), c = Math.abs(Math.cos(t)) / s.a, d = Math.abs(Math.sin(t)) / s.b, n = s.n || 2; let r = Math.pow(Math.pow(c, n) + Math.pow(d, n), -1 / n); if (s.h) { let k = 1; for (const [m, f, p] of s.h) k += f * Math.cos(m * a + p); r *= k; } return r; }
/* hauteur du sol : les terrasses aplanissent le relief */
function pkaH(x, z, h) { if (!PKA.on || h < 0.3) return h; for (const t of PKA.T) { const dx = x - t[0], dz = z - t[1]; if (Math.abs(dx) > t[2] + t[3] + t[6] + 10 || Math.abs(dz) > t[2] + t[3] + t[6] + 10) continue; const c = Math.cos(t[4]), s = Math.sin(t[4]), u = Math.max(0, Math.abs(dx * c - dz * s) - t[2] - 5), v = Math.max(0, Math.abs(dx * s + dz * c) - t[3] - 5), d = Math.hypot(u, v) / t[6]; if (d < 1) { const k = 1 - d * d * (3 - 2 * d); h += (t[5] - h) * k; } } return h; }
/* distance à l'axe d'une allée, moins sa demi-largeur */
function pkaAl(x, z) { let m = 1e9; for (const [P, w] of PKA.A) { for (let i = 0; i < P.length - 1; i++) { const [ax, az] = P[i], bx = P[i + 1][0] - ax, bz = P[i + 1][1] - az, t = Math.max(0, Math.min(1, ((x - ax) * bx + (z - az) * bz) / (bx * bx + bz * bz))), d = Math.hypot(x - ax - bx * t, z - az - bz * t) - w / 2; if (d < m) m = d; } } return m; }
/* sol pavé d'une terrasse (coins arrondis) : distance au bord, négative dedans */
function pkaTe(x, z) { let m = 1e9; for (const t of PKA.T) { if (t[7]) continue; const u = Math.abs(x - t[0]) - t[2] + 8, v = Math.abs(z - t[1]) - t[3] + 8; m = Math.min(m, Math.hypot(Math.max(0, u), Math.max(0, v)) + Math.min(0, Math.max(u, v)) - 8); } return m; }
/* rayon de la clôture d'une clairière d'origine (null : le rond d'avant) */
const PKAC = {};
function pkaC(ci, cx, cz, cr) { if (!PKA.on || !PKA.C[ci]) return null; if (PKAC[ci]) return PKAC[ci]; const s = PKA.C[ci], ss = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); }, ad = (a, b) => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b))), keep = ci > 3 ? [] : [[-20, -2680]].concat(ci ? [] : [[130, -2705]]);
  /* côté belvédère et, au T-rex, côté porte : la clôture reste où elle est */ const K = keep.map(p => Math.atan2(p[1] - cz, p[0] - cx)), f = a => { let w = 1; for (const k of K) w *= ss(0.2, 0.75, ad(a, k)); return cr + 4 + Math.max(0, pkaR(s, a) - cr) * w; }; f.bas = s.bas; return PKAC[ci] = f; }
/* rien ne pousse ici : terrasses, allées, attractions */
function pkaBusy(x, z, m) { if (!PKA.on || z > -2600 || z < -3220) return false; if (pkaTe(x, z) < m + 1 || pkaAl(x, z) < m) return true; const V = PKA.V, M = PKA.M; if (Math.hypot(x - V[0], z - V[1]) < V[2] + m || (Math.abs(x - M[0]) < M[2] + m && Math.abs(z - M[1]) < M[3] + m)) return true;
  const dx = x - 210, dz = z + 2900, d = Math.hypot(dx, dz); for (let i = 0; i < 4; i++) { const c = JG_CLEAR[i], ex = x - c[0], ez = z - c[1], e = Math.hypot(ex, ez); if (e < c[2] + 40 && e > c[2] + 3) { const f = pkaC(i, c[0], c[1], c[2])(Math.atan2(ez, ex)); /* ni sur la clôture, ni en jungle serrée dans la partie agrandie */ if (e < f + 4 && (e > f - 6 || Math.sin(x * 12.9 + z * 78.2) > -0.5)) return true; } }
  if (d < 104 && dz > 40) { const a = Math.atan2(dz, dx); if (a > PKA.G[0] - 0.06 && a < PKA.G[1] + 0.06 && d < pkaC(4, 210, -2900, 73.5)(a) + 3 + PKA.G[2] + m) return true; } return false; }
/* les enclos neufs prennent leur forme, deux s'en vont (appelé par le module du parc) */
function pkaPlan(PK) { PK.E = PK.E.filter(e => !PKA.X.includes(e[5])); PK.E.forEach(e => { const s = PKA.E[e[5]]; if (!s) return; let mx = 0, mn = 1e9; for (let k = 0; k < 360; k++) { const r = pkaR(s, k / 180 * Math.PI); mx = Math.max(mx, r); mn = Math.min(mn, r); }
    const N = 256, q = new Float32Array(N * 2), F = k => pkaR(s, k / N * Math.PI * 2) / mx; for (let k = 0; k < N; k++) { q[k] = F(k); q[N + k] = (F(k + 0.5) - F(k - 0.5)) / (Math.PI * 2 / N); } s.min = mn; s.q = q; e[8] = e[2]; e[0] = s.x; e[1] = s.z; e[2] = mx; e[7] = s; if (s.plus) e[6] = e[6].concat(s.plus); }); }
