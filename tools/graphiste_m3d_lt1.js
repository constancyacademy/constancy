/* ===== • Graphiste · Modèles 3D · LT1 toits des immeubles [Rues commerçantes et Dépôt] =====
   6 modèles posés sur les toits plats existants : réservoir d'eau en bois, cheminée en briques, tour de refroidissement, antennes et paraboles, pergola de toit-terrasse, bloc de climatisation.
   ?lt1=0 coupe le lot (rien n'est chargé, rien n'est posé). Sur téléphone, rien non plus (socle M3D).
   Rien du jeu n'est retiré ni déplacé : la citerne, le bloc gris et le panneau que le jeu pose déjà restent au milieu du toit (leur centre est dans le quart central),
   chaque modèle va dans un coin et n'est posé que si sa place est hors de cette zone du milieu, sur un axe au moins : aucun recouvrement possible, même dans le pire tirage.
   Aucun obstacle ajouté : personne ne marche sur ces toits, et un cercle d'obstacle déborderait sur le trottoir d'en dessous. Tirage fixe par pâté. */
const LT1 = { n: 0, on: 0 };
LT1.on = m3dLot("lt1", lt1Build);
function lt1Build() {
  if (typeof ZONES === "undefined" || ZONES.size < 20 || typeof BLOCK_BOXES === "undefined" || !BLOCK_BOXES.size) return 0;   /* la ville n'est pas encore construite : rappelé plus tard */
  const A = "assets/3d/lt1_", PI = Math.PI;
  /* s = mètres par unité du modèle · a, b = demi-emprise au sol en mètres, le long de x et de z du modèle */
  const K = {
    reservoir: { s: 5.2, cap: 16, r: 210, a: 1.3,  b: 1.3 },
    antennes:  { s: 3.4, cap: 12, r: 200, a: 1.62, b: 1.26 },
    refroid:   { s: 2.7, cap: 16, r: 190, a: 0.88, b: 0.88 },
    pergola:   { s: 3.0, cap: 8,  r: 170, a: 1.35, b: 1.09 },
    cheminee:  { s: 2.4, cap: 24, r: 160, a: 0.65, b: 0.65 },
    clim:      { s: 2.6, cap: 20, r: 160, a: 1.3,  b: 0.5 }
  };
  for (const k in K) m3dDef("lt1_" + k, { f: A + k + ".glb", s: K[k].s, cap: K[k].cap, r: K[k].r, F: 45 });   /* vus de plus loin que le mobilier : ils dépassent des toits */
  let n = 0;
  /* un toit : centre, demi-largeurs, hauteur du dessus · mid = part du toit (depuis le centre) où le jeu a pu poser sa citerne ou son bloc gris, 0 si le toit est nu */
  const roof = (r, x0, z0, hw, hd, y, mid, fixed) => { const used = {};
    const place = (k, qx, qz, quarter) => { const d = K[k], turn = quarter % 2 === 1, ex = turn ? d.b : d.a, ez = turn ? d.a : d.b;   /* emprise une fois tourné d'un quart de tour */
      const okx = hw - 2 * ex - 0.3 >= mid * hw + (mid ? 1.35 : 0), okz = hd - 2 * ez - 0.3 >= mid * hd + (mid ? 1.35 : 0); if (!(okx || okz) || hw < ex + 0.4 || hd < ez + 0.4) return false;
      m3dAdd("lt1_" + k, x0 + qx * (hw - ex - 0.3), y, z0 + qz * (hd - ez - 0.3), quarter * PI / 2, d.s); n++; return true; };
    if (fixed) { fixed.forEach(f => place(f[0], f[1], f[2], f[3])); return; }
    const wide = hw > hd * 1.5 ? 1 : hd > hw * 1.5 ? 2 : 0;
    [[1, 1], [1, -1], [-1, 1], [-1, -1]].forEach(([qx, qz]) => { const p = r(), h = r(), q = Math.floor(r() * 4);
      if (wide) { if (p > 0.62) return;   /* grand toit : les grandes pièces vont aux deux bouts */
        const out = wide === 2 ? (qz > 0 ? 0 : 2) : (qx > 0 ? 1 : 3);   /* la pergola s'ouvre vers le bout du toit */
        if (h < 0.3 && !used.reservoir) { if (place("reservoir", qx, qz, q)) used.reservoir = 1; }
        else if (h < 0.52 && !used.antennes) { if (place("antennes", qx, qz, q)) used.antennes = 1; }
        else if (h < 0.66 && !used.pergola) { if (place("pergola", qx, qz, out)) used.pergola = 1; }
        else if (h < 0.84) place("refroid", qx, qz, q); else place("clim", qx, qz, q);
        return; }
      if (p > 0.5) return;   /* petit toit : cheminée, bloc de climatisation le long du bord, tour de refroidissement si elle tient */
      if (h < 0.4) place("cheminee", qx, qz, q); else if (h < 0.75) place("clim", qx, qz, q); else if (!place("refroid", qx, qz, q)) place("cheminee", qx, qz, q); }); };
  for (let i = 0; i < NB; i++) for (let j = 0; j < NB; j++) { if (j === RIVER_J) continue; const key = i + "," + j, r = mulberry(70001 + i * 131 + j * 17);
    if (LM_BLOCKS[key] === "depot") { const F = BLOCK - WALK * 2;   /* le Dépôt du départ : toit nu de 32 m, 4 pièces à place fixe, le réservoir du côté du carrefour du départ */
      roof(r, bC(i), bC(j), F / 2 + 0.3, F / 2 + 0.3, 10.85, 0, [["reservoir", 1, -1, 0], ["refroid", 1, 1, 0], ["antennes", -1, -1, 1], ["clim", -1, 1, 0]]); continue; }
    if (ZONES.get(key) !== "mixed") continue; const L = BLOCK_BOXES.get(key); if (!L) continue;
    for (const b of L) { if (b.length !== 5 || !(b[4] > 6)) continue; roof(r, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, (b[2] - b[0]) / 2 + 0.2, (b[3] - b[1]) / 2 + 0.2, b[4] - 3.5, 0.5, null); } }
  LT1.n = n; return 1; }
