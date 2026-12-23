/* ===== • Graphiste · Rendu [LG1 étalonnage · LG3 route détaillée · LG5 profondeur de l'air] =====
   0 dessin en plus, 0 triangle en plus, 0 calcul par sommet en plus : tout passe par les shaders existants,
   posé PAR-DESSUS le crochet de la neige (qui n'est pas modifié).
   Couper un lot : ?lg1=0 ?lg3=0 ?lg5=0 · tout couper : ?gfx=0 · réglage par défaut : GFX.on (1 = actif).
   Sans recompiler : GFX.cut = 1 rend l'image d'origine en un tiers de seconde · par lot : GFX.grade = 0 (LG1), GFX.road = 0 (LG3), GFX.haze = 0 (LG5) · ?gfxab=1 pose quatre boutons d'essai pour comparer en direct.
   L'étalonnage et le détail de la route suivent la classe « nograde » de la qualité auto (machines qui peinent : image et coût d'avant).
   Les trois lots ne touchent que l'image du jeu dehors. Intérieurs, carte 3D, miroir, rêve, vue de l'appartement, carte satellite,
   reflets et portraits gardent le rendu d'origine tel quel (filtre CSS, brouillard du jeu, route unie) : GFX.w passe de 1 à 0 en un tiers de seconde. */
const GFX = { on: { lg1: 1, lg3: 1, lg5: 1 }, rev: 4, cut: 0, sc: null, st: null, cv: null, cg: false, lights: null, nk: 0, w: -1, t0: 0, ng: false, rk: 1, calls: 0, seen: -1, ticks: 0, stk: [], v2: new THREE.Vector2(),
  air: 0.36, airN: 0.28,                                   /* LG5 · part de voile à 600 m, de jour et de nuit */
  tint: 0.9, airC: [0.66, 0.80, 1.00], airCN: [0.13, 0.10, 0.40],   /* LG5 · teinte de l'air à mi-distance (bleu pâle le jour, indigo la nuit) et sa part · au loin le voile rejoint la couleur du ciel */
  road: 1,                                                 /* LG3 · 1 = détail de la chaussée actif (0 : route unie, sans recompiler) */
  grade: 1, haze: 1,                                       /* LG1 et LG5 · 1 = actif (0 : rendu d'origine pour ce lot, sans recompiler) */
  deep: 1,                                                 /* LG1 · profondeur de la nuit (1 = réglage proposé, 0.5 = nuit plus douce, 0 = aucune) */
  D: { value: new THREE.Vector2(0.0004, 0) },             /* LG5 · t = distance·x + y (fondu complet à la distance du jeu) */
  F: { value: new THREE.Vector3(1.4, -0.4, 0) },          /* LG5 · voile = t·(x + t·(y + t·z)) */
  U: { value: new THREE.Vector3(0, 0.0025, -0.8) },       /* LG5 · hauteur du regard lue à l'écran : le voile prend la couleur du ciel à cette hauteur */
  D0: { value: new THREE.Vector2(0.0004, -0.1) }, F0: { value: new THREE.Vector3(0, 3, -2) }, U0: { value: new THREE.Vector3(0, 0, 0) }, K0: { value: 0 },   /* mêmes programmes, valeurs d'origine : halos, faisceaux et matériaux marqués noGfx gardent le brouillard du jeu, sans étalonnage */
  T: { value: new THREE.Color(0.45, 0.6, 0.85) },         /* LG5 · haut du ciel */
  C: { value: new THREE.Vector4(0.66, 0.80, 1, 0) }, C0: { value: new THREE.Vector4(0, 0, 0, 0) },   /* LG5 · teinte de l'air (w = sa part, 0 = brouillard d'origine exact) */
  G: { value: new THREE.Vector3(0.76, 0.72, -0.48) },     /* LG1 · courbe de tons c·(x + c·(y + c·z)) : contraste en S, nuit plus profonde */
  A: { value: new THREE.Vector3(1.16, 1.16, 1.16) },      /* LG1 · saturation × balance des blancs */
  B: { value: new THREE.Vector3(-0.16, -0.16, -0.16) },
  K: { value: 0 },                                        /* LG1 · 1 = actif (0 quand la qualité auto retire le filtre, et hors de l'image du jeu dehors) */
  R: { value: new THREE.Vector4(1, 0, 1, 1) } };          /* LG3 · x z w exposition de la neige de la chaussée (rouge, vert, bleu) · y part du détail (0 = route unie d'origine) */
