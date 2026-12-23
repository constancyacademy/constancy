/* ===== • Graphiste · Modèles 3D · PD1 bâtiments et attractions du parc des dinosaures [Constancy Park] =====
   5 modèles : hôtel du parc (3 voitures de visiteurs devant, pas plus : Thomas ne veut plus de voitures alignées), guichet, manège qui tourne, montagnes russes. 5 dessins au plus, tous en vue.
   ?pd1=0 coupe le lot (rien n'est chargé, rien n'est posé, aucun obstacle). Sur téléphone, rien non plus (socle M3D).
   L'hôtel et les montagnes russes demandent le parc agrandi (PK2, • Développeur · Parc) : sans lui, leur place est hors du parc et ils ne sont pas posés.
   Rien du parc n'est retiré ni déplacé. Un modèle posé est solide : murs de l'hôtel, tour du manège, guichet, voitures, et chaque pied des montagnes russes (on passe entre). */
const PD1 = { on: 0, n: 0, t: 0 };
PD1.on = m3dLot("pd1", pd1Build);
function pd1Build() {
  if (typeof JUNGLE === "undefined" || !JUNGLE.gate) return 0;   /* le parc n'est pas encore construit : rappelé plus tard */
  const big = typeof PK2 !== "undefined" && PK2.E, A = "assets/3d/pd1_", PI = Math.PI;
  /* s = mètres par unité du modèle · l'emprise a × b (demi-largeurs, le long de x et de z du modèle) sert à lire le sol : le pied descend jusqu'au point le plus bas */
  const K = { hotel: { s: 34, r: 620, em: 0.34, a: 16.5, b: 13.5 }, visiteurs: { s: 4.4, r: 190, em: 0.12, a: 1, b: 2.2 }, guichet: { s: 5, r: 260, em: 0.26, a: 2.3, b: 2.4 }, manege: { s: 13, r: 420, em: 0.26, a: 6, b: 6 }, russes: { s: 58, r: 760, em: 0.22, a: 12, b: 28 } };
  const low = (x, z, a, b, ry) => { const c = Math.cos(ry), s = Math.sin(ry); let m = 1e9; for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) { const u = i * a / 2, v = j * b / 2; m = Math.min(m, landH(x + u * c + v * s, z - u * s + v * c)); } return m; };
  const put = (k, x, z, ry) => { const d = K[k]; if (!d.def) d.def = m3dDef("pd1_" + k, { f: A + k + ".glb", s: d.s, cap: 4, r: d.r, F: Math.min(90, d.r * 0.2), em: d.em }); const y = low(x, z, d.a, d.b, ry); m3dAdd("pd1_" + k, x, y, z, ry, d.s); PD1.n++; return y; };
  /* guichet : 12 m avant le portique, à droite de la piste et tourné vers elle */
  { const [gx, gz] = PD1.g = [-15.6, -2663.6]; put("guichet", gx, gz, -2.1); addProp(gx, gz, 2.4); }
  /* manège : derrière les colonnes de l'allée des géants, à 21 m de son axe, il tourne sur lui-même en 16 secondes */
  { const [mx, mz] = PD1.m = [-28, -2718.5]; put("manege", mx, mz, 0); addProp(mx, mz, 6.4);
    const d = K.manege.def; let im = null; Object.defineProperty(d, "im", { get: () => im, set: v => { im = v; if (!v) return; const W = v.matrixWorld;   /* la série garde sa pose : seul le dessin tourne autour de l'axe du manège */
      v.onBeforeRender = () => { const a = performance.now() / 16000 * 2 * PI, c = Math.cos(a), s = Math.sin(a); W.set(c, 0, s, mx - c * mx - s * mz, 0, 1, 0, 0, -s, 0, c, mz + s * mx - c * mz, 0, 0, 0, 1); }; } }); }
  if (!big) return 1;
  /* hôtel : façade vers la route, au nord */
  { const [hx, hz] = PD1.h = [-265, -2665]; put("hotel", hx, hz, PI); sudBox(hx, hz, 32, 25, 0);
    [[-9, 19.5, 0.12], [-3.5, 19.8, -0.06], [10, 19.4, 3.2]].forEach(([dx, dz, a]) => { const x = hx + dx, z = hz - dz; put("visiteurs", x, z, a); sudBox(x, z, 2, 4.4, a); }); }
  /* montagnes russes : couchées le long de x, un obstacle par pied */
  { const [rx, rz] = PD1.r = [615, -3122], S = K.russes.s; put("russes", rx, rz, PI / 2);
    [[-0.159, 0.271], [-0.16, -0.205], [-0.059, 0.283], [-0.094, 0.288], [-0.12, -0.208], [-0.082, -0.302], [-0.051, -0.287], [0.018, 0.378], [0.08, -0.488], [0.11, 0.272], [0.088, -0.342], [0.079, -0.122], [0.177, -0.338], [0.111, -0.207], [0.153, 0.232], [0.2, 0.02]].forEach(([u, v]) => addProp(rx + v * S, rz - u * S, 0.7)); }
  return 1; }
