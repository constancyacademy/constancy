#!/usr/bin/env python3
# • Graphiste · LR7 · Les quatre boutiques « Varente », « Livoro », « Alterra » et « Velox » (pied des tours) en vraies pièces : même méthode que LR6, dans la même enveloppe de mémoire.
# Demande de Thomas du 23.12.2026 : « Aucune image collée sur les tours ni sur les boutiques, tout est en vrai relief, avec des gens qui bougent dedans ». Ligne IMG1 du registre (27.12.2026).
# usage : python3 tools/patch_graphiste_lr7.py index.html   (après tools/patch_graphiste_lr6.py)
# Pièces modelées et éclairées dans Blender (tools/graphiste_lr6/luxe.py), robes, sacs, montres et baskets découpés dans la peinture d'origine (decoupe2.py), rangés par planche2.py.
# Mémoire : une planche en plus (assets/lr6/luxe.webp, « _tel » sur téléphone), quatre images de LR1 en moins (relief et décor des deux bandes, chargées seulement si une planche manque ou avec le témoin). Les clients de Livoro et de Velox sont ceux de la planche « boutiques », déjà chargée.
# 0 dessin et 0 triangle en plus. Témoin : ?lr7=0 remet ces quatre boutiques comme avant (LR1). ?lr6=0 coupe aussi LR7. Au-delà de 55 à 85 m : la photo d'origine.
# Rejouable (« déjà posé »). Ne touche ni à GAME_V, ni au marbre, aux enseignes, aux appliques et aux cadres peints, ni à l'image des trois boutiques de LR6.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
if "/* LR7:debut */" in s:
    print("LR7 : déjà posé"); sys.exit(0)
def pose(a, b):
    global s
    assert s.count(a) == 1, "LR7 : ancre introuvable ou multiple (%d) : %s" % (s.count(a), a[:90])
    s = s.replace(a, b)

