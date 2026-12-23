/* ===== • Graphiste · Modèles 3D · LP1 mobilier de rue [Trottoirs de la ville] =====
   9 modèles posés sur les trottoirs existants : poubelle, parcmètre, boîte aux lettres, cabine téléphonique, distributeurs de journaux, jardinière, range-vélos, barrières de chantier, benne.
   ?lp1=0 coupe le lot (rien n'est chargé, rien n'est posé, aucun obstacle ajouté). Sur téléphone, rien non plus (socle M3D).
   Rien du jeu n'est retiré ni déplacé : chaque pose évite ce qui est déjà là (arbres, poubelles, bornes, lampadaires, abribus, terrasses de café, portes des lieux) et reste hors du passage des passants
   (ligne du bord de trottoir, à moins de 1,35 m de la chaussée, ou contre les clôtures). Coins de rue libres (6 m), là où attendent les clients.
   Chaque objet est un obstacle (addProp), comme les bornes et les poubelles du jeu. Tirage fixe par pâté : mêmes objets aux mêmes endroits à chaque partie. */
const LP1 = { n: 0, on: 0 };
LP1.on = m3dLot("lp1", lp1Build);
function lp1Build() {
  if (typeof ZONES === "undefined" || ZONES.size < 20 || typeof PROPC === "undefined" || !PROPC.size) return 0;   /* la ville n'est pas encore construite : rappelé plus tard */
  const A = "assets/3d/lp1_", PI = Math.PI, Y = 0.25;
  /* s = mètres par unité du modèle · off = centre à cette distance du bord du pâté · c = cercles d'obstacle [x, z, rayon] dans le repère du modèle, en mètres */
  const K = {
    poubelle:   { s: 1.05, cap: 28, r: 110, off: 0.62, c: [[0, 0, 0.36]] },
    parcmetre:  { s: 1.45, cap: 64, r: 110, off: 0.56, c: [[0, 0, 0.22]] },
    boite:      { s: 1.35, cap: 16, r: 110, off: 0.62, c: [[0, 0, 0.3]] },
    journaux:   { s: 1.5,  cap: 14, r: 125, off: 0.52, c: [[-0.5, 0, 0.27], [0, 0, 0.27], [0.5, 0, 0.27]] },
    cabine:     { s: 2.3,  cap: 12, r: 140, off: 0.80, c: [[-0.3, 0, 0.5], [0.3, 0, 0.5]] },
    jardiniere: { s: 1.7,  cap: 28, r: 125, off: 0.68, c: [[0, -0.42, 0.42], [0, 0.42, 0.42]] },
    velos:      { s: 2.4,  cap: 10, r: 140, off: 3.1,  c: [[0, -0.75, 0.6], [0, 0, 0.6], [0, 0.75, 0.6]] },
    barrieres:  { s: 1.8,  cap: 8,  r: 140, off: 3.05, c: [[-0.5, 0, 0.6], [0.5, 0, 0.6]] },
    benne:      { s: 1.8,  cap: 8,  r: 140, off: 3.2,  c: [[-0.45, 0, 0.7], [0.45, 0, 0.7]] }
  };
  for (const k in K) m3dDef("lp1_" + k, { f: A + k + ".glb", s: K[k].s, cap: K[k].cap, r: K[k].r });
  /* ce qui doit rester libre en plus des obstacles du jeu : terrasses de café (tables à 2,3 m de la façade), abribus, repères des lieux posés sur le trottoir */
  const keep = [];
  try { (typeof CAFES !== "undefined" ? CAFES : []).forEach(([px, pz, ry]) => keep.push([px + Math.sin(ry) * 2.3, pz + Math.cos(ry) * 2.3, 4.4])); } catch (e) {}
  try { ((typeof LIFEG !== "undefined" && LIFEG.abri) || []).forEach(a => keep.push([a[0], a[1], 3.6])); } catch (e) {}
  try { for (const k in LM) { const l = LM[k]; if (l && l.x != null) keep.push([l.x, l.z, 6.5]); } } catch (e) {}
  const free = (x, z, rad) => { if (typeof underDeck === "function" && underDeck(x, z, 2)) return false;
    for (const q of keep) if (Math.hypot(q[0] - x, q[1] - z) < q[2] + rad) return false;
    const gx = Math.floor(x / 16), gz = Math.floor(z / 16);
    for (let a = gx - 1; a <= gx + 1; a++) for (let b = gz - 1; b <= gz + 1; b++) { const l = PROPC.get(a + "," + b); if (!l) continue; for (const e of l) if (Math.hypot(e[0] - x, e[1] - z) < rad + e[2] + 0.8) return false; }
    return true; };
  /* les côtés de trottoir qui ont déjà la poubelle du jeu (cylindre à 0,8 m du bord) : pas de deuxième poubelle sur ce côté */
  const binSide = new Set();
  try { PROPC.forEach(l => { for (const e of l) { if (e[2] !== 0.3) continue; const u = e[0] + HALF - ROAD, v = e[1] + HALF - ROAD, i = Math.floor(u / STEP), j = Math.floor(v / STEP), du = u - i * STEP, dv = v - j * STEP;
        if (Math.abs(du - 0.8) < 0.03) binSide.add(i + "," + j + ",2"); else if (Math.abs(BLOCK - du - 0.8) < 0.03) binSide.add(i + "," + j + ",3"); else if (Math.abs(dv - 0.8) < 0.03) binSide.add(i + "," + j + ",0"); else if (Math.abs(BLOCK - dv - 0.8) < 0.03) binSide.add(i + "," + j + ",1"); } }); } catch (e) {}
  let n = 0;
  const put = (k, x, z, ry, y) => { const d = K[k], rad = d.c.length > 1 ? Math.abs(d.c[0][0] || d.c[0][1]) + d.c[0][2] : d.c[0][2]; if (!free(x, z, rad)) return false;
    m3dAdd("lp1_" + k, x, y == null ? Y : y, z, ry, d.s); const cs = Math.cos(ry), sn = Math.sin(ry); for (const c of d.c) addProp(x + c[0] * cs + c[1] * sn, z - c[0] * sn + c[1] * cs, c[2]); n++; return true; };
  const SIDES = [[0, -1], [0, 1], [-1, 0], [1, 0]];
  const block = (i, j, zone, lm) => { const cx = bC(i), cz = bC(j), r = mulberry(90001 + i * 131 + j * 17), nearStart = Math.abs(i - 6.5) < 3 && Math.abs(j - 6.5) < 3;
    SIDES.forEach(([sx, sz], si) => {
      const along = (t, off) => sx ? [sx > 0 ? bMax(i) - off : bMin(i) + off, cz + t] : [cx + t, sz > 0 ? bMax(j) - off : bMin(j) + off];
      const inw = Math.atan2(-sx, -sz), out = Math.atan2(sx, sz), lng = sx ? 0 : PI / 2;   /* face au trottoir · face à la rue · grand axe le long du bord */
      const curb = (k, t, ry) => { const [x, z] = along(t, K[k].off); return put(k, x, z, ry); };
      if (lm) { if (si === 1 || (lm !== "depot" && lm !== "gym" && lm !== "market")) return; }   /* lieux : le côté de la porte reste libre */
      const rich = nearStart && ((sx > 0 && i === 6) || (sx < 0 && i === 7) || (sz > 0 && j === 6) || (sz < 0 && j === 7));   /* les 4 rues du carrefour du départ */
      if (zone === "downtown" || zone === "mixed" || zone === "tower" || lm) { const m = rich ? 2.2 : 1;
        if (r() < 0.5 * m) { const t0 = -10 + r() * 5, nb = rich ? 4 : 2 + (r() < 0.5 ? 1 : 0); for (let q = 0; q < nb; q++) curb("parcmetre", t0 + q * 6 + (r() - 0.5) * 0.3, inw); }
        if (!binSide.has(i + "," + j + "," + si) && r() < 0.35 * m) curb("poubelle", (r() - 0.5) * 24, r() * 6.283);
        if (r() < 0.16 * m) curb("journaux", (r() < 0.5 ? -1 : 1) * (5 + r() * 8), inw);
        if (r() < 0.12 * m) curb("boite", (r() - 0.5) * 26, inw + (r() - 0.5) * 0.12);
        if (r() < 0.09 * m) curb("cabine", (r() - 0.5) * 20, inw);
        if (r() < 0.22 * m) { const t0 = (r() - 0.5) * 18; curb("jardiniere", t0 - 2.3, lng); curb("jardiniere", t0 + 2.3, lng + PI); }
        return; }
      if (zone === "houses") { if (r() < 0.42) curb("boite", (r() < 0.5 ? -8 : 8) + (r() - 0.5) * 3, inw); if (r() < 0.22) curb("poubelle", (r() - 0.5) * 22, r() * 6.283); return; }
      if (zone === "park") { if (r() < 0.75) { const [x, z] = along(r() < 0.5 ? -2.5 : 2.5, 3.45); put("poubelle", x, z, r() * 6.283); }   /* à l'entrée de l'allée, au ras de la pelouse */
        if (r() < 0.4) { const [x, z] = along((r() < 0.5 ? -1 : 1) * (6 + r() * 5), K.velos.off); put("velos", x, z, lng + (r() < 0.5 ? PI : 0)); } return; }
      if (zone === "parking") { if (r() < 0.55) { const t0 = -4 + (r() - 0.5) * 6; curb("parcmetre", t0, inw); curb("parcmetre", t0 + 8, inw); } if (r() < 0.25) curb("poubelle", (r() - 0.5) * 22, r() * 6.283); return; }
      if (zone === "construction") { const a = 5 + r() * 6, b = -(5 + r() * 6); { const [x, z] = along(a, K.barrieres.off); put("barrieres", x, z, out + (r() - 0.5) * 0.2); } if (r() < 0.7) { const [x, z] = along(b, K.barrieres.off); put("barrieres", x, z, out + (r() - 0.5) * 0.2); }
        if (r() < 0.6) { const [x, z] = along((r() - 0.5) * 5, K.benne.off); put("benne", x, z, out); } }
    });
    if (zone === "parking") { const qx = r() < 0.5 ? -1 : 1, qz = r() < 0.5 ? -1 : 1;   /* coins du parking, hors des places : benne d'un côté, vélos de l'autre */
      if (r() < 0.8) put("benne", cx + qx * 14.2, cz + qz * 14.9, qz > 0 ? PI : 0, 0.31);
      if (r() < 0.7) put("velos", cx - qx * 13.4, cz + qz * 14.7, PI / 2, 0.31); } };
  for (let i = 0; i < NB; i++) for (let j = 0; j < NB; j++) { if (j === RIVER_J) continue; const key = i + "," + j, lm = LM_BLOCKS[key], zone = ZONES.get(key); if (lm) block(i, j, "", lm); else if (zone && zone !== "hospital") block(i, j, zone, ""); }
  LP1.n = n; return 1; }
