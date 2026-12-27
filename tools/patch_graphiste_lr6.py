#!/usr/bin/env python3
# • Graphiste · LR6 · Les trois boutiques « Palm Brew Café », « Luma Atelier » et « Sole Gallery » en vraies pièces : derrière la vitre, la photo est remplacée par une pièce modelée en 3D.
# Demande de Thomas du 23.12.2026 : « les boutiques où ce sont de simples images qui sont collées sur les immeubles […] Ça doit être du relief. On doit avoir des gens qui bougent dedans ». Ligne IMG1 du registre (27.12.2026).
# usage : python3 tools/patch_graphiste_lr6.py index.html   (après LR1 et LR1 sur téléphone, déjà dans le jeu depuis la V310.323)
# Comment : chaque pièce (murs, sol, plafond, meubles, clients, vendeurs) est modelée et éclairée dans Blender (tools/graphiste_lr6/cafe.py et boutiques.py),
#   puis rendue par plans. Le shader des vitrines (LR1) suit le vrai rayon du joueur dans une boîte de 4,60 m de fond et traverse ces plans à leur vraie profondeur, du plus proche au plus lointain.
#   Les clients discutent, les vendeurs travaillent (8 images fondues l'une dans l'autre), un passant traverse la salle (planche de LR1).
# 0 dessin et 0 triangle en plus. Deux images : assets/lr6/cafe.webp et boutiques.webp (« _tel » sur téléphone), chargées après l'entrée en jeu à la place de assets/lr1/vitrine1_fond.jpg, qui ne sert plus que si elles manquent.
# Témoin : ?lr6=0 remet les boutiques de LR1, ces deux images ne sont pas chargées. Au-delà de 55 à 85 m : la photo d'origine, comme avant.
# Rejouable (« déjà posé »). Ne touche ni à GAME_V, ni aux enseignes, stores et cadres peints, ni à l'autre bande (VARENTE, LIVORO, ALTERRA, VELOX).
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
if "/* LR6:debut */" in s:
    print("LR6 : déjà posé"); sys.exit(0)
def pose(a, b):
    global s
    assert s.count(a) == 1, "LR6 : ancre introuvable ou multiple (%d) : %s" % (s.count(a), a[:90])
    s = s.replace(a, b)

