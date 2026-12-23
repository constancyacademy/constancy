/* • Graphiste · LR2 fenêtres en relief [De vraies pièces en profondeur derrière les fenêtres de tous les immeubles et de toutes les tours, de jour comme de nuit]
   Demande de Thomas du 23.12.2026 : « que ça soit fait en relief et que ça ne soit pas de simples images collées, et ce pour tous les bâtiments ».
   0 dessin en plus, 0 triangle en plus, 0 texture en plus : tout se passe dans le shader des matériaux de fenêtres (winMats, qui contient les tours de verre).
   Chaque fenêtre de la photo de façade devient l'ouverture d'une pièce : mur du fond, sol, plafond, murs de côté, un plan de meubles et un plan de personnes qui marchent,
   à des profondeurs différentes, vus selon l'angle de la caméra. De jour la pièce remplace la vitre peinte, de nuit elle remplace la pièce simple d'interiorMap dans les fenêtres allumées.
   Actif par défaut sur ordinateur (WebGL2). Coupé par défaut sur téléphone, ?lr2tel=1 pour l'y allumer. ?lr2=0 coupe tout : rien n'est alors posé et les matériaux restent ceux du jeu.
   lr2Add(matériau, réglages) pose le même crochet sur toute autre photo de façade (réglages : G colonnes, rangées, décalages · W vitre dans la cellule · S largeur, hauteur, profondeur en mètres, part visible · M masque par la clarté · F 1 = cadre et montant central redessinés). */
const LR2 = { on: 0, rev: 1, ok: 0, n: 0, ko: 0, t1: 0, t0: 0, far: [140, 200], T: { value: 0 }, K: { value: new THREE.Vector4(140, 200, 0, 0) }, C: { value: new THREE.Vector3() },
  def: {
    fac_res2: { G: [6, 6, 0.5, 0.5104], W: [0.12, 0.13, 0.88, 0.87], S: [3.03, 3.03, 4.5, 0.85], M: [1, 0.36, 0.52], F: 1 },
    fac_art1: { G: [4, 4, 0, 0.104], W: [0.15, 0.3, 0.85, 0.78], S: [3.25, 3.25, 4.5, 0.85], M: [1, 0.38, 0.58] },
    fac_wgold: { G: [4, 4, 0.875, 0.984], W: [0.17, 0.17, 0.83, 0.83], S: [3.25, 3.25, 4.5, 0.8], M: [1, 0.34, 0.5] },
    fac_coral: { G: [4, 4, 0.993, 0.034], W: [0.19, 0.2, 0.81, 0.79], S: [3.25, 3.25, 4.5, 0.85], M: [1, 0.33, 0.5] },
    fac_graphite: { G: [6, 6, 0, 0], W: [0.05, 0.05, 0.95, 0.95], S: [4.17, 4.17, 5, 0.6], M: [0, 0, 1] },
    fac_glass2: { G: [4, 6, 0, 0], W: [0.03, 0.05, 0.97, 0.95], S: [6.25, 4.17, 6, 0.55], M: [1, 0.45, 0.8] },
    fac_bronze: { G: [6, 6, 0, 0], W: [0.05, 0.05, 0.95, 0.95], S: [4.17, 4.17, 5, 0.44], M: [1, 0.5, 0.85] },
    fac_day1: { G: [8, 10, 0, 0], W: [0.02, 0.04, 0.98, 0.96], S: [3.125, 2.5, 5, 0.5], M: [0, 0, 1] },
    fac_day2: { G: [8, 10, 0, 0], W: [0.02, 0.04, 0.98, 0.96], S: [3.125, 2.5, 5, 0.6], M: [1, 0.35, 0.55] },
    fac_day3: { G: [8, 8, 0, 0], W: [0.02, 0.04, 0.98, 0.96], S: [3.125, 3.125, 5, 0.62], M: [0, 0, 1] },
    gen: { G: [4, 4, 0, 0], W: [0.1875, 0, 1, 0.75], S: [2.5, 2.5, 4.5, 0.5], M: [0, 0, 1] } } };
