#!/usr/bin/env python3
# V310.289 : sensation de vitesse façon jeux de référence de Thomas
#  · flou de vitesse sur les côtés (funky_animal_rush, 8.12) : passe ShaderPass après le halo, centre net, active seulement en roulant vite
#  · caméra qui tremble un peu à haute vitesse (xtreme-city-drifting), plus fort hors de la route
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

# 1) la passe de flou, créée avec le halo (jamais recompilée en jeu : on ne change que uK et enabled)
rep("FXR.comp.addPass(FXR.bloom); fxSize(); FXR.on = !/[?&]nofx=1/.test(location.search);",
    "FXR.comp.addPass(FXR.bloom); try { FXR.rb = spdBlurPass(); if (FXR.rb) { FXR.rb.enabled = false; FXR.comp.addPass(FXR.rb); } } catch (e) { FXR.rb = null; } fxSize(); FXR.on = !/[?&]nofx=1/.test(location.search);")

rep("const SHAKE = { k: 0, o: new THREE.Vector3() };",
    """/* V310.289 (jeux de référence de Thomas · funky_animal_rush : « quand on accélère, le flou se met sur les côtés de l'écran, le centre reste net ») : flou radial des bords, 8 échantillons, seulement au-dessus de ~60 km/h */
function spdBlurPass() { if (!THREE.ShaderPass || /[?&]noblur=1/.test(location.search)) return null; return new THREE.ShaderPass({ uniforms: { tDiffuse: { value: null }, uK: { value: 0 }, uA: { value: 1.6 } },
  vertexShader: "varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
  fragmentShader: "uniform sampler2D tDiffuse; uniform float uK; uniform float uA; varying vec2 vUv; void main() { vec2 d = vUv - vec2(0.5, 0.56); float r = length(d * vec2(uA, 1.0)); float m = smoothstep(0.26, 0.78, r) * uK; vec4 c = texture2D(tDiffuse, vUv); if (m < 0.003) { gl_FragColor = c; return; } vec2 st = d * m * 0.011; vec4 a = c; for (int i = 1; i < 8; i++) a += texture2D(tDiffuse, vUv - st * float(i)); gl_FragColor = mix(c, a / 8.0, min(1.0, m * 2.2)); }" }); }
const SPD = { k: 0, s: 0 };
function spdK() { /* 0 à l'arrêt ou en ville tranquille, 1 à fond : seulement en conduisant une voiture (ni avion, ni à pied, ni caméra cinéma, ni carte) */
  let want = 0; try { if (G.started && !G.onFoot && G.ride && G.ride.kind !== "none" && !isPlane(G.ride.kind) && !window.__camK && !(CINE && CINE.on) && !(M3 && M3.on) && !G.inside && !(MIR && MIR.on)) want = Math.pow(clamp((Math.abs(G.car.v) - 17) / 30, 0, 1), 1.25); } catch (e) {}
  SPD.k += (want - SPD.k) * 0.12; if (SPD.k < 0.002) SPD.k = 0; return SPD.k; }
const SHAKE = { k: 0, o: new THREE.Vector3() };""")

# 2) la caméra tremble un peu à haute vitesse (vue extérieure : la vue intérieure a déjà sa vibration)
rep("SHAKE.k *= 0.86; } else SHAKE.o.set(0, 0, 0);",
    "SHAKE.k *= 0.86; } else SHAKE.o.set(0, 0, 0);\n  try { const sp = spdK(); if (sp > 0.01 && camera && !G.fpv) { const T = performance.now() / 1000, off = G.car && G.car.offRoad ? 1.8 : 1, a = sp * 0.035 * off; const ox = (Math.sin(T * 13.1) + Math.sin(T * 21.7 + 0.6) * 0.5) * a, oy = (Math.sin(T * 17.3 + 1.1) + Math.sin(T * 29.3) * 0.4) * a * 0.8; SHAKE.o.x += ox; SHAKE.o.y += oy; camera.position.x += ox; camera.position.y += oy; } } catch (e) {} /* V310.289 (xtreme-city-drifting : « caméra qui tremble un peu à haute vitesse ») */")

# 3) uK mis à jour juste avant le rendu avec halo
rep("FXR.bloom.radius = 0.35 + nk * 0.15; /* V310.251a : plus d'éblouissement la nuit */",
    "FXR.bloom.radius = 0.35 + nk * 0.15; /* V310.251a : plus d'éblouissement la nuit */ if (FXR.rb) { const k = SPD.k; FXR.rb.enabled = k > 0.01; FXR.rb.uniforms.uK.value = k; FXR.rb.uniforms.uA.value = innerWidth / Math.max(1, innerHeight); }")

# 4) hors de la route : on le note sur la voiture pour la caméra
rep("const offRoad = !onRoadC, ok4 = OFFROAD[G.ride", "const offRoad = !onRoadC; c.offRoad = offRoad; const ok4 = OFFROAD[G.ride")
open(P, "w", encoding="utf-8").write(s)
print("ok")
