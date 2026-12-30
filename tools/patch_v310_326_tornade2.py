#!/usr/bin/env python3
"""• Développeur · Multijoueur, 30.12.2026 · TORNADE2, VARIANTE COUPÉE PAR DÉFAUT (?tornade2=1), à montrer finie à Thom avant toute mise en service.
Demande du coordinateur (30.12) : Le regard neuf n'a pas vu la tornade, violette sur un ciel violet. La détacher du ciel sans toucher à son dessin.
· Une lueur d'orage froide derrière elle, au ras de l'horizon : La colonne et le bas du nuage se découpent en silhouette. Plus forte à chaque éclair et pendant les 12 premières secondes.
· Des débris clairs tournent autour de la colonne.
· De nuit seulement. Le dessin gelé (HOR.make) n'est pas modifié. Sans ?tornade2=1, rien n'est créé.
Après patch_v310_326_tempete.py. Usage : python3 tools/patch_v310_326_tornade2.py index.html · rejouable."""
MARQUE = "const TOR2 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("/* V310.326 · TEMPETE1 :", r"""/* V310.326 · TORNADE2 : variante d'essai, coupée par défaut · ?tornade2=1 : lueur d'orage derrière la tornade et débris clairs autour */
const TOR2 = { on: /[?&]tornade2=1\b/.test(location.search), U: null, C: [0.42, 0.95, 0.98], F: 0.95, N: 130 };
function tor2Make() { const T = TOR2; if (!T.on || T.U || !HOR.m) return; const U = T.U = { uT: HOR.U.uT, uG: { value: 0 }, uK: HOR.U.uK, uC: { value: new THREE.Color(...T.C) }, uP: { value: 1 } };
  const g = new THREE.PlaneGeometry(900, 330); g.translate(0, 155, 0); const a = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, fog: false,
    vertexShader: "varying vec2 vP; void main() { vP = position.xy / 520.0; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
    fragmentShader: "uniform float uG, uK; uniform vec3 uC; varying vec2 vP; void main() { float x = vP.x / 0.34, y = max(0.0, vP.y) / 0.46, a = exp(-x * x - y * y * 1.1) * uG * uK * smoothstep(1.27, 0.9, abs(x)) * smoothstep(1.32, 1.0, y); if (a < 0.01) discard; gl_FragColor = vec4(mix(uC, vec3(1.0), 0.35 * a), a); }" }));
  a.position.z = -6; a.renderOrder = -0.6; a.frustumCulled = true; a.userData.keepDraw = 1; a.name = "lueur"; HOR.m.add(a);
  const n = T.N, p = new Float32Array(n * 3), q = new Float32Array(n * 4); let r = 4242; const h = () => (r = (r * 16807) % 2147483647) / 2147483647; for (let i = 0; i < n; i++) { p[i * 3 + 1] = 5 + 225 * Math.pow(h(), 1.5); q[i * 4] = h() * 6.283; q[i * 4 + 1] = 1.15 + h() * 1.5; q[i * 4 + 2] = 0.9 + h() * 1.1; q[i * 4 + 3] = 2.2 + 4.2 * h() * h(); }
  const b = new THREE.BufferGeometry(); b.setAttribute("position", new THREE.BufferAttribute(p, 3)); b.setAttribute("aQ", new THREE.BufferAttribute(q, 4)); b.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 120, 0), 220);
  const c = new THREE.Points(b, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, fog: false,
    vertexShader: "uniform float uT, uP; attribute vec4 aQ; varying float vL; void main() { float y = position.y / 520.0, base = 0.45, d = clamp((base + 0.06 - y) / base, 0.0, 1.0), ax = (sin(y * 8.0 + uT * 0.35) * 0.02 + sin(y * 17.0 - uT * 0.6) * 0.007) * d + d * d * 0.09 * sin(uT * 0.09 + 0.8), r = 0.026 + 0.05 * (1.0 - d) + 0.2 * pow(1.0 - d, 6.0), w = aQ.x + uT * aQ.z; vL = 0.55 + 0.45 * sin(w); vec4 m = modelViewMatrix * vec4((ax + cos(w) * r * aQ.y) * 520.0, position.y + sin(uT * 0.7 + aQ.x * 3.0) * 4.0, 4.0 + sin(w) * r * 200.0, 1.0); gl_Position = projectionMatrix * m; gl_PointSize = max(1.8, aQ.w * uP / -m.z); }",
    fragmentShader: "uniform float uG, uK; varying float vL; void main() { vec2 e = gl_PointCoord - 0.5; float a = smoothstep(0.5, 0.25, length(e)) * min(1.0, uG * 1.2) * uK * vL; if (a < 0.02) discard; gl_FragColor = vec4(0.86, 0.97, 1.0, a); }" }));
  c.renderOrder = -0.4; c.userData.keepDraw = 1; c.name = "debris"; HOR.m.add(c); }
function tor2Tick() { const T = TOR2; if (!T.on || !T.U) return; const n = typeof nightK === "number" ? nightK : 0, a = HOR.t - TEMP1.t0, d = TEMP1.att || a < 12 ? 1 : Math.max(0.6, 1 - (a - 12) * 0.05); T.U.uG.value = n * Math.min(1, T.F * d + 0.3 * HOR.U.uF.value); T.U.uP.value = (renderer.getDrawingBufferSize ? renderer.getDrawingBufferSize(TOR2.v || (TOR2.v = new THREE.Vector2())).y : innerHeight) * camera.projectionMatrix.elements[5] * 0.5 * TEMP1.s; }
/* V310.326 · TEMPETE1 :""")
rep('m.name = "menace"; scene.add(m); };', 'm.name = "menace"; scene.add(m); tor2Make(); };')
rep("if (scene.fog) U.uB.value.copy(scene.fog.color); };", "if (scene.fog) U.uB.value.copy(scene.fog.color); tor2Tick(); };")
open(f, "w", encoding="utf-8").write(s)
print("variante posée")