(function () { try { const q = location.search, tel = typeof PHONE !== "undefined" && PHONE; if (!/[?&]lr2=0(&|$)/.test(q) && (!tel || /[?&]lr2tel=1(&|$)/.test(q))) LR2.on = 1; if (tel) { LR2.far = [90, 130]; LR2.K.value.set(90, 130, 1, 0); } } catch (e) {} })();
const LR2_VERT = `
vec4 l2p = vec4(transformed, 1.0); vec3 l2n = objectNormal;
#ifdef USE_INSTANCING
  l2p = instanceMatrix * l2p; l2n = mat3(instanceMatrix) * l2n;
#endif
vL2W = (modelMatrix * l2p).xyz; vL2N = mat3(modelMatrix) * l2n;
`;
const LR2_FRAG_HEAD = `
varying vec3 vL2W; varying vec3 vL2N;
uniform vec4 uL2G; uniform vec4 uL2W; uniform vec4 uL2S; uniform vec4 uL2M; uniform vec4 uL2K; uniform float uL2T; uniform vec3 uL2C;
vec3 l2A = vec3(0.0); vec3 l2L = vec3(1.0); float l2Q = 0.0;
float l2h(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float l2b(vec2 q, vec2 c, vec2 h) { vec2 d = abs(q - c); return step(d.x, h.x) * step(d.y, h.y); }
`;
const LR2_FRAG_MAIN = `
#ifdef USE_MAP
{
  vec3 l2N = normalize(vL2N); vec3 l2D = vL2W - uL2C; float l2d = length(l2D);
  float l2f = 1.0 - smoothstep(uL2K.x, uL2K.y, l2d);
  if (l2f > 0.0 && abs(l2N.y) < 0.5) {
    vec2 cc = vUv * uL2G.xy + uL2G.zw; vec2 cell = floor(cc); vec2 c = cc - cell; vec2 fw = fwidth(cc) * 0.75 + 0.0005;
    float mk = smoothstep(uL2W.x - fw.x, uL2W.x + fw.x, c.x) * smoothstep(uL2W.z + fw.x, uL2W.z - fw.x, c.x) * smoothstep(uL2W.y - fw.y, uL2W.y + fw.y, c.y) * smoothstep(uL2W.w + fw.y, uL2W.w - fw.y, c.y);
    float lumT = dot(texelColor.rgb, vec3(0.299, 0.587, 0.114));
    mk *= mix(1.0, 1.0 - smoothstep(uL2M.y, uL2M.z, lumT), uL2M.x);
    if (mk > 0.004) {
      vec3 Tg = normalize(cross(vec3(0.0, 1.0, 0.0), l2N));
      float sg = dot(dFdx(vL2W), Tg) * dFdx(vUv).x + dot(dFdy(vL2W), Tg) * dFdy(vUv).x; if (sg < 0.0) Tg = -Tg;
      vec3 V = l2D / l2d; float vn = max(-dot(V, l2N), 0.03);
      vec3 rd = vec3(dot(V, Tg) / uL2S.x, V.y / uL2S.y, vn / uL2S.z); vec3 o = vec3(c, 0.0);
      float tx = rd.x > 0.0 ? (1.0 - o.x) / rd.x : -o.x / min(rd.x, -0.00001);
      float ty = rd.y > 0.0 ? (1.0 - o.y) / rd.y : -o.y / min(rd.y, -0.00001);
      float tz = 1.0 / rd.z; float tt = min(min(tx, ty), tz); vec3 hp = o + rd * tt;
      vec2 blk = floor((vL2W.xz - l2N.xz * 2.0 + 392.0) / 56.0); float fc = floor(l2N.x * 1.2 + 0.5) + 3.0 * floor(l2N.z * 1.2 + 0.5);
      vec2 sd = cell + vec2(17.0 * blk.x + 5.0 * fc, 29.0 * blk.y + 11.0 * fc) + floor(uL2M.w);
      float h1 = l2h(sd), h2 = l2h(sd + 7.3), h3 = l2h(sd.yx + 3.7);
      vec3 wallC = h1 < 0.4 ? vec3(0.86, 0.82, 0.74) : (h1 < 0.7 ? vec3(0.74, 0.79, 0.82) : (h1 < 0.88 ? vec3(0.82, 0.71, 0.62) : vec3(0.62, 0.72, 0.64)));
      vec3 col; vec2 S2 = uL2S.xy;
      if (tt == tz) { vec2 q = hp.xy * S2; col = wallC * 0.92;
        col = mix(col, vec3(0.2, 0.18, 0.17) + 0.45 * vec3(h2, h3, h1), l2b(q, vec2(S2.x * (0.3 + 0.4 * h2), 1.75), vec2(0.42, 0.3)) * step(0.3, h3));
        col = mix(col, wallC * 0.5, l2b(q, vec2(S2.x * (0.82 - 0.6 * h3), 1.02), vec2(0.45, 1.02)) * step(h2, 0.55));
        col *= 0.93 + 0.07 * step(0.12, q.y); }
      else if (tt == ty) { if (rd.y > 0.0) { col = vec3(0.92, 0.91, 0.88) * (1.0 + 0.5 * step(length(vec2((hp.x - 0.5) * S2.x, (hp.z - 0.5) * uL2S.z)), 0.4)); }
        else { col = (h2 < 0.6 ? vec3(0.5, 0.36, 0.24) : vec3(0.46, 0.46, 0.48)) * (0.88 + 0.12 * step(0.12, fract(hp.x * S2.x * 3.0))); } }
      else col = wallC * 0.72;
      col *= 1.0 - 0.5 * hp.z;
      float tf = 0.58 / rd.z;
      if (tf < tt) { vec2 q = (o.xy + rd.xy * tf) * S2; float sx = S2.x * (0.28 + 0.44 * h3); vec3 fcol = 0.25 + 0.5 * vec3(h3, h1, h2);
        float sofa = max(l2b(q, vec2(sx, 0.24), vec2(0.85, 0.24)), l2b(q, vec2(sx, 0.62), vec2(0.85, 0.2)) * step(0.5, h2));
        float tab = max(l2b(q, vec2(S2.x - sx, 0.72), vec2(0.6, 0.04)), max(l2b(q, vec2(S2.x - sx - 0.5, 0.35), vec2(0.04, 0.35)), l2b(q, vec2(S2.x - sx + 0.5, 0.35), vec2(0.04, 0.35)))) * step(h1, 0.6);
        float lamp = max(l2b(q, vec2(S2.x * 0.5, 0.75), vec2(0.025, 0.75)), l2b(q, vec2(S2.x * 0.5, 1.6), vec2(0.2, 0.14))) * step(0.62, h2);
        col = mix(col, fcol * 0.7, sofa); col = mix(col, vec3(0.34, 0.24, 0.16), tab); col = mix(col, vec3(0.95, 0.9, 0.75), lamp); }
      float tp = 0.3 / rd.z;
      if (tp < tt && h2 > 0.35 && uL2K.w < 0.5) { vec2 q = (o.xy + rd.xy * tp) * S2; float px = S2.x * (0.5 + 0.36 * sin(uL2T * (0.22 + h3 * 0.3) + h1 * 40.0));
        float body = l2b(q, vec2(px, 0.76), vec2(0.2 - 0.05 * step(q.y, 0.8), 0.74)); float head = step(length(q - vec2(px, 1.63)), 0.125);
        col = mix(col, 0.12 + 0.3 * vec3(h1, h3, h2), body); col = mix(col, vec3(0.74, 0.56, 0.44), head); }
      float wx = (c.x - uL2W.x) / max(uL2W.z - uL2W.x, 0.001), wy = (c.y - uL2W.y) / max(uL2W.w - uL2W.y, 0.001);
      vec3 cur = h1 < 0.5 ? vec3(0.9, 0.88, 0.82) : vec3(0.62, 0.5, 0.46);
      float cu = h3 > 0.84 ? 1.0 : (h3 > 0.5 ? step(0.86, abs(wx - 0.5) * 2.0) : 0.0);
      col = mix(col, cur * (0.94 + 0.06 * sin(c.x * uL2S.x * 22.0)), cu);
      float bl = step(0.8, h2) * step(0.45 + 0.4 * h1, wy);
      col = mix(col, vec3(0.86, 0.86, 0.84) * (0.9 + 0.1 * step(0.5, fract(wy * 12.0))), bl);
      l2L = h1 < 0.72 ? vec3(1.0, 0.84, 0.62) : vec3(0.8, 0.9, 1.0);
      col = mix(col, wallC * 0.55, 0.8 * smoothstep(70.0, 150.0, l2d));
      float l2fr = 0.0;
      if (fract(uL2M.w) > 0.1) { vec2 fq = fw / max(uL2W.zw - uL2W.xy, vec2(0.001));
        l2fr = max(1.0 - smoothstep(0.02, 0.02 + fq.x, abs(wx - 0.5)), max(1.0 - smoothstep(0.03, 0.03 + fq.x, min(wx, 1.0 - wx)), 1.0 - smoothstep(0.035, 0.035 + fq.y, min(wy, 1.0 - wy)))); }
      l2A = mix(col, vec3(0.03), l2fr); l2Q = mk * l2f;
      float see = uL2S.w * (1.0 - 0.7 * pow(1.0 - vn, 3.0));
      vec3 l2tn = diffuseColor.rgb / max(max(diffuseColor.r, max(diffuseColor.g, diffuseColor.b)), 0.06);
      vec3 l2sc = col * 0.62 * mix(vec3(1.0), l2tn, 0.75 * step(uL2S.w, 0.7));
      diffuseColor.rgb = mix(diffuseColor.rgb, mix(l2sc, vec3(0.6, 0.62, 0.64), l2fr), l2Q * see);
    }
  }
}
#endif
`;
const LR2_N0 = "vec3 iN = normalize(vWN); float lum = dot(emT.rgb, vec3(0.333));", LR2_N1 = "totalEmissiveRadiance *= emT.rgb;";
const LR2_FRAG_NIGHT = `float lum = dot(emT.rgb, vec3(0.333));
      if (l2Q > 0.004) { float l2m = smoothstep(0.1, 0.45, lum); emT.rgb = mix(emT.rgb, l2A * l2L * (0.6 + lum * 0.9), l2m * 0.9 * l2Q); }
      `;