# 1. réglages et texte du shader
pose("const LR1_FRAG_HEAD = `", r'''/* LR6:debut */
/* • Graphiste · LR6 · Café, vêtements et baskets en vraies pièces (tools/patch_graphiste_lr6.py, tools/graphiste_lr6/). ?lr6=0 : les boutiques de LR1. */
const LR6 = { on: !/[?&]lr6=0(&|$)/.test(location.search), K: { value: new THREE.Vector4(0, 1, 1.45, 0) },   /* K : 1 quand les images sont là, part de la lumière de la rue (moindre la nuit : la pièce a ses propres lampes), force des lampes */
  A: { value: null }, B: { value: null } };   /* planche du café, planche des deux autres boutiques */
const LR6_FRAG_HEAD = `
uniform sampler2D uLcA; uniform sampler2D uLcB; uniform vec4 uLcK;
const vec2 LCA = vec2(1024.0, 2048.0), LCB = vec2(1024.0, 1440.0);   /* tailles nominales des planches (celles du téléphone gardent les mêmes proportions) */
const float LCX0 = -0.35, LCX1 = 3.22, LCD = 4.6, LCH = 3.2;         /* la pièce, en mètres : murs, profondeur, plafond */
vec4 lcAcc; vec2 lcDx, lcDy;   /* couleur accumulée (déjà multipliée par l'opacité) et opacité · taille d'un pixel sur la vitre, en mètres de la pièce */
/* un plan debout à la profondeur z : g = point de la vitre, k = pente du rayon, gd = distance de l'œil à la vitre, c = centre, d = taille (m), q = coin haut gauche et taille dans la planche */
void lcPlan(sampler2D T, vec2 TS, vec2 g, vec2 k, float z, float gd, vec2 c, vec2 d, vec4 q) {
  if (lcAcc.a > 0.985) return; vec2 e = (g + k * z - c) / d + 0.5; if (e.x <= 0.0 || e.x >= 1.0 || e.y <= 0.0 || e.y >= 1.0) return;
  vec2 m = q.zw / d * (1.0 + z / gd) / TS;
  vec4 t = textureGrad(T, vec2(q.x + e.x * q.z, TS.y - q.y - (1.0 - e.y) * q.w) / TS, lcDx * m, lcDy * m); lcAcc += (1.0 - lcAcc.a) * vec4(t.rgb * t.a, t.a); }
/* un plan animé : 8 images, n par ligne, fondues l'une dans l'autre · f = instant (0 à 8) */
void lcAnim(sampler2D T, vec2 TS, vec2 g, vec2 k, float z, float gd, vec2 c, vec2 d, vec4 q, float n, float f) {
  if (lcAcc.a > 0.985) return; vec2 e = (g + k * z - c) / d + 0.5; if (e.x <= 0.0 || e.x >= 1.0 || e.y <= 0.0 || e.y >= 1.0) return;
  vec2 m = q.zw / d * (1.0 + z / gd) / TS, a = lcDx * m, b = lcDy * m, o = vec2(q.x + e.x * q.z, TS.y - q.y - (1.0 - e.y) * q.w);
  float i0 = min(floor(f), 7.0), i1 = mod(i0 + 1.0, 8.0), w = smoothstep(0.0, 1.0, f - i0);
  vec4 t0 = textureGrad(T, (o + vec2(mod(i0, n) * q.z, -floor(i0 / n) * q.w)) / TS, a, b), t1 = textureGrad(T, (o + vec2(mod(i1, n) * q.z, -floor(i1 / n) * q.w)) / TS, a, b);
  t0.rgb *= t0.a; t1.rgb *= t1.a; lcAcc += (1.0 - lcAcc.a) * mix(t0, t1, w); }
/* un client qui traverse la salle d'un mur à l'autre (planche des passants de LR1) */
void lcMarche(vec2 g, vec2 k, float z, float sd, float ph) {
  if (uLrK.w < 0.5 || lcAcc.a > 0.985) return;
  float h1 = lrH(sd * 1.7 + 3.0), hh = 1.68 + 0.14 * h1, sp = 0.62 + 0.2 * h1, s2 = fract(uLrT * sp / 6.4 + ph) * 2.0; bool fw = s2 < 1.0;
  vec2 e = vec2((g.x + k.x * z - mix(LCX0 + 0.45, LCX1 - 0.45, fw ? s2 : 2.0 - s2)) / (hh * uLrA.w) + 0.5, (g.y + k.y * z) / hh); if (e.x <= 0.0 || e.x >= 1.0 || e.y <= 0.0 || e.y >= 1.0) return;
  float fr = floor(mod((uLrT * sp / (0.8 * hh) + ph) * uLrA.x, uLrA.x)), ch = min(floor(lrH(sd * 3.7) * uLrA.y), uLrA.y - 1.0);
  vec4 c = texture2D(uLrP, vec2((fr + (fw ? e.x : 1.0 - e.x)) / uLrA.x, 1.0 - (ch + 1.0 - e.y) / uLrA.y), -1.0); float ca = smoothstep(0.3, 0.7, c.a); lcAcc += (1.0 - lcAcc.a) * vec4(c.rgb * vec3(0.86, 0.74, 0.62) * ca, ca); }
/* un montant de la devanture, de a à b, épais de 7 cm : on voit son chant de biais · rend l'opacité */
float lcBarre(float x, float kx, float a, float b, float px) { float y = x + kx * 0.07; return clamp(0.5 - max(min(x, y) - b, a - max(x, y)) / px, 0.0, 1.0); }
/* la boîte : fond, mur de gauche, mur de droite, sol, plafond · gm = 1 : le mur de gauche est le miroir de celui de droite */
void lcBoite(sampler2D T, vec2 TS, vec2 g, vec2 k, float gd, vec4 qf, vec4 qg, float gm, vec4 qd, vec4 qs, vec4 qp) {
  if (lcAcc.a > 0.985) return;
  float zx = abs(k.x) > 1e-4 ? ((k.x > 0.0 ? LCX1 : LCX0) - g.x) / k.x : 1e9, zy = abs(k.y) > 1e-4 ? ((k.y > 0.0 ? LCH : 0.0) - g.y) / k.y : 1e9, z = max(min(LCD, min(zx, zy)), 0.0);
  vec2 h = g + k * z, w = vec2(LCX1 - LCX0, LCH), e, d, gx, gy; vec4 q; float f = 1.0 + z / gd, m = max(length(lcDx), length(lcDy)) * f, p = z / LCD;
  if (z >= LCD) { q = qf; e = vec2((h.x - LCX0) / w.x, 1.0 - h.y / LCH); d = w; gx = lcDx * f; gy = lcDy * f; }
  else if (zx < zy) { bool r = k.x > 0.0; q = r ? qd : qg; e = vec2(r || gm > 0.5 ? 1.0 - p : p, 1.0 - h.y / LCH); d = vec2(LCD, LCH); gx = vec2(m / max(abs(k.x), 0.2), 0.0); gy = vec2(0.0, m); }
  else { bool s = k.y < 0.0; q = s ? qs : qp; e = vec2((h.x - LCX0) / w.x, s ? 1.0 - p : p); d = vec2(w.x, LCD); gx = vec2(m, 0.0); gy = vec2(0.0, m / max(abs(k.y), 0.2)); }
  vec2 x = clamp(q.xy + e * q.zw, q.xy + 2.0, q.xy + q.zw - 2.0), n = q.zw / d / TS;
  lcAcc += (1.0 - lcAcc.a) * vec4(textureGrad(T, vec2(x.x, TS.y - x.y) / TS, gx * n, gy * n).rgb, 1.0); }
`;
const LR6_FRAG_PIECE = `
            float lgd = max(lDist * 4.3 / abs(lHh), 0.5); vec2 lcs = vec2(8.815, 4.3), g = (P0 - vec2(sid < 0.5 ? 0.0 : (sid < 1.5 ? 0.345 : 0.693), uLrG.y)) * lcs, kk = vec2(kT.x * 2.05, kT.y);
            lcDx = lgx * lcs; lcDy = lgy * lcs; lcAcc = vec4(0.0);
            float sd = floor(vLrW.x / 56.0) * 3.1 + floor(vLrW.z / 56.0) * 7.7 + tile * 1.37 + sid * 5.3 + floor(lN.x * 1.5 + 0.5) * 2.0 + floor(lN.z * 1.5 + 0.5) * 4.0, ph = lrH(sd), tt = uLrT;   /* que des entiers : la graine est la même sur toute la vitrine */
            /* le cadre noir : montants, traverses et poignée de la porte, à leur place dans la peinture (en pixels d'une peinture de 1536 × 768) */
            vec4 qv = sid < 0.5 ? vec4(9.0, 458.0, 300.0, 315.0) : (sid < 1.5 ? vec4(546.0, 998.0, 704.0, 716.0) : vec4(1087.0, 1528.0, 1190.0, 1203.0));   /* bords de la vitre, premier montant */
            vec4 qp = sid < 0.5 ? vec4(458.0, 470.0, 315.0, 458.0) : (sid < 1.5 ? vec4(838.0, 857.0, 716.0, 838.0) : vec4(1337.0, 1354.0, 1203.0, 1337.0));    /* second montant, porte */
            float qx = uf * 1536.0, qy = vUv.y * 768.0, qk = kk.x * 174.2, qky = kk.y * 178.6, qpx = max(length(vec2(lgx.x, lgy.x)) * 1536.0, 0.75), qpy = max(length(vec2(lgx.y, lgy.y)) * 768.0, 0.75);
            float lcF = max(max(lcBarre(qx, qk, qv.x - 40.0, qv.x, qpx), lcBarre(qx, qk, qv.y, qv.y + 40.0, qpx)), max(lcBarre(qx, qk, qv.z, qv.w, qpx), lcBarre(qx, qk, qp.x, qp.y, qpx)));
            lcF = max(lcF, max(lcBarre(qy, qky, 548.0, 600.0, qpy), lcBarre(qy, qky, -30.0, 15.0, qpy)));
            float lcE = lcF * (1.0 - max(max(step(qv.z, qx) * step(qx, qv.w), step(qp.x, qx) * step(qx, qp.y)), max(step(qx, qv.x) + step(qv.y, qx), step(qy, 15.0) + step(548.0, qy))));   /* le chant, éclairé par la pièce */
            if (qx > qp.z && qx < qp.w) lcF = max(lcF, max(lcBarre(qy, qky, -30.0, 31.0, qpy), lcBarre(qy, qky, 536.0, 600.0, qpy)));
            float qh = sid < 0.5 ? 324.0 : qp.w - 8.0; lcF = max(lcF, clamp(0.5 - (abs(qx - qh) - 3.0) / qpx, 0.0, 1.0) * clamp(0.5 - (abs(qy - 250.0) - 58.0) / qpy, 0.0, 1.0));
            if (mod(tile, 2.0) > 0.5) { g.x = LCX0 + LCX1 - g.x; kk.x = -kk.x; lcDx.x = -lcDx.x; lcDy.x = -lcDy.x; }   /* une rangée sur deux est agencée en miroir */
            if (sid < 0.5) {          /* le café */
              lcAnim(uLcA, LCA, g, kk, 1.0, lgd, vec2(0.82, 0.70), vec2(2.0, 1.5), vec4(0.0, 1024.0, 256.0, 192.0), 4.0, mod(tt * 2.6 + ph * 8.0, 8.0));
              lcPlan(uLcA, LCA, g, kk, 1.0, lgd, vec2(0.82, 2.575), vec2(0.741, 1.25), vec4(896.0, 712.0, 128.0, 216.0));
              lcAnim(uLcA, LCA, g, kk, 2.1, lgd, vec2(2.22, 0.70), vec2(2.0, 1.5), vec4(0.0, 1408.0, 256.0, 192.0), 4.0, mod(tt * 2.3 + ph * 5.0 + 3.0, 8.0));
              lcPlan(uLcA, LCA, g, kk, 2.1, lgd, vec2(2.22, 2.66), vec2(0.6, 1.08), vec4(896.0, 712.0, 128.0, 216.0));
              lcMarche(g, kk, 2.65, sd, ph);
              lcPlan(uLcA, LCA, g, kk, 3.15, lgd, vec2(0.82, 0.80), vec2(2.4, 1.6), vec4(0.0, 459.0, 480.0, 320.0));
              lcPlan(uLcA, LCA, g, kk, 3.75, lgd, vec2(2.73, 0.58), vec2(1.2, 1.2), vec4(0.0, 779.0, 224.0, 224.0));
              lcAnim(uLcA, LCA, g, kk, 4.05, lgd, vec2(0.62 + 0.42 * sin(tt * 0.37 + ph * 6.0), 1.32), vec2(0.96, 1.2), vec4(0.0, 1792.0, 128.0, 160.0), 8.0, mod(tt * 2.1 + ph * 3.0, 8.0));
              lcBoite(uLcA, LCA, g, kk, lgd, vec4(0.0, 0.0, 512.0, 459.0), vec4(512.0, 0.0, 512.0, 356.0), 0.0, vec4(512.0, 356.0, 512.0, 356.0), vec4(512.0, 712.0, 240.0, 310.0), vec4(752.0, 712.0, 144.0, 186.0));
            } else if (sid < 1.5) {   /* les vêtements */
              lcPlan(uLcB, LCB, g, kk, 0.68, lgd, vec2(0.54, 1.04), vec2(1.54, 2.08), vec4(0.0, 1034.0, 292.0, 394.0));
              lcPlan(uLcB, LCB, g, kk, 0.68, lgd, vec2(2.27, 1.04), vec2(1.04, 2.08), vec4(292.0, 1034.0, 197.0, 394.0));
              lcMarche(g, kk, 1.6, sd, ph);
              lcPlan(uLcB, LCB, g, kk, 2.35, lgd, vec2(1.35, 0.72), vec2(1.0, 1.5), vec4(896.0, 495.0, 120.0, 180.0));
              lcPlan(uLcB, LCB, g, kk, 2.35, lgd, vec2(1.35, 2.72), vec2(0.7, 0.96), vec4(639.0, 1154.0, 132.0, 181.0));
              lcAnim(uLcB, LCB, g, kk, 3.35, lgd, vec2(1.85, 0.90), vec2(1.44, 1.8), vec4(0.0, 714.0, 128.0, 160.0), 8.0, mod(tt * 2.4 + ph * 8.0, 8.0));
              lcBoite(uLcB, LCB, g, kk, lgd, vec4(0.0, 0.0, 448.0, 402.0), vec4(0.0, 402.0, 448.0, 312.0), 1.0, vec4(0.0, 402.0, 448.0, 312.0), vec4(896.0, 165.0, 128.0, 165.0), vec4(896.0, 0.0, 128.0, 165.0));
            } else {                  /* les baskets */
              lcPlan(uLcB, LCB, g, kk, 1.1, lgd, vec2(0.68, 0.66), vec2(0.66, 1.36), vec4(489.0, 1034.0, 150.0, 309.0));
              lcPlan(uLcB, LCB, g, kk, 1.35, lgd, vec2(2.15, 0.29), vec2(0.88, 0.62), vec4(639.0, 1034.0, 170.0, 120.0));
              lcMarche(g, kk, 2.0, sd, ph);
              lcPlan(uLcB, LCB, g, kk, 2.7, lgd, vec2(1.57, 0.34), vec2(1.24, 0.72), vec4(809.0, 1034.0, 190.0, 110.0));
              lcAnim(uLcB, LCB, g, kk, 3.35, lgd, vec2(1.3, 0.90), vec2(1.44, 1.8), vec4(0.0, 874.0, 128.0, 160.0), 8.0, mod(tt * 2.5 + ph * 8.0, 8.0));
              lcBoite(uLcB, LCB, g, kk, lgd, vec4(448.0, 0.0, 448.0, 402.0), vec4(448.0, 402.0, 448.0, 312.0), 1.0, vec4(448.0, 402.0, 448.0, 312.0), vec4(896.0, 330.0, 128.0, 165.0), vec4(896.0, 0.0, 128.0, 165.0));
            }
            lcAcc.rgb = mix(lcAcc.rgb, vec3(0.05, 0.045, 0.045) + lcE * vec3(0.12, 0.08, 0.05), lcF); lMode = 3;
`;
/* LR6:fin */
const LR1_FRAG_HEAD = `''')

