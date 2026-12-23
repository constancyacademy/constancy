# V310.322 · L0e · 60 i/s en conduite : flou de vitesse presque gratuit
#   Mesure du • Testeur sur l'iMac (V310.321, 23.12.2026 12h53, 4,2 Mpx, qualité gelée, même trajet) : 51 puis 22 i/s avec le flou de vitesse,
#   44 à 60 sans (?noblur=1). Le halo ne coûte presque rien. Le frein : la passe du flou de vitesse, 8 lectures par pixel en pleine définition,
#   plus le mélange du halo dans l'image lissée (4 échantillons) qui la précédait.
#   Le flou de vitesse est validé (V310.289) : même formule, même masque (centre net, bords étirés vers le centre, 8 échantillons), même dosage.
#   Ce qui change : les 7 échantillons étirés se lisent dans une copie réduite de l'image (1/3 de la définition par défaut), et le mélange se fait
#   dans la dernière passe, celle qui pose déjà le halo et la couleur. Plus aucune passe pleine définition en plus quand la voiture roule vite.
#     1. Copie réduite : image + halo, moyenne de chaque pavé de pixels (4 lectures voisines).
#     2. Étirement : 7 lectures dans la copie réduite, seulement là où le masque n'est pas nul.
#     3. Dernière passe (pleine définition) : image + halo comme à l'arrêt, puis mélange avec l'étirement sur les bords seulement (1 lecture de plus).
#   Témoins : ?flouv=0 (flou de vitesse de la 321, 8 lectures en pleine définition) · ?flouv=2, ?flouv=4 (copie à la moitié, au quart) · ?flouv=1
#   (copie pleine définition, sert de référence aux essais) · ?noblur=1 (aucun flou de vitesse, comme avant).
#   Compteur ?fps=1 : « vitesse 1/3 » (définition de la copie).
# usage : python3 tools/patch_v310_322_flou.py index.html (base : V310.321, avec ou sans le nouveau rendu du • Graphiste)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
assert "function grSet(m)" in s and "function spdBlurPass()" in s, "base attendue : V310.321"

# 1. le flou de vitesse allégé n'est pas une passe de plus : il est dessiné par la passe du halo, à la place de son mélange final
rep('try { FXR.rb = spdBlurPass(); if (FXR.rb) { FXR.rb.enabled = false; FXR.comp.addPass(FXR.rb); } } catch (e) { FXR.rb = null; }',
    'try { FXR.rb = spdBlurPass(); if (FXR.rb) { FXR.rb.enabled = false; if (FXR.rb.lite) spdBlurHook(); else FXR.comp.addPass(FXR.rb); } } catch (e) { FXR.rb = null; }')

# 2. la copie réduite suit la taille de l'image
rep('FXR.bloom.setSize(Math.max(2, Math.round(w * renderer.getPixelRatio() / 3)), Math.max(2, Math.round(h * renderer.getPixelRatio() / 3))); }',
    'FXR.bloom.setSize(Math.max(2, Math.round(w * renderer.getPixelRatio() / 3)), Math.max(2, Math.round(h * renderer.getPixelRatio() / 3))); if (FXR.rb && FXR.rb.lite) FXR.rb.setSize(FXR.comp.renderTarget1.width, FXR.comp.renderTarget1.height); /* V310.322 */ }')

# 3. choix du flou : allégé par défaut, celui de la 321 avec ?flouv=0 ou ?gr=0
rep('function spdBlurPass() { if (!THREE.ShaderPass || /[?&]noblur=1/.test(location.search)) return null; return new THREE.ShaderPass({',
    'function spdBlurPass() { if (!THREE.ShaderPass || /[?&]noblur=1/.test(location.search)) return null; if (FLV.div > 0 && GR.on && FXR.bloom && FXR.bloom.fsQuad) { try { return spdBlurLite(); } catch (e) {} } /* V310.322 : flou de vitesse sur copie réduite · sinon celui de la 321 */ return new THREE.ShaderPass({')