const LR2_FRAG_EMI = `
#ifdef USE_EMISSIVEMAP
  vec4 emT = texture2D(emissiveMap, vUv); emT.rgb = emissiveMapTexelToLinear(emT).rgb;
  ` + LR2_FRAG_NIGHT + `totalEmissiveRadiance *= emT.rgb;
#endif
`;
function lr2Obc(sh) { const u = this.userData.lr2; if (!u || !LR2.on) return; const v = sh.vertexShader; let f = sh.fragmentShader;
  if (f.indexOf("uL2G") >= 0) return;
  const a1 = "#include <project_vertex>", a2 = "#include <map_fragment>";
  if (v.indexOf(a1) < 0 || f.indexOf(a2) < 0) { LR2.ko++; return; }
  Object.assign(sh.uniforms, u);
  sh.vertexShader = "varying vec3 vL2W; varying vec3 vL2N;\n" + v.replace(a1, a1 + "\n" + LR2_VERT);
  f = f.replace(a2, a2 + "\n" + (LR2.fm || LR2_FRAG_MAIN));
  const i0 = f.indexOf(LR2_N0), i1 = f.indexOf(LR2_N1);
  if (i0 >= 0 && i1 > i0) f = f.slice(0, i0) + (LR2.fn || LR2_FRAG_NIGHT) + f.slice(i1);
  else if (f.indexOf("#include <emissivemap_fragment>") >= 0) f = f.replace("#include <emissivemap_fragment>", LR2_FRAG_EMI);
  sh.fragmentShader = (LR2.fh || LR2_FRAG_HEAD) + f; }
