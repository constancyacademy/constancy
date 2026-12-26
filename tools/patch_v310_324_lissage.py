#!/usr/bin/env python3
"""V310.324 · Un seul lissage à la fois sur ordinateur (• Testeur, 24.12.2026 14h39 : ?toile=1, environ 57 images par seconde en ville contre 52 à 53)
En jeu, l'image est déjà lissée (4 échantillons) dans le rendu à effets, puis recopiée sur une toile lissée une 2e fois pour rien. La toile n'est plus lissée.
Tout ce qui se dessinait directement sur la toile (carte 3D, photo, menus sans étalonnage) passe par une image lissée à part (4 échantillons, profondeur 24 bits, comme la toile d'avant), créée au besoin et rendue 6 s après.
Téléphone : rien ne change (toile déjà sans lissage). Témoin : ?toile=2 (toile lissée, comme avant).
À poser après patch_v310_324_pixels.py. Usage : python3 tools/patch_v310_324_lissage.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const TOI = " in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("antialias: !TOUCH_DEV() && !/[?&]toile=1\\b/.test(location.search), powerPreference", "antialias: !TOUCH_DEV() && !TOI.on, powerPreference")
rep("const SKYP = {}; let renderer = null,", '''/* V310.324 : toile sans 2e lissage · toiRend : dessin direct sur la toile, lissé dans une image à part (carte 3D, photo, menus) */
const TOI = { on: !TOUCH_DEV() && !/[?&]toile=2(&|$)/.test(location.search) && typeof WebGL2RenderingContext !== "undefined" && !!THREE.WebGLMultisampleRenderTarget, rt: null, t: 0, n: 0 };
function toiRend(sc, cam) { const r = renderer; if (!TOI.on || TOI.err || r.getRenderTarget() || !r.capabilities.isWebGL2) { r.render(sc, cam); return; }
  try { const c = r.domElement, w = c.width, h = c.height; if (!TOI.rt) { TOI.rt = new THREE.WebGLMultisampleRenderTarget(w, h, { format: THREE.RGBAFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, stencilBuffer: true }); TOI.rt.samples = 4; TOI.rt.texture.generateMipmaps = false; } else if (TOI.rt.width !== w || TOI.rt.height !== h) TOI.rt.setSize(w, h);
    if (!TOI.sc) { const m = new THREE.ShaderMaterial({ uniforms: { t: { value: null } }, vertexShader: "varying vec2 v; void main() { v = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }", fragmentShader: "uniform sampler2D t; varying vec2 v; void main() { gl_FragColor = vec4(texture2D(t, v).rgb, 1.0); }", depthTest: false, depthWrite: false, toneMapped: false, fog: false }); m.userData.noGfx = 1; const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; TOI.sc = new THREE.Scene(); TOI.sc.add(q); TOI.cam = new THREE.Camera(); TOI.m = m; }
    r.setRenderTarget(TOI.rt); r.render(sc, cam); r.setRenderTarget(null); const I = r.info.render, c0 = I.calls, t0 = I.triangles, ar = r.info.autoReset; r.info.autoReset = false; TOI.m.uniforms.t.value = TOI.rt.texture; try { r.render(TOI.sc, TOI.cam); } finally { r.info.autoReset = ar; I.calls = c0; I.triangles = t0; } TOI.t = performance.now(); TOI.n++; if (!TOI.iv) TOI.iv = setInterval(() => { if (TOI.rt && performance.now() - TOI.t > 6000) { TOI.rt.dispose(); TOI.rt = null; } }, 3000);
  } catch (e) { TOI.err = 1; console.warn("lissage", e); r.setRenderTarget(null); r.render(sc, cam); } }
const SKYP = {}; let renderer = null,''')
rep("dans le rendu */ renderer.render(scene, camera); mmglDraw();", "dans le rendu */ toiRend(scene, camera); mmglDraw();")
rep("if (!renderer) return; renderer.render(scene, camera); const src", "if (!renderer) return; toiRend(scene, camera); const src")
rep("&& (!rt || (typeof FXR", "&& (!rt || rt === TOI.rt || (typeof FXR")   # l'image lissée est l'image du jeu : même étalonnage
open(f, "w", encoding="utf-8").write(s)
print("posé")
