/* ===== • Graphiste · LR1 vitrines en relief [Bandes de boutiques au pied des immeubles : vitre en retrait, pièce en volume, objets détachés du fond, personnes qui marchent] =====
   Demande de Thomas du 23.12.2026 à 09h24 : « les boutiques où ce sont de simples images qui sont collées sur les immeubles […] Ça doit être du relief. On doit avoir des gens qui bougent dedans ».
   Actif par défaut sur ordinateur (WebGL2), ?lr1=0 pour le couper. Coupé, rien n'est chargé et les deux matériaux restent ceux du jeu.
   0 dessin en plus, 0 triangle en plus : tout se passe dans le shader des deux matériaux des bandes (DM.shopRow et DM.shopRow2), posé par-dessus le crochet de la neige et le rendu LG1 LG3 LG5.
   Principe : la peinture de chaque boutique est vue par une caméra de référence placée à LR1.z0 hauteurs de bande devant sa vitre. Chaque pixel du jeu compare son vrai rayon
   au rayon de cette caméra et déplace ce qu'il lit selon la profondeur : la vitre est en retrait dans son cadre, la pièce est une boîte (sol, plafond, murs, fond), les objets proches
   de la vitre (mannequins, socles, tables du premier rang) sont des plaques planes à 3 profondeurs (texture *_relief : R = 32 × couche, G = masque, B = vitre), deux personnes marchent
   dans chaque boutique (planche passants.webp) et le décor caché par les objets vient de la texture *_fond. Vue de face, l'image d'origine est inchangée, au point près.
   De biais, l'écart au rayon de référence est adouci (tanh) : au-delà d'une trentaine de degrés la boutique garde une vue de trois quarts, nette, au lieu de s'écraser.
   Aucune marche de rayon, aucun bruit : 3 lectures de plaques au plus, donc aucun grain. Reflet du ciel sur la vitre en vue rasante. Fondu vers l'image plate entre LR1.far[0] et LR1.far[1] mètres :
   au-delà, image d'origine et coût d'origine. Aucun filtre sur l'image entière, aucun fond flouté, aucune passe de rendu en plus.
   Textures dans assets/lr1/, chargées après l'entrée en jeu (313 Ko) : vitrine1_relief.webp, vitrine1_fond.jpg, vitrine2_relief.webp, vitrine2_fond.jpg, passants.webp.
   Outils qui refont ces textures : tools/graphiste_lr1/ (profondeur.py, relief_couches.py, atlas.js, atlas_fin.py). */
const LR1 = { on: 0, rev: 2, p: 0, ok: 0, t0: 0, z0: 1.6, zmax: 1.6, far: [55, 85],
  T: { value: 0 }, K: { value: new THREE.Vector4(55, 85, 1, 1) },   /* K : début et fin du fondu (m), force (0 = image d'origine), passants (0 ou 1) */
  A: { value: new THREE.Vector4(8, 8, 0.43, 0.5) },                 /* A : images par personnage, personnages dans la planche, hauteur d'un passant (en hauteurs de bande), largeur / hauteur d'une case */
  /* par bande : G = hauteur d'œil de la peinture, sol, plafond (v, 0 en bas), nombre de boutiques · S = par boutique : mur gauche, mur droit, centre de la vitre (u du motif), profondeur de la pièce */
  def: { shopRow: { f: "vitrine1", G: [0.4531, 0.0234, 0.7695, 3], S: [[0, 0.3262, 0.1514, 0.8], [0.3262, 0.6782, 0.5024, 0.8], [0.6782, 1, 0.8506, 0.75], [2, 2, 0, 1]] },
         shopRow2: { f: "vitrine2", G: [0.4336, 0.0625, 0.7656, 4], S: [[0.04, 0.2363, 0.1382, 0.75], [0.2871, 0.4795, 0.3833, 0.45], [0.5293, 0.7217, 0.6255, 0.4], [0.7715, 0.96, 0.8657, 0.45]] } } };