# 1. les quatre pièces
pose("/* LR6:fin */", r'''/* LR6:fin */
/* LR7:debut */
/* • Graphiste · LR7 · Varente, Livoro, Alterra et Velox en vraies pièces (tools/patch_graphiste_lr7.py, tools/graphiste_lr6/luxe.py). ?lr7=0 : ces boutiques comme avant. */
const LR7 = { on: LR6.on && !/[?&]lr7=0(&|$)/.test(location.search), K: { value: new THREE.Vector4(0, 1, 1.45, 1) }, A: { value: null } };   /* K : comme LR6.K, le dernier nombre dit « bande des tours » */
const LR7_FRAG_PIECE = `
            LCX0 = -0.8; LCX1 = 2.4;   /* la vitre va de 0 à 1,60 m */
            float lgd = max(lDist * 4.3 / abs(lHh), 0.5), qx = uf * 1024.0, qy = vUv.y * 512.0; vec2 lcs = vec2(8.815, 4.3);
            vec2 qv = sid < 0.5 ? vec2(48.0, 235.0) : (sid < 1.5 ? vec2(301.0, 485.0) : (sid < 2.5 ? vec2(548.0, 732.0) : vec2(795.0, 976.0)));   /* bords de la vitre dans la peinture (1024 × 512) */
            vec2 g = (P0 - vec2(qv.x / 1024.0, uLrG.y)) * lcs, kk = vec2(kT.x * 2.05, kT.y);
            lcDx = lgx * lcs; lcDy = lgy * lcs; lcAcc = vec4(0.0);
            float sd = floor(vLrW.x / 56.0) * 3.1 + floor(vLrW.z / 56.0) * 7.7 + tile * 1.37 + sid * 5.3 + floor(lN.x * 1.5 + 0.5) * 2.0 + floor(lN.z * 1.5 + 0.5) * 4.0 + 1.9, ph = lrH(sd), tt = uLrT;
            /* le cadre noir et ses deux montants (aucun chez Livoro) */
            vec4 qm = sid < 0.5 ? vec4(90.0, 95.0, 198.0, 203.0) : (sid < 1.5 ? vec4(-90.0) : (sid < 2.5 ? vec4(590.0, 595.0, 690.0, 694.5) : vec4(829.5, 834.5, 932.0, 938.0)));
            float qk = kk.x * 116.2, qky = kk.y * 119.1, qpx = max(length(vec2(lgx.x, lgy.x)) * 1024.0, 0.5), qpy = max(length(vec2(lgx.y, lgy.y)) * 512.0, 0.5);
            float lcF = max(lcBarre(qx, qk, qv.x - 30.0, qv.x, qpx), lcBarre(qx, qk, qv.y, qv.y + 30.0, qpx));
            if (sid < 0.5 || sid > 1.5) lcF = max(lcF, max(lcBarre(qx, qk, qm.x, qm.y, qpx), lcBarre(qx, qk, qm.z, qm.w, qpx)));
            lcF = max(lcF, max(lcBarre(qy, qky, 372.5, 410.0, qpy), lcBarre(qy, qky, -20.0, 33.0, qpy)));
            float lcE = lcF * (1.0 - max(max(step(qm.x, qx) * step(qx, qm.y), step(qm.z, qx) * step(qx, qm.w)), max(step(qx, qv.x) + step(qv.y, qx), step(qy, 33.0) + step(372.5, qy))));   /* le chant, éclairé par la pièce */
            if (mod(tile, 2.0) > 0.5 && (sid < 1.5 || sid > 2.5)) { g.x = LCX0 + LCX1 - g.x; kk.x = -kk.x; lcDx.x = -lcDx.x; lcDy.x = -lcDy.x; }   /* une rangée sur deux en miroir, sauf les cadrans des montres */
            /* plans rognés de 3 points : rien ne déborde des cases voisines */ const vec2 LCL = vec2(1024.0, 1664.0); const vec4 LQP = vec4(226.0, 682.0, 113.0, 133.0), LQM = vec4(0.0, 682.0, 113.0, 133.0), LQB = vec4(113.0, 682.0, 113.0, 133.0);   /* plafond, sol de marbre, parquet */
            lcPasse(g, kk, 0.28, lgd, sd, sd, ph);   /* deux clients par vitrine, décalés d'un quart de tour : quand l'un sort du cadre, l'autre est au milieu */
            if (sid < 0.5) {          /* Varente, les robes */
              lcPlan(uLcA, LCL, g, kk, 0.42, lgd, vec2(0.19, 0.74), vec2(0.4643, 1.0343), vec4(846.0, 1139.0, 78.0, 174.0));
              lcPlan(uLcA, LCL, g, kk, 0.70, lgd, vec2(0.84, 0.97), vec2(1.4807, 1.9207), vec4(3.0, 1139.0, 226.0, 293.0));
              lcPasse(g, kk, 1.0, lgd, sd, sd + 11.0, ph + 0.25);
              lcPlan(uLcA, LCL, g, kk, 2.0, lgd, vec2(0.88, 2.62), vec2(0.8585, 1.0585), vec4(846.0, 1319.0, 124.0, 153.0));
              lcAnim(uLcA, LCL, g, kk, 3.1, lgd, vec2(1.0, 0.90), vec2(1.44, 1.8), vec4(0.0, 816.0, 128.0, 160.0), 8.0, mod(tt * 2.4 + ph * 8.0, 8.0));
              lcBoite(uLcA, LCL, g, kk, lgd, vec4(0.0, 0.0, 341.0, 341.0), vec4(341.0, 341.0, 341.0, 237.0), 1.0, vec4(341.0, 341.0, 341.0, 237.0), LQM, LQP);
            } else if (sid < 1.5) {   /* Livoro, les sacs */
              lcPlan(uLcA, LCL, g, kk, 0.65, lgd, vec2(0.79, 1.14), vec2(1.4989, 2.2389), vec4(235.0, 1139.0, 219.0, 327.0));
              lcPasse(g, kk, 1.0, lgd, sd, sd + 11.0, ph + 0.25);
              lcAnim(uLcB, LCB, g, kk, 2.45, lgd, vec2(0.9, 0.90), vec2(1.44, 1.8), vec4(0.0, 714.0, 128.0, 160.0), 8.0, mod(tt * 2.5 + ph * 8.0, 8.0));
              lcPlan(uLcA, LCL, g, kk, 3.0, lgd, vec2(0.55, 0.66), vec2(1.8898, 1.3099), vec4(602.0, 1479.0, 226.0, 157.0));
              lcBoite(uLcA, LCL, g, kk, lgd, vec4(341.0, 0.0, 341.0, 341.0), vec4(682.0, 341.0, 341.0, 237.0), 1.0, vec4(682.0, 341.0, 341.0, 237.0), LQM, LQP);
            } else if (sid < 2.5) {   /* Alterra, les montres */
              lcPlan(uLcA, LCL, g, kk, 0.45, lgd, vec2(0.825, 0.66), vec2(1.5590, 1.3590), vec4(3.0, 1439.0, 228.0, 199.0));
              lcPlan(uLcA, LCL, g, kk, 0.95, lgd, vec2(0.86, 1.11), vec2(0.6392, 2.1991), vec4(602.0, 1139.0, 94.0, 323.0));
              lcPasse(g, kk, 1.0, lgd, sd, sd + 11.0, ph + 0.25);
              lcAnim(uLcA, LCL, g, kk, 2.3, lgd, vec2(0.75, 0.90), vec2(1.44, 1.8), vec4(0.0, 976.0, 128.0, 160.0), 8.0, mod(tt * 2.3 + ph * 8.0, 8.0));
              lcPlan(uLcA, LCL, g, kk, 3.1, lgd, vec2(1.05, 0.66), vec2(1.8876, 1.3077), vec4(237.0, 1479.0, 216.0, 150.0));
              lcBoite(uLcA, LCL, g, kk, lgd, vec4(682.0, 0.0, 341.0, 341.0), vec4(341.0, 578.0, 341.0, 237.0), 1.0, vec4(341.0, 578.0, 341.0, 237.0), LQB, LQP);
            } else {                  /* Velox, les baskets */
              lcPlan(uLcA, LCL, g, kk, 0.50, lgd, vec2(1.45, 1.0), vec2(0.9583, 2.0184), vec4(702.0, 1139.0, 138.0, 291.0));
              lcPlan(uLcA, LCL, g, kk, 0.70, lgd, vec2(0.76, 1.22), vec2(0.8428, 2.4228), vec4(460.0, 1139.0, 136.0, 391.0));
              lcPasse(g, kk, 1.0, lgd, sd, sd + 11.0, ph + 0.25);
              lcPlan(uLcA, LCL, g, kk, 2.7, lgd, vec2(0.85, 0.34), vec2(1.5107, 0.6709), vec4(834.0, 1479.0, 184.0, 82.0));
              lcAnim(uLcB, LCB, g, kk, 3.4, lgd, vec2(0.9, 0.90), vec2(1.44, 1.8), vec4(0.0, 874.0, 128.0, 160.0), 8.0, mod(tt * 2.6 + ph * 8.0, 8.0));
              lcBoite(uLcA, LCL, g, kk, lgd, vec4(0.0, 341.0, 341.0, 341.0), vec4(682.0, 578.0, 341.0, 237.0), 1.0, vec4(682.0, 578.0, 341.0, 237.0), LQB, LQP);
            }
            lcAcc.rgb = mix(lcAcc.rgb, vec3(0.045, 0.042, 0.042) + lcE * vec3(0.12, 0.08, 0.05), lcF); lMode = 3;
`;
/* LR7:fin */''')
pose("const float LCX0 = -0.35, LCX1 = 3.22, LCD = 4.6, LCH = 3.2;", "float LCX0 = -0.35, LCX1 = 3.22; const float LCD = 4.6, LCH = 3.2;")
pose("else if (uLcK.x > 0.5) {${LR6_FRAG_PIECE}", "else if (uLcK.x > 0.5) { if (uLcK.w > 0.5) {${LR7_FRAG_PIECE}            } else {${LR6_FRAG_PIECE}            }\n")
pose("r0.b = q.y > 15.0 && q.y < 548.0 &&", "if (uLcK.w > 0.5) r0.b = q.y > 49.5 && q.y < 558.75 && ((q.x > 72.0 && q.x < 352.5) || (q.x > 451.5 && q.x < 727.5) || (q.x > 822.0 && q.x < 1098.0) || (q.x > 1192.5 && q.x < 1464.0)) ? 1.0 : 0.0; else r0.b = q.y > 15.0 && q.y < 548.0 &&")