(function () { try {
  const qs = location.search, has = (k, v) => new RegExp("[?&]" + k + "=" + v + "(&|$)").test(qs);
  for (const k of ["lg1", "lg3", "lg5"]) { if (has("gfx", 0) || has(k, 0)) GFX.on[k] = 0; else if (has(k, 1)) GFX.on[k] = 1; }
  const on = GFX.on; if (!on.lg1 && !on.lg3 && !on.lg5) return;
  if (has("gfxab", 1)) { try { const b = document.createElement("div"); b.id = "gfxab"; b.style.cssText = "position:fixed;left:10px;bottom:10px;z-index:99999;display:flex;gap:6px";   /* essai seulement (?gfxab=1) : comparer en direct, lot par lot, sans recharger */
    for (const [k, t] of [["cut", "Original"], ["grade", "LG1 grade"], ["road", "LG3 road"], ["haze", "LG5 air"]]) { const e = document.createElement("button"), up = () => { e.textContent = t + (GFX[k] ? " \u25CF" : " \u25CB"); }; e.style.cssText = "font:600 12px system-ui,sans-serif;padding:6px 9px;border-radius:8px;border:1px solid #fff6;background:#000a;color:#fff;cursor:pointer";
      for (const n of ["pointerdown", "mousedown", "touchstart", "keydown"]) e.addEventListener(n, x => x.stopPropagation()); e.addEventListener("click", x => { x.stopPropagation(); GFX[k] = GFX[k] ? 0 : 1; up(); e.blur(); }); up(); b.appendChild(e); }
    (document.body || document.documentElement).appendChild(b); } catch (e) {} }
  const MP = THREE.Material.prototype;
  const isRoad = m => !!(m.userData && m.userData.gfxRoad) || (typeof FX !== "undefined" && FX && FX.asphalt === m);
  const GRADE = "vec3 gfxGrade(vec3 c) {\n  c = min(c, 1.0);\n  c = c * (uGfxG.x + c * (uGfxG.y + c * uGfxG.z));\n  return c * uGfxA + dot(c, vec3(0.299, 0.587, 0.114)) * uGfxB;\n}\n";
  /* LG3 : la chaussée. p = position monde (x, z). Axes des rues tous les 56 m, chaussée de 16 m, voies du trafic à 3,5 m de l'axe. */
  const ROADF = "if (uGfxR.y > 0.004) {\n  vec2 gp = vGfxP;\n  vec2 ga = abs(mod(gp + 420.0, 56.0) - 28.0);\n#ifdef GFX_DER\n  vec2 gw = fwidth(gp) * 1.2;\n#else\n  vec2 gw = vec2(0.03);\n#endif\n  float gs = gw.x + gw.y + 0.0005;\n  float n1 = clamp((texture2D(map, gp * 0.0027).g - 0.3) * 3.6 + 0.5, 0.0, 1.0);\n  float n2 = clamp((gfxBase.g - 0.3) * 3.6 + 0.5, 0.0, 1.0);\n  float n3 = 0.5 + 0.5 * sin(dot(gp, vec2(0.071, 0.043)) + 2.0 * sin(dot(gp, vec2(-0.031, 0.057))));\n  vec2 gu = ga + (n3 - 0.5) * 0.4;\n  vec2 t1 = abs(abs(gu - 3.5) - 0.8) + (n2 - 0.5) * 0.22;\n  vec2 trk = (1.0 - smoothstep(vec2(0.12), vec2(0.34) + gw, t1)) * (0.5 / (0.5 + gw));\n  vec2 lan = 1.0 - smoothstep(vec2(1.0), vec2(2.1) + gw, abs(gu - 3.5));\n  vec2 inr = step(ga, vec2(8.0));\n  float cr = inr.x * inr.y;\n  float crs = cr * (1.0 - smoothstep(4.5, 8.0, max(ga.x, ga.y)));\n  float tr = max(trk.x * inr.x, trk.y * inr.y);\n  float ln = max(lan.x * inr.x, lan.y * inr.y);\n  float kb = min(8.0 - ga.x + (1.0 - inr.x) * 99.0, 8.0 - ga.y + (1.0 - inr.y) * 99.0);\n  kb = mix(kb, 4.0, cr);\n  float wear = clamp(0.5 + 0.9 * (n3 - 0.5) + 0.5 * (n1 - 0.5), 0.0, 1.0);\n  /* plaques d'égout : une par rue et par pâté, hors carrefour */\n  float mhd = min(length(mod(gp + vec2(25.8, 45.0), 56.0) - 28.0) + (1.0 - inr.x * (1.0 - cr)) * 9.0, length(mod(gp + vec2(44.0, 24.6), 56.0) - 28.0) + (1.0 - inr.y * (1.0 - cr)) * 9.0);\n  float man = 1.0 - smoothstep(0.42, 0.47 + gs, mhd);\n  vec3 asp = mix(gfxBase, vec3(0.30, 0.30, 0.31), 0.6);\n  vec3 iron = asp * vec3(0.50, 0.50, 0.54) * (0.75 + 0.5 * n2) * (1.0 + 0.45 * smoothstep(0.30, 0.38, mhd));\n  float sn = gfxSnowK;\n  vec3 rd = asp;\n  vec3 rs = asp;\n  if (sn < 0.999) {\n    /* sans neige : passages de roues polis, taches au milieu des voies, fissures, caniveau, bord de trottoir, plaques d'égout */\n#ifdef GFX_DER\n    float cw = fwidth(n3) * (0.9 + 0.05 / gs);\n#else\n    float cw = 0.004;\n#endif\n    float crk = (1.0 - smoothstep(0.4 * cw, cw, abs(n3 + (n2 - 0.5) * 0.012 - 0.56))) * step(0.45, n1) * clamp(0.12 / gs, 0.0, 1.0);\n    vec3 aspd = mix(gfxBase, vec3(0.30, 0.30, 0.31), 0.22);\n    rd = aspd * (0.90 + 0.22 * n3);\n    rd *= 1.0 + 0.13 * tr - 0.13 * ln * (1.0 - tr) * wear;\n    rd *= 1.0 - 0.55 * crk;\n    rd = mix(rd, iron, man * 0.92);\n    rd *= 1.0 - 0.28 * (1.0 - smoothstep(0.25, 0.75, kb));\n    rd = mix(rd, asp * 1.9 + 0.05, (1.0 - smoothstep(0.10, 0.16 + gs, kb)) * 0.7);\n  }\n  if (sn > 0.001) {\n    /* neige : chaussée tassée, traces de roues, neige fondue entre les traces, bourrelet propre au bord, plaques dégagées */\n    float bank = 1.0 - smoothstep(0.9, 1.7, kb + (n1 - 0.5) * 0.9);\n    vec3 snw = diffuseColor.rgb * uGfxR.xzw;\n    vec3 slush = mix(snw * vec3(0.72, 0.75, 0.80), asp * 1.35, 0.24);\n    vec3 wet = asp * vec3(0.62, 0.66, 0.74);\n    rs = mix(snw * (0.93 + 0.07 * n1) * vec3(0.975, 0.985, 1.0), slush, ln * (0.18 + 0.50 * wear) * (1.0 - bank));\n    rs = mix(rs, wet, tr * (0.45 + 0.5 * wear) * (1.0 - bank) * (1.0 - 0.6 * crs));\n    rs = mix(rs, slush, crs * (0.22 + 0.40 * wear));\n    rs = mix(rs, snw * (0.97 + 0.06 * n2), bank);\n    rs *= 1.0 - 0.16 * (1.0 - smoothstep(0.0, 0.22 + gs, abs(kb + (n1 - 0.5) * 0.9 - 1.75)));\n    rs = mix(rs, iron * 1.25, man * 0.8);\n  }\n  diffuseColor.rgb = mix(diffuseColor.rgb, mix(rd, rs, sn), uGfxR.y);\n}\n";
  /* LG5 : même coût que le brouillard d'origine (une courbe à la place d'une autre), plus la couleur du ciel à la hauteur du regard */
  const FOGI = "#include <fog_fragment>", FOGR = /float fogFactor = smoothstep\( fogNear, fogFar, ([^;]*?) \);\s*gl_FragColor\.rgb = mix\( gl_FragColor\.rgb, fogColor, fogFactor \);/;
  const AIR = d => "float gfxFog = clamp((" + d + ") * uGfxD.x + uGfxD.y, 0.0, 1.0);\ngfxFog *= uGfxF.x + gfxFog * (uGfxF.y + gfxFog * uGfxF.z);\nvec3 gfxSky = mix(fogColor, uGfxT, clamp(dot(gl_FragCoord.xy, uGfxU.xy) + uGfxU.z, 0.0, 1.0));\ngl_FragColor.rgb = mix(gl_FragColor.rgb, mix(gfxSky, uGfxC.rgb, uGfxC.a * (1.0 - gfxFog)), gfxFog);\n";
  const noGrade = m => !!(m.isPointsMaterial || m.isSpriteMaterial || (m.isMeshBasicMaterial && m.transparent && m.depthWrite === false));   /* particules et voiles plats : pas d'étalonnage (un test, pas de calcul) */
  const mainEnd = f => { let i = f.search(/void\s+main\s*\(/); if (i < 0) return -1; i = f.indexOf("{", i); if (i < 0) return -1; let d = 0; for (let k = i; k < f.length; k++) { const c = f[k]; if (c === "{") d++; else if (c === "}") { d--; if (d === 0) return k; } } return -1; };
  const gfxInj = function (sh, r) {
    if (!sh || !sh.uniforms || this.isMeshDepthMaterial || this.isMeshDistanceMaterial || this.isShadowMaterial) return;
    if (!sh.fog && this.isShaderMaterial) return;   /* passes plein écran du halo : rien · un matériau ordinaire d'une scène sans brouillard (studio de l'interview) garde l'étalonnage */
    let v = sh.vertexShader, f = sh.fragmentShader; if (!v || !f || f.indexOf("uGfx") >= 0) return;
    const plain = this.blending === THREE.AdditiveBlending || !!this.userData.noGfx;   /* halos, faisceaux, noGfx : inchangés (valeurs d'origine dans le même programme) */
    const inc = f.indexOf(FOGI) >= 0, far = !inc && FOGR.test(f);   /* far = brouillard reculé du jeu (farFog) : même voile, à sa distance à lui */
    const grade = !!on.lg1, air = on.lg5 && (inc || far), MK = "/*gfxT*/"; let head = "";
    if (air) { sh.uniforms.uGfxD = plain ? GFX.D0 : GFX.D; sh.uniforms.uGfxF = plain ? GFX.F0 : GFX.F; sh.uniforms.uGfxU = plain ? GFX.U0 : GFX.U; sh.uniforms.uGfxT = GFX.T; sh.uniforms.uGfxC = plain ? GFX.C0 : GFX.C; head += "uniform vec2 uGfxD;\nuniform vec3 uGfxF;\nuniform vec3 uGfxU;\nuniform vec3 uGfxT;\nuniform vec4 uGfxC;\n";
      f = inc ? f.replace(FOGI, "#ifdef USE_FOG\n" + AIR("fogDepth") + "#endif\n" + MK) : f.replace(FOGR, (m0, d) => AIR(d)); }
    else if (inc) f = f.replace(FOGI, FOGI + "\n" + MK);
    if (grade) { const tail = "if (uGfxK > 0.5) gl_FragColor.rgb = gfxGrade(gl_FragColor.rgb);\n"; let ok = true;
      if (f.indexOf(MK) >= 0) f = f.replace(MK, tail); else { const k = mainEnd(f); if (k > 0) f = f.slice(0, k) + tail + f.slice(k); else ok = false; }
      if (ok) { sh.uniforms.uGfxG = GFX.G; sh.uniforms.uGfxA = GFX.A; sh.uniforms.uGfxB = GFX.B; sh.uniforms.uGfxK = plain || noGrade(this) ? GFX.K0 : GFX.K; head += "uniform vec3 uGfxG;\nuniform vec3 uGfxA;\nuniform vec3 uGfxB;\nuniform float uGfxK;\n" + GRADE; } }
    f = f.replace(MK, "");
    if (on.lg3 && isRoad(this) && this.map && f.indexOf("#include <alphamap_fragment>") >= 0 && f.indexOf("#include <alphatest_fragment>") >= 0 && v.indexOf("#include <project_vertex>") >= 0) {
      const snowOn = f.indexOf("uniform float uSnow;") >= 0, deriv = !!(r && r.capabilities && (r.capabilities.isWebGL2 || (r.extensions && r.extensions.get("OES_standard_derivatives"))));
      if (deriv) sh.extensionDerivatives = true;
      v = "varying vec2 vGfxP;\n" + v.replace("#include <project_vertex>", "#include <project_vertex>\nvGfxP = (modelMatrix * vec4(transformed, 1.0)).xz;");
      sh.uniforms.uGfxR = GFX.R; head += (deriv ? "#define GFX_DER\n" : "") + "uniform vec4 uGfxR;\nvarying vec2 vGfxP;\nvec3 gfxBase = vec3(0.2);\n" + (snowOn ? "#define gfxSnowK uSnow\n" : "#define gfxSnowK 0.0\n");
      f = f.replace("#include <alphamap_fragment>", "gfxBase = diffuseColor.rgb;\n#include <alphamap_fragment>").replace("#include <alphatest_fragment>", "#include <alphatest_fragment>\n" + ROADF);
    }
    if (!head) return; sh.vertexShader = v; sh.fragmentShader = head + f;
  };
  const d0 = Object.getOwnPropertyDescriptor(MP, "onBeforeCompile"), base = d0 && d0.value;
  if (d0 && d0.get) Object.defineProperty(MP, "onBeforeCompile", { configurable: true, get() { const f0 = d0.get.call(this); return function (sh, r) { f0.call(this, sh, r); try { gfxInj.call(this, sh, r); } catch (e) {} }; }, set(fn) { d0.set.call(this, fn); } });
  else Object.defineProperty(MP, "onBeforeCompile", { configurable: true, get() { const own = this.__obc; return function (sh, r) { if (own) own.call(this, sh, r); try { gfxInj.call(this, sh, r); } catch (e) {} }; }, set(fn) { this.__obc = fn; } });
  const k0 = MP.customProgramCacheKey;
  MP.customProgramCacheKey = function () { return (d0 && d0.get ? k0.call(this) : (this.__obc || base || "").toString()) + "|gfx" + GFX.rev + on.lg1 + on.lg3 + on.lg5 + (on.lg3 && isRoad(this) ? "R" : ""); };
  const SP = THREE.Scene.prototype, sb0 = SP.onBeforeRender, sa0 = SP.onAfterRender;   /* à chaque rendu d'une scène (image du jeu, miroir, carte, vue de l'appartement) : réglages selon la scène, la caméra et la cible */
  SP.onBeforeRender = function (r, sc, cam, rt) { try { GFX.stk.push(r, sc, cam, rt); gfxCam(r, sc, cam, rt); } catch (e) {} return sb0.apply(this, arguments); };
  SP.onAfterRender = function () { try { const s = GFX.stk; if (s.length >= 4) s.length -= 4; const n = s.length; if (n >= 4) gfxCam(s[n - 4], s[n - 3], s[n - 2], s[n - 1]); } catch (e) {} return sa0.apply(this, arguments); };   /* après un rendu imbriqué (miroir), le rendu qui l'entoure retrouve ses réglages */
  if (on.lg1) { GFX.st = document.createElement("style"); GFX.st.textContent = "#game.gfxg{filter:none!important}"; document.head.appendChild(GFX.st); }   /* dehors, le filtre CSS plein écran est remplacé par l'étalonnage (une passe plein écran en moins) · la classe gfxg est posée par gfxTick */
} catch (e) { console.warn("gfx", e); } })();
function gfxCam(r, sc, cam, rt) { const fog = sc && sc.fog, on = GFX.on; GFX.calls++;
  const main = (typeof renderer === "undefined" || !renderer || r === renderer) && (!rt || (typeof FXR !== "undefined" && FXR && FXR.comp && (rt === FXR.comp.renderTarget1 || rt === FXR.comp.renderTarget2)));   /* l'image du jeu (directe ou par le halo) · le reste : carte satellite, miroir, reflets, portraits, vue de l'appartement */
  const w = main && sc === GFX.sc && GFX.w > 0 ? GFX.w : 0;   /* part du nouveau rendu : 1 dehors, 0 partout ailleurs */
  GFX.K.value = w > 0 && !GFX.ng && GFX.grade ? 1 : 0; GFX.R.value.y = GFX.road * w * GFX.rk;
  if (on.lg5 && fog && cam) { const far = Math.max(50, fog.far || 0), n0 = Math.max(0, Math.min(fog.near || 0, far - 1)), i0 = 1 / (far - n0), D = GFX.D.value, F = GFX.F.value, U = GFX.U.value;
    GFX.D0.value.set(i0, -n0 * i0);
    const w5 = w * GFX.haze, C = GFX.C.value; if (!(w5 > 0)) { D.set(i0, -n0 * i0); F.set(0, 3, -2); U.set(0, 0, 0); C.set(0, 0, 0, 0); return; }   /* brouillard d'origine, à l'identique */
    const n = Math.max(0, Math.min((fog.near || 0) - 450, far - 50)), ix = 1 / (far - n), tr = Math.min(0.6, Math.max(0.05, 600 * ix)), h = GFX.air + (GFX.airN - GFX.air) * GFX.nk;
    const k = 0.65 + (Math.min(2, Math.max(0.65, (h / tr - tr) / (1 - tr))) - 0.65) * Math.max(0, 1 - n / 1500);   /* brouillard reculé par le jeu (drone, hauteur) : le voile recule avec lui */
    D.set(i0 + (ix - i0) * w5, (n0 * i0 - n * ix) * w5 - n0 * i0); F.set(k * w5, 3 + (-2 - k) * w5, 2 * w5 - 2);
    { const a = GFX.airC, b = GFX.airCN, q = GFX.nk; C.set(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, a[2] + (b[2] - a[2]) * q, GFX.tint * w5); }
    const e = cam.matrixWorldInverse.elements, p = cam.projectionMatrix.elements; let W, H; if (rt) { W = rt.width; H = rt.height; } else { r.getDrawingBufferSize(GFX.v2); W = GFX.v2.x; H = GFX.v2.y; }
    if (cam.isOrthographicCamera || !(p[0] > 0) || !(p[5] > 0) || !(W > 0) || !(H > 0)) U.set(0, 0, (0.08 - 1.8 * e[6]) * w5);
    else { const ax = 1.8 * e[4] / p[0], ay = 1.8 * e[5] / p[5]; U.set(2 * ax / W * w5, 2 * ay / H * w5, (0.08 - ax - ay - 1.8 * e[6]) * w5); } } }
/* une fois par image, avant le rendu */
function gfxCss(b) { const c0 = GFX.cv || (GFX.cv = (typeof cv !== "undefined" && cv) || document.getElementById("game")); if (!c0 || b === GFX.cg) return; GFX.cg = b; c0.classList.toggle("gfxg", b); }   /* classe gfxg sur le canvas = filtre CSS coupé (l'étalonnage le remplace) */
function gfxTick() { try { const on = GFX.on; GFX.stk.length = 0;
    if (typeof scene === "undefined" || !scene || !scene.fog || (!on.lg1 && !on.lg3 && !on.lg5)) { gfxCss(false); return; }
    if (GFX.sc !== scene) { GFX.sc = scene; GFX.lights = null; GFX.ticks = 0; }
    if (++GFX.ticks > 2 && GFX.seen === GFX.calls && !scene.userData.gfxHk) { scene.userData.gfxHk = 1; const prev = scene.onBeforeRender; scene.onBeforeRender = function (r, sc, cam, rt) { try { gfxCam(r, sc, cam, rt); } catch (e) {} return prev.apply(this, arguments); }; }   /* secours : si une autre fonction a remplacé le crochet de la scène sans l'appeler */
    GFX.seen = GFX.calls;
    const calm = typeof G !== "undefined" && G && (G.inside || G.map3d) || typeof MIR !== "undefined" && MIR && MIR.on || typeof DREAM !== "undefined" && DREAM && DREAM.on;   /* intérieurs, carte 3D, miroir, rêve : rendu d'origine, tel quel */
    const now = performance.now(), dt = Math.min(0.1, Math.max(0, (now - (GFX.t0 || now)) / 1000)), tw = calm || GFX.cut ? 0 : 1; GFX.t0 = now;
    let w = GFX.w; if (w < 0) w = tw; else { w += (tw - w) * Math.min(1, dt * 9); if (Math.abs(tw - w) < 0.01) w = tw; } GFX.w = w;   /* fondu d'un tiers de seconde entre les deux rendus */
    const nk = GFX.nk = w * Math.max(0, Math.min(1, GFX.night ? GFX.night() : (typeof nightK === "number" ? nightK : 0)));
    if (on.lg5) { const su = typeof skyMat !== "undefined" && skyMat && skyMat.uniforms || GFX.sky; if (su && su.top) GFX.T.value.copy(su.top.value); }
    gfxCss(!!on.lg1 && w > 0 && !!GFX.grade);
    { const c0 = GFX.cv, ng = GFX.ng = !!(c0 && c0.classList.contains("nograde")), tr = ng ? 0 : 1; let rk = GFX.rk; rk += (tr - rk) * Math.min(1, dt * 9); if (Math.abs(tr - rk) < 0.01) rk = tr; GFX.rk = rk; }   /* qualité auto (classe nograde) : sans étalonnage, le détail de la route s'efface aussi → image et coût d'avant sur les machines qui peinent */
    if (on.lg1) {
      const z = 0.34 * nk * GFX.deep, kc = 0.24 + 0.04 * nk, a = (1 - z) * (1 - kc), c = -2 * kc, s = 1.16 + 0.04 * nk, wr = 1.015 - 0.045 * nk, wg = 1 - 0.02 * nk, wb = 0.98 + 0.07 * nk;
      GFX.G.value.set(a, 1 - a - c, c); GFX.A.value.set(s * wr, s * wg, s * wb); GFX.B.value.set((1 - s) * wr, (1 - s) * wg, (1 - s) * wb); }
    if (on.lg3) { if (!GFX.lights || !GFX.lights.length) GFX.lights = scene.children.filter(o => o.isLight); let lr = 0, lg = 0, lb = 0; for (const L of GFX.lights) { if (!L.visible) continue; let k = L.intensity; const c = L.color; if (L.isDirectionalLight) { const dx = L.position.x - L.target.position.x, dy = L.position.y - L.target.position.y, dz = L.position.z - L.target.position.z; k *= Math.max(0, dy / (Math.sqrt(dx * dx + dy * dy + dz * dz) || 1)); } else if (!L.isHemisphereLight && !L.isAmbientLight) continue; lr += c.r * k; lg += c.g * k; lb += c.b * k; }
      const sc = typeof SNOW !== "undefined" && SNOW && SNOW.c && SNOW.c.value, R = GFX.R.value, f = (l, c) => Math.min(0.94, 1 / Math.max(0.001, l * c));   /* neige de la chaussée : juste sous le blanc, canal par canal (neutre en plein jour, telle quelle quand la lumière est faible) */
      R.x = f(lr, sc ? sc.r : 1); R.z = f(lg, sc ? sc.g : 1); R.w = f(lb, sc ? sc.b : 1); } } catch (e) {} }