(function () { try { if (!/[?&]lr1=0(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE)) LR1.on = 1; } catch (e) {} })();
const LR1_FRAG_HEAD = `
uniform sampler2D uLrR; uniform sampler2D uLrF; uniform sampler2D uLrP;
uniform vec4 uLrS[4]; uniform vec4 uLrG; uniform vec4 uLrK; uniform vec4 uLrA; uniform float uLrT;
varying vec3 vLrW; varying vec3 vLrN;
float lrH(float n) { return fract(sin(n * 12.9898) * 43758.5453); }
`;
const LR1_FRAG_MAIN = `
vec3 lrDay = vec3(1.0), lrNight = vec3(1.0); float lrRef = 0.0;
#ifdef USE_MAP
{
  const float LZ0 = ${LR1.z0.toFixed(2)}, LZM = ${LR1.zmax.toFixed(2)}, LZG = 0.045;
  vec2 lgx = dFdx(vUv), lgy = dFdy(vUv); vec3 lpx = dFdx(vLrW), lpy = dFdy(vLrW); vec2 lrx = lgx * 0.3, lry = lgy * 0.3;
  vec3 lN = normalize(vLrN); vec3 lV = vLrW - cameraPosition; float lDist = length(lV); lV /= max(lDist, 0.001);
  float lFade = uLrK.z * (1.0 - smoothstep(uLrK.x, uLrK.y, lDist));
  vec2 lUv = vUv; int lMode = 0; float lShade = 1.0; vec4 lPeep = vec4(0.0);   /* lMode : 0 image d'origine, 1 décor reconstruit, 2 passant */
  if (lFade > 0.004 && abs(lN.y) < 0.5) {
    vec4 r0 = textureGrad(uLrR, vUv, lrx, lry);
    if (r0.b > 0.5) {
      vec3 lT = normalize(cross(vec3(0.0, 1.0, 0.0), lN));
      bool bx = abs(lgx.x) > abs(lgy.x), by = abs(lgx.y) > abs(lgy.y);
      float ldu = bx ? lgx.x : lgy.x, ldv = by ? lgx.y : lgy.y, lpb = by ? lpx.y : lpy.y;
      if (abs(ldu) > 1e-9 && abs(ldv) > 1e-9 && abs(lpb) > 1e-9) {
        float lLt = (bx ? dot(lpx, lT) : dot(lpy, lT)) / ldu, lHh = lpb / ldv;
        float lq = clamp(abs(lLt / lHh), 0.5, 4.0);
        float lvn = max(-dot(lV, lN), 0.06);
        vec2 kT = vec2(dot(lV, lT) * sign(lLt) / (lvn * lq), lV.y / lvn);
        float uf = fract(vUv.x), tile = vUv.x - uf; vec2 P0 = vec2(uf, vUv.y);
        vec4 S = uLrS[0]; float sid = 0.0;
        for (int i = 1; i < 4; i++) { if (uf >= uLrS[i].x && uf < uLrS[i].y) { S = uLrS[i]; sid = float(i); } }
        if (uf >= S.x && uf < S.y) {
          vec2 C = vec2(S.z, uLrG.x); vec2 kR = (P0 - C) / LZ0; vec2 dk = (kT - kR) * lFade;
          vec2 dkm = vec2(0.6 / lq, 0.45); dk = dkm * tanh(dk / dkm);   /* le biais sature en douceur : au-delà d'une trentaine de degrés la boutique garde sa vue de trois quarts, nette, au lieu de montrer des zones jamais peintes */
          vec2 k = kR + dk; float lD = S.w;
          /* 1. le cadre : la vitre est en retrait, on voit le chant du cadre de biais */
          vec2 Ig = P0 + dk * (LZG * LZ0 / (LZ0 + LZG));
          vec4 rg = textureGrad(uLrR, vec2(tile + Ig.x, Ig.y), lrx, lry);
          if (rg.b < 0.5) { lUv = vec2(tile + Ig.x, Ig.y); lShade = 0.6; }
          else {
            /* 2. la pièce : sol, plafond, murs, fond */
            float tF = k.y < -1e-4 ? max((uLrG.y - P0.y) / k.y, 0.0) : 1e9, tC = k.y > 1e-4 ? max((uLrG.z - P0.y) / k.y, 0.0) : 1e9;
            float tL = k.x < -1e-4 ? max((S.x - P0.x) / k.x, 0.0) : 1e9, tR = k.x > 1e-4 ? max((S.y - P0.x) / k.x, 0.0) : 1e9;
            float tW = min(tL, tR), Zs = min(min(lD, tW), min(tF, tC)); bool wall = tW < min(lD, min(tF, tC));
            /* 3. les objets peints : ceux qui sont près de la vitre sont des plaques planes à 3 profondeurs (texture de relief : R = 32 × numéro de couche). Les 3 plans sont testés du plus proche au plus lointain : 3 lectures au plus, aucun grain. Le reste du décor reste peint sur le fond de la pièce. */
            float Zh = -1.0;
            for (int i = 0; i < 3; i++) {
              float fi = float(i), Zi = LZG + (lD - LZG) * (0.05 + 0.13 * fi); if (Zi >= Zs) break;
              vec2 Ii = P0 + dk * (Zi * LZ0 / (LZ0 + Zi)); vec4 ri = textureGrad(uLrR, vec2(tile + Ii.x, Ii.y), lrx, lry);
              if (ri.g > 0.5 && ri.b > 0.25 && abs(ri.r * 7.96875 - (fi + 1.0)) < 0.5) { Zh = Zi; lUv = vec2(tile + Ii.x, Ii.y); break; }
            }
            float Zlim = Zh > 0.0 ? Zh : Zs;
            /* 4. les passants : deux par boutique, à deux profondeurs, qui font des allers et retours */
            if (uLrK.w > 0.5) {
              float seed = floor(vLrW.x / 56.0) * 3.1 + floor(vLrW.z / 56.0) * 7.7 + tile * 1.37 + sid * 5.3 + floor(lN.x * 1.5 + 0.5) * 2.0 + floor(lN.z * 1.5 + 0.5) * 4.0;   /* que des entiers (pâté de maisons, motif, boutique, face) : la graine est exactement la même sur toute la vitrine */
              for (int w = 0; w < 2; w++) {
                float fw = float(w), Zw = LZG + (lD - LZG) * (0.2 + 0.36 * fw); if (Zw >= Zlim) continue;
                float h1 = lrH(seed + fw * 17.0), h2 = lrH(seed * 1.7 + fw * 5.0 + 3.0), h3 = lrH(seed * 2.3 + fw * 11.0 + 9.0);
                if (h3 < 0.18) continue;                                             /* certaines boutiques n'ont qu'un passant, ou aucun */
                float Hp = uLrA.z * (0.94 + 0.12 * h2), Wp = Hp * uLrA.w / lq, mg = Wp * 0.5;
                float vh = 0.17 + 0.09 * h2, span = max(S.y - S.x - Hp * uLrA.w / 2.05, 0.02), s2 = fract(uLrT * vh / 2.05 / (2.0 * span) + h1) * 2.0; bool fwd = s2 < 1.0;   /* le temps ne multiplie que des valeurs exactes (2,05 = rapport nominal du motif) : la mesure par pixel du rapport, un peu bruitée, ne sert qu'à la largeur du passant */
                float m0 = 0.5 * Hp * uLrA.w / 2.05, xw = mix(S.x + m0, S.y - m0, fwd ? s2 : 2.0 - s2);
                vec2 Pw = P0 + k * Zw; float sx = (Pw.x - xw) / Wp + 0.5, sy = (Pw.y - uLrG.y) / Hp;
                if (sx > 0.0 && sx < 1.0 && sy > 0.0 && sy < 1.0) {
                  float fr = floor(mod((uLrT * vh / (0.8 * Hp) + h1) * uLrA.x, uLrA.x)), ch = min(floor(lrH(seed * 3.7 + fw * 2.0) * uLrA.y), uLrA.y - 1.0);
                  vec4 c = texture2D(uLrP, vec2((fr + (fwd ? sx : 1.0 - sx)) / uLrA.x, 1.0 - (ch + 1.0 - sy) / uLrA.y), -1.0);
                  if (c.a > 0.5) { lPeep = vec4(c.rgb, 1.0); break; }
                }
              }
            }
            if (lPeep.a > 0.5) lMode = 2;
            else if (Zh < 0.0) {
              /* 5. le décor derrière les objets */
              lMode = 1; vec2 Is;
              Is = P0 + dk * (Zs * LZ0 / (LZ0 + Zs));
              if (wall) {   /* mur de côté : vu de face il garde la peinture d'origine, vu de biais il reçoit le décor du fond replié autour de l'angle, à la bonne échelle (rien n'est étiré) */
                float xe = tL < tR ? S.x : S.y, sg = tL < tR ? 1.0 : -1.0;
                vec2 If = C + (vec2(xe + sg * (lD - Zs) / lq, P0.y + k.y * Zs) - C) * (LZ0 / (LZ0 + lD));
                Is = mix(Is, If, smoothstep(0.1, 0.5, abs(dk.x) * lq)); lShade = 0.8 + 0.15 * Zs / lD;
              }
              float xa = S.x + 0.012, xb = S.y - 0.012; Is.x = Is.x < xa ? 2.0 * xa - Is.x : (Is.x > xb ? 2.0 * xb - Is.x : Is.x); Is.x = clamp(Is.x, xa, xb);
              lUv = vec2(tile + Is.x, clamp(Is.y, 0.03, 0.97));
              vec4 rs = textureGrad(uLrR, lUv, lrx, lry); if (rs.g < 0.4 && rs.b > 0.6) lMode = 0;   /* là où la peinture montre déjà le fond de la pièce, on la garde telle quelle (nette) : le décor reconstruit ne sert que derrière un objet et hors de la vitre */
            }
            /* 6. la vitre : reflet du ciel de biais */
            float fres = pow(1.0 - clamp(-dot(lV, lN), 0.0, 1.0), 4.0); lrRef = lFade * (0.04 + 0.8 * fres);
          }
        }
      }
    }
  }
  if (lMode == 2) { lrDay = lPeep.rgb; lrNight = lPeep.rgb * vec3(1.0, 0.9, 0.78); }
  else if (lMode == 1) { lrDay = textureGrad(uLrF, vec2(lUv.x, 0.5 + 0.5 * lUv.y), lgx, lgy * 0.5).rgb * lShade; lrNight = textureGrad(uLrF, vec2(lUv.x, 0.5 * lUv.y), lgx, lgy * 0.5).rgb * lShade; }
  else { lrDay = textureGrad(map, lUv, lgx, lgy).rgb * lShade;
#ifdef USE_EMISSIVEMAP
    lrNight = textureGrad(emissiveMap, lUv, lgx, lgy).rgb * lShade;
#endif
  }
  vec4 texelColor = mapTexelToLinear(vec4(lrDay * (1.0 - lrRef), 1.0)); diffuseColor *= texelColor;
}
#endif
`;
const LR1_FRAG_EMI = `
#ifdef USE_EMISSIVEMAP
totalEmissiveRadiance *= emissiveMapTexelToLinear(vec4(lrNight, 1.0)).rgb;
#endif
#ifdef USE_FOG
totalEmissiveRadiance = totalEmissiveRadiance * (1.0 - lrRef) + fogColor * lrRef;
#endif
// #include <emissivemap_fragment>
`;
function lr1Obc(sh) { const u = this.userData.lr1; if (!u) return; const v = sh.vertexShader, f = sh.fragmentShader;
  if (v.indexOf("#include <project_vertex>") < 0 || f.indexOf("#include <map_fragment>") < 0 || f.indexOf("#include <emissivemap_fragment>") < 0 || f.indexOf("uLrR") >= 0) return;
  Object.assign(sh.uniforms, u);
  sh.vertexShader = "varying vec3 vLrW; varying vec3 vLrN;\n" + v.replace("#include <project_vertex>", "#include <project_vertex>\nvLrW = (modelMatrix * vec4(transformed, 1.0)).xyz; vLrN = mat3(modelMatrix) * objectNormal;");
  sh.fragmentShader = LR1_FRAG_HEAD + f.replace("#include <map_fragment>", LR1_FRAG_MAIN).replace("#include <emissivemap_fragment>", LR1_FRAG_EMI); }