pose("/* un montant de la devanture, de a à b", '''/* LR7 : un client qui passe derrière la vitre · trajet court, donc toujours dans le cadre ou presque · se = graine du personnage */
void lcPasse(vec2 g, vec2 k, float z, float gd, float sd, float se, float ph) {
  if (uLrK.w < 0.5 || lcAcc.a > 0.985) return;
  float h1 = lrH(sd * 1.7 + 3.0), hh = 1.72 + 0.12 * lrH(se * 1.7 + 5.0), sp = 0.5 + 0.12 * h1, s2 = fract(uLrT * sp / 2.9 + ph) * 2.0; bool fw = s2 < 1.0;
  vec2 e = vec2((g.x + k.x * z - mix(0.08, 1.53, fw ? s2 : 2.0 - s2)) / (hh * uLrA.w) + 0.5, (g.y + k.y * z) / hh); if (e.x <= 0.0 || e.x >= 1.0 || e.y <= 0.0 || e.y >= 1.0) return;
  float fr = floor(mod((uLrT * sp / (0.8 * hh) + ph) * uLrA.x, uLrA.x)), ch = min(floor(lrH(se * 3.7) * uLrA.y), uLrA.y - 1.0);
  vec2 m = vec2(0.6 / (uLrA.w * uLrA.x), 0.6 / uLrA.y) * (1.0 + z / gd) / hh;   /* finesse donnée à la main : aucun trait au bord d'une case */
  vec4 c = textureGrad(uLrP, vec2((fr + (fw ? e.x : 1.0 - e.x)) / uLrA.x, 1.0 - (ch + 1.0 - e.y) / uLrA.y), lcDx * m, lcDy * m); float ca = smoothstep(0.3, 0.7, c.a); lcAcc += (1.0 - lcAcc.a) * vec4((c.rgb * 1.12 + 0.02) * vec3(1.0, 0.9, 0.79) * ca, ca); }
/* un montant de la devanture, de a à b''')