# 4. le flou allégé
rep('const SPD = { k: 0, s: 0 };', r'''/* V310.322 · L0e · 60 i/s en conduite (mesure du • Testeur sur l'iMac, 23.12 12h53 : 22 i/s avec le flou de vitesse, 44 à 60 sans · 8 lectures par pixel en pleine définition) : même formule, même masque, même dosage que le flou validé (V310.289), mais les 7 échantillons étirés se lisent dans une copie réduite de l'image, et le mélange se fait dans la dernière passe (halo, couleur) · témoins ?flouv=0 (flou de la 321), ?flouv=2 ?flouv=4 (copie à la moitié, au quart), ?flouv=1 (copie pleine définition : référence des essais) */
const FLV = { div: (m => m ? +m[1] : 3)(/[?&]flouv=([0-4])\b/.exec(location.search)) };
function spdBlurLite() { const B = FXR.bloom, V = "varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
    mk = (uniforms, fragmentShader) => new THREE.ShaderMaterial({ uniforms, vertexShader: V, fragmentShader, depthTest: false, depthWrite: false }),
    uK = { value: 0 }, uA = { value: 1.6 }, uGr = { value: new THREE.Vector2(1, 1) }, uT = { value: new THREE.Vector2(0, 0) }, tS = { value: null }, tB = { value: null }, op = { value: 1 },
    o = { minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, format: THREE.RGBAFormat, depthBuffer: false, stencilBuffer: false },
    M = "vec2 d = vUv - vec2(0.5, 0.56); float m = smoothstep(0.26, 0.78, length(d * vec2(uA, 1.0))) * uK;"; /* le masque du flou validé : nul au centre, plein sur les bords */
  const p = { lite: 1, div: FLV.div, enabled: false, uniforms: { uK, uA, uGr }, a: new THREE.WebGLRenderTarget(2, 2, o), b: new THREE.WebGLRenderTarget(2, 2, o), nul: new THREE.MeshBasicMaterial({ visible: false }) };
  p.a.texture.generateMipmaps = false; p.b.texture.generateMipmaps = false;
  /* 1. copie réduite : image + halo, moyenne du pavé (4 lectures voisines) */
  p.mD = mk({ tS, tB, opacity: op, uT }, "uniform sampler2D tS; uniform sampler2D tB; uniform float opacity; uniform vec2 uT; varying vec2 vUv;\nvoid main() { vec3 s = (texture2D(tS, vUv - uT).rgb + texture2D(tS, vUv + vec2(uT.x, -uT.y)).rgb + texture2D(tS, vUv + vec2(-uT.x, uT.y)).rgb + texture2D(tS, vUv + uT).rgb) * 0.25; vec4 b = clamp(texture2D(tB, vUv) * opacity, 0.0, 1.0); gl_FragColor = vec4(clamp(s + b.rgb * b.a, 0.0, 1.0), 1.0); }");
  /* 2. étirement vers le centre : les 7 échantillons du flou validé, lus dans la copie réduite */
  p.mR = mk({ tD: { value: p.a.texture }, uK, uA }, "uniform sampler2D tD; uniform float uK; uniform float uA; varying vec2 vUv;\nvoid main() { " + M + " if (m < 0.003) { gl_FragColor = texture2D(tD, vUv); return; } vec2 st = d * m * 0.011; vec4 a = vec4(0.0); for (int i = 1; i < 8; i++) a += texture2D(tD, vUv - st * float(i)); gl_FragColor = a / 7.0; }");
  /* 3. dernière passe : image + halo comme à l'arrêt, mélange sur les bords (même dosage : 1/8 d'image nette, 7/8 d'étirement à plein), couleur */
  p.mF = mk({ tS, tB, opacity: op, tL: { value: p.b.texture }, uK, uA, uGr }, "uniform sampler2D tS; uniform sampler2D tB; uniform sampler2D tL; uniform float opacity; uniform float uK; uniform float uA; varying vec2 vUv;\n" + GR.F + "void main() { vec4 b = clamp(texture2D(tB, vUv) * opacity, 0.0, 1.0); vec3 c = clamp(texture2D(tS, vUv).rgb + b.rgb * b.a, 0.0, 1.0); " + M + " if (m >= 0.003) c = mix(c, texture2D(tL, vUv).rgb, min(1.0, m * 2.2) * 0.875); gl_FragColor = vec4(cGr(c), 1.0); }");
  p.setSize = (w, h) => { const dv = Math.max(1, p.div), lw = Math.max(2, Math.ceil(w / dv)), lh = Math.max(2, Math.ceil(h / dv)); p.a.setSize(lw, lh); p.b.setSize(lw, lh); const k = dv > 1 ? dv / 4 : 0; uT.value.set(k / Math.max(1, w), k / Math.max(1, h)); };
  p.draw = (r, s, bt, k) => { const q = B.fsQuad, ac = r.autoClear; r.autoClear = false; try { tS.value = s; tB.value = bt; op.value = k; q.material = p.mD; r.setRenderTarget(p.a); q.render(r); q.material = p.mR; r.setRenderTarget(p.b); q.render(r); q.material = p.mF; r.setRenderTarget(null); q.render(r); } finally { r.autoClear = ac; } };
  return p; }
function spdBlurHook() { /* la passe du halo calcule son halo comme d'habitude, sans rien dessiner à l'écran, puis le flou allégé dessine l'image finale */ const B = FXR.bloom, rb = FXR.rb; if (!B || !rb || !rb.lite || B.__r0) return; const r0 = B.__r0 = B.render;
  B.render = function (renderer, writeBuffer, readBuffer, deltaTime, maskActive) { if (!rb.enabled || !this.renderToScreen) return r0.call(this, renderer, writeBuffer, readBuffer, deltaTime, maskActive);
    const c0 = this.materialCopy, b0 = this.basic; this.materialCopy = rb.nul; this.basic = rb.nul; try { r0.call(this, renderer, writeBuffer, readBuffer, deltaTime, maskActive); } finally { this.materialCopy = c0; this.basic = b0; }
    rb.draw(renderer, readBuffer.texture, this.renderTargetsHorizontal[0].texture, this.copyUniforms.opacity.value); }; }
const SPD = { k: 0, s: 0 };''')

# 5. compteur ?fps=1
rep('${SUNSH && SUNSH.on && !SUNSH.cut ? " · ombres" : ""}',
    '${SUNSH && SUNSH.on && !SUNSH.cut ? " · ombres" : ""}${typeof FXR !== "undefined" && FXR.rb ? " · vitesse 1/" + (FXR.rb.lite ? FXR.rb.div : 1) : ""}')
open(p, "w", encoding="utf-8").write(s)
print("ok")