# 2. la pièce à la place des étapes 2 à 5 de LR1, pour les trois boutiques de cette bande
pose("          else {\n            /* 2. la pièce : sol, plafond, murs, fond */", "          else if (uLcK.x > 0.5) {${LR6_FRAG_PIECE}            float fres = pow(1.0 - clamp(-dot(lV, lN), 0.0, 1.0), 4.0); lrRef = lFade * (0.03 + 0.55 * fres);   /* LR6 : vitre */\n          }\n          else {\n            /* 2. la pièce : sol, plafond, murs, fond */")
pose('  vec4 texelColor = mapTexelToLinear(vec4(lrDay * (1.0 - lrRef), 1.0)); diffuseColor *= texelColor;', '  if (lMode == 3) { lrDay = mix(lrDay, lcAcc.rgb * uLcK.y, lFade);   /* LR6 : fondu vers la photo au loin */\n#ifdef USE_EMISSIVEMAP\n    lrNight = mix(lrNight, pow(lcAcc.rgb, vec3(1.15)) * vec3(1.0, 0.92, 0.80) * uLcK.z, lFade);\n#endif\n  }\n  vec4 texelColor = mapTexelToLinear(vec4(lrDay * (1.0 - lrRef), 1.0)); diffuseColor *= texelColor;')