# 2. uniformes et chargement : une planche en plus, quatre images de LR1 en moins
pose("LR6.K.value.y = 1 - 0.8 * nightK;", "LR6.K.value.y = LR7.K.value.y = 1 - 0.8 * nightK;")
pose('uLcA: LR6.A, uLcB: LR6.B, uLcK: k === "shopRow" ? LR6.K : { value: new THREE.Vector4(0, 1, 1, 0) }', 'uLcA: k === "shopRow" ? LR6.A : LR7.A, uLcB: LR6.B, uLcK: k === "shopRow" ? LR6.K : LR7.K')
pose('uLrR: { value: ld("assets/lr1/" + d.f + "_relief.webp", true, true) }, uLrF: { value: LR6.on && k === "shopRow" ? P :', 'uLrR: { value: vrai(k) ? P : ld("assets/lr1/" + d.f + "_relief.webp", true, true) }, uLrF: { value: vrai(k) ? P :')
a = s.index("    LR6.A.value = LR6.B.value = P; if (LR6.on) {"); b = s.index("    for (const k in LR1.def) {", a)
s = s[:a] + """    LR6.A.value = LR6.B.value = LR7.A.value = P; const vrai = k => k === "shopRow" ? LR6.on : LR7.on;   /* bande en vraies pièces : ni relief ni décor de LR1 à charger */
    if (LR6.on) { const ko = {}, F = [["cafe", LR6.A], ["boutiques", LR6.B]]; if (LR7.on) F.push(["luxe", LR7.A]); let n = F.length;
      const secours = k => { const u = DM[k].userData.lr1, f = "assets/lr1/" + LR1.def[k].f; u.uLrR.value = ld(f + "_relief.webp", true, true); u.uLrF.value = ld(f + "_fond.jpg", true, true); };   /* une planche manque : la bande redevient celle de LR1 */
      const fin = () => { if (!--n) { if (ko.cafe || ko.boutiques) { LR6.on = false; secours("shopRow"); } else LR6.K.value.x = 1; if (LR7.on) { if (ko.luxe || ko.boutiques) { LR7.on = false; secours("shopRow2"); } else LR7.K.value.x = 1; } } if (!--left) done(); };
      for (const [f, u] of F) { left++; u.value = TL.load("assets/lr6/" + f + (typeof PHONE !== "undefined" && PHONE ? "_tel" : "") + ".webp", fin, undefined, () => { ko[f] = 1; fin(); }); u.value.wrapS = u.value.wrapT = THREE.ClampToEdgeWrapping; u.value.anisotropy = 4; } }
""" + s[b:]
open(p, "w", encoding="utf-8").write(s)
print("LR7 : posé · témoin ?lr7=0")