function lr2Re() { LR2.rev++; try { winMats.forEach(m => { if (m && m.userData.lr2) m.needsUpdate = true; }); } catch (e) {} }
function lr2Add(m, d) { try { if (!LR2.on || !m || !m.map || !d || m.userData.lr2) return false;
    const V4 = a => new THREE.Vector4(a[0], a[1], a[2], a[3]), M = d.M || [0, 0, 1];
    m.userData.lr2 = { uL2G: { value: V4(d.G) }, uL2W: { value: V4(d.W) }, uL2S: { value: V4(d.S) }, uL2M: { value: new THREE.Vector4(M[0], M[1], M[2], (LR2.n * 13) % 97 + (d.F ? 0.25 : 0)) }, uL2K: LR2.K, uL2T: LR2.T, uL2C: LR2.C };
    const prev = typeof obcOwn === "function" ? obcOwn(m) : null, own = prev && typeof OBC0 !== "undefined" && prev !== OBC0 ? prev : null;
    m.onBeforeCompile = function (sh, r) { if (own) own.call(this, sh, r); lr2Obc.call(this, sh); };
    const k0 = Object.prototype.hasOwnProperty.call(m, "customProgramCacheKey") ? m.customProgramCacheKey : null, kp = THREE.Material.prototype.customProgramCacheKey;
    m.customProgramCacheKey = function () { return (k0 ? k0.call(this) : kp.call(this)) + "|lr2" + LR2.rev; };
    m.needsUpdate = true; LR2.n++; return true; } catch (e) { return false; } }
function lr2Key(im) { try { if (!im) return ""; if (im.tagName === "CANVAS") return "gen"; const s = String(im.currentSrc || im.src || ""), mm = /(fac_[a-z0-9_]+?)(?:_day)?\.jpg/.exec(s); return mm ? mm[1] : ""; } catch (e) { return ""; } }
function lr2Tick() { if (!LR2.on) return; try { const now = performance.now(); LR2.T.value = (now / 1000) % 3600; if (typeof camera !== "undefined" && camera) camera.getWorldPosition(LR2.C.value); /* three ne donne pas cameraPosition aux matériaux Lambert */
    if (LR2.ok) return; if (now - LR2.t1 < 400) return; LR2.t1 = now;
    if (typeof renderer === "undefined" || !renderer) return; if (!renderer.capabilities.isWebGL2) { LR2.on = 0; return; }
    if (typeof winMats === "undefined" || !winMats || !winMats.length) return; if (!LR2.t0) LR2.t0 = now;
    let left = 0; for (let i = 0; i < winMats.length; i++) { const m = winMats[i]; if (!m || !m.map || m.userData.lr2 || m.userData.lr2x) continue; const im = m.map.image; if (!im) { left++; continue; }
      const k = lr2Key(im), d = LR2.def[k]; if (!d || (i < 12 && k === "gen")) { m.userData.lr2x = 1; continue; } lr2Add(m, d); }
    if (!left || now - LR2.t0 > 60000) LR2.ok = 1; } catch (e) {} }