pose("vec4 r0 = textureGrad(uLrR, vUv, lrx, lry);\n    if (r0.b > 0.5) {", "vec4 r0 = textureGrad(uLrR, vUv, lrx, lry);\n    if (uLcK.x > 0.5) { vec2 q = vec2(fract(vUv.x) * 1536.0, vUv.y * 768.0); r0.b = q.y > 15.0 && q.y < 548.0 && ((q.x > 9.0 && q.x < 458.0) || (q.x > 546.0 && q.x < 998.0) || (q.x > 1087.0 && q.x < 1528.0)) ? 1.0 : 0.0; }   /* LR6 : toute la vitre, montants compris */\n    if (r0.b > 0.5) {")
pose("if (rg.b < 0.5) { lUv = vec2(tile + Ig.x, Ig.y); lShade = 0.6; }", "if (rg.b < 0.5 && uLcK.x < 0.5) { lUv = vec2(tile + Ig.x, Ig.y); lShade = 0.6; }")
# 3. uniformes et chargement
pose("LR1.K.value.x = LR1.far[0];", "LR1.K.value.x = LR1.far[0]; LR6.K.value.y = 1 - 0.8 * nightK; /* LR6 */")
pose("sh.fragmentShader = LR1_FRAG_HEAD + f.replace(", "sh.fragmentShader = LR1_FRAG_HEAD + LR6_FRAG_HEAD + f.replace(")
pose("uLrK: LR1.K, uLrA: LR1.A, uLrT: LR1.T };", "uLrK: LR1.K, uLrA: LR1.A, uLrT: LR1.T, uLcA: LR6.A, uLcB: LR6.B, uLcK: k === \"shopRow\" ? LR6.K : { value: new THREE.Vector4(0, 1, 1, 0) } /* LR6 */ };")
pose('uLrF: { value: ld("assets/lr1/" + d.f + "_fond.jpg", true, true) }', 'uLrF: { value: LR6.on && k === "shopRow" ? P : ld("assets/lr1/" + d.f + "_fond.jpg", true, true) } /* LR6 : le décor reconstruit de cette bande ne sert plus */')
pose('    const P = ld("assets/lr1/passants.webp", false, false);', """    const P = ld("assets/lr1/passants.webp", false, false);
    LR6.A.value = LR6.B.value = P; if (LR6.on) { let n = 2, ko = 0; const fin = () => { if (!--n) { if (!ko) LR6.K.value.x = 1; else { LR6.on = false; DM.shopRow.userData.lr1.uLrF.value = ld("assets/lr1/vitrine1_fond.jpg", true, true); } } if (!--left) done(); };   /* LR6 : une image manque = les boutiques de LR1 */
      for (const [u, f] of [[LR6.A, "cafe"], [LR6.B, "boutiques"]]) { left++; u.value = TL.load("assets/lr6/" + f + (typeof PHONE !== "undefined" && PHONE ? "_tel" : "") + ".webp", fin, undefined, () => { ko = 1; fin(); }); u.value.wrapS = u.value.wrapT = THREE.ClampToEdgeWrapping; u.value.anisotropy = 4; } }""")
open(p, "w", encoding="utf-8").write(s)
print("LR6 : posé · témoin ?lr6=0")