function lr1Load() { LR1.p = 1; try { const TL = new THREE.TextureLoader(); let left = 0, bad = 0; const mats = [];
    const ld = (u, rep, mip) => { left++; const t = TL.load(u, () => { if (!--left) done(); }, undefined, () => { bad = 1; if (!--left) done(); }); t.wrapS = rep ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; t.wrapT = THREE.ClampToEdgeWrapping; if (!mip) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; } t.anisotropy = 4; return t; };
    const done = () => { if (bad) { LR1.on = 0; return; } for (const m of mats) { m.onBeforeCompile = lr1Obc; m.needsUpdate = true; } LR1.ok = 1; };
    const P = ld("assets/lr1/passants.webp", false, false);
    for (const k in LR1.def) { const m = typeof DM !== "undefined" && DM && DM[k], d = LR1.def[k]; if (!m || !m.map || !m.emissiveMap) continue;
      m.userData.lr1 = { uLrR: { value: ld("assets/lr1/" + d.f + "_relief.webp", true, true) }, uLrF: { value: ld("assets/lr1/" + d.f + "_fond.jpg", true, true) }, uLrP: { value: P },
        uLrS: { value: d.S.map(a => new THREE.Vector4(a[0], a[1], a[2], a[3])) }, uLrG: { value: new THREE.Vector4(d.G[0], d.G[1], d.G[2], d.G[3]) }, uLrK: LR1.K, uLrA: LR1.A, uLrT: LR1.T };
      mats.push(m); }
    if (!mats.length) LR1.on = 0; } catch (e) { LR1.on = 0; } }
function lr1Tick() { if (!LR1.on) return; try { const now = performance.now();
    if (!LR1.p) { if (typeof renderer === "undefined" || !renderer || !renderer.capabilities.isWebGL2) { LR1.on = 0; return; }
      if (typeof G === "undefined" || !G || G.mode !== "play") return; if (!LR1.t0) LR1.t0 = now; if (now - LR1.t0 > 2500) lr1Load(); return; }
    LR1.T.value = (now / 1000) % 3600; LR1.K.value.x = LR1.far[0]; LR1.K.value.y = LR1.far[1]; } catch (e) {} }
