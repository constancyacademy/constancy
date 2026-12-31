#!/usr/bin/env python3
"""• Développeur · Multijoueur, 31.12.2026 · TORNADE2 [V2], VARIANTE COUPÉE PAR DÉFAUT (?tornade2=1), à montrer finie à Thom avant toute mise en service.
Le regard neuf n'a pas vu la tornade : [V1] (lueur turquoise dès la 1re seconde) lue comme une aurore, colonne coupée par les tours et cachée par la flèche.
[V2] : Une vraie apparition. Avant la 1re paie, le nuage d'orage seul. À la 1re paie, l'entonnoir descend du nuage et touche le sol, dans l'axe de l'avenue
(mesuré avec ciel.js : seul endroit où il est dégagé du nuage au sol), au moment où la voiture tourne et où le faisceau du client s'éteint.
· Éclairs brefs derrière lui (lueur froide et discrète entre deux), débris et poussière qui tournent au pied.
· La descente est celle du dessin d'origine (uC). HOR.make n'est pas modifié. Sans ?tornade2=1, rien n'est créé ni changé.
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

rep("/* V310.326 · TEMPETE1 :", r"""/* V310.326 · TORNADE2 : variante d'essai, coupée par défaut · ?tornade2=1 : l'entonnoir descend du nuage à la 1re paie, éclairs derrière lui, débris au pied */
const TOR2 = { on: /[?&]tornade2=1\b/.test(location.search), U: null, C: [0.6, 0.72, 0.95], F: 0.26, E: 0.6, N: 150, c: -1, w: 0, S: [1.1, 1.6, 1.85], O: [-1, 1, -0.8, 0.8, -0.6, 0.6, 0, 0.08, -0.08, 0.2, -0.2] };
/* à côté de la flèche si l'entonnoir y est dégagé (du nuage au sol pendant l'apparition), sinon dans l'axe de l'avenue */
function tor2Vise(axe, L) { const T = TOR2, w = 20 * TEMP1.s / L, k = Math.min(0.24, 0.42 * Math.atan(Math.tan(camera.fov * Math.PI / 360) * camera.aspect)), note = o => { let n = 0; for (const h of T.w > 5 ? [58, 110] : [26, 90]) for (const j of [-w, 0, w]) if (tqVoit(axe + o + j, L, h)) n++; return n; }; if (T.o != null && Math.abs(T.o) > 0.08 && T.a === axe && note(T.o) === 6) return axe + T.o; let m = 0, ms = -1; for (const q of T.O) { const n = note(q * k); if (n > ms) { ms = n; m = q * k; if (n === 6) break; } } T.o = m; T.a = axe; return axe + m; }
function tor2Make() { const T = TOR2; if (!T.on || T.U || !HOR.m) return; TEMP1.S = T.S; const U = T.U = { uT: HOR.U.uT, uG: { value: 0 }, uK: HOR.U.uK, uD: { value: 0 }, uC: { value: new THREE.Color(...T.C) }, uP: { value: 1 } };
  const g = new THREE.PlaneGeometry(760, 300); g.translate(0, 140, 0); const a = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, fog: false,
    vertexShader: "varying vec2 vP; void main() { vP = position.xy / 520.0; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
    fragmentShader: "uniform float uG, uK; uniform vec3 uC; varying vec2 vP; void main() { float x = vP.x / 0.29, y = max(0.0, vP.y) / 0.42, a = exp(-x * x - y * y * 1.1) * uG * uK * smoothstep(1.27, 0.9, abs(x)) * smoothstep(1.32, 1.0, y); if (a < 0.01) discard; gl_FragColor = vec4(mix(uC, vec3(1.0), 0.4 * a), a); }" }));
  a.position.z = -6; a.renderOrder = -0.6; a.userData.keepDraw = 1; a.name = "lueur"; HOR.m.add(a);
  const n = T.N, p = new Float32Array(n * 3), q = new Float32Array(n * 4); let r = 4242; const h = () => (r = (r * 16807) % 2147483647) / 2147483647; for (let i = 0; i < n; i++) { const k = i < 40 ? 2 : i < 115 ? 1 : 0; // 2 poussière, 1 débris au pied, 0 débris le long de la colonne
    p[i * 3 + 1] = k === 2 ? 18 + 44 * h() : k ? 20 + 75 * h() : 50 + 70 * h(); q[i * 4] = h() * 6.283; q[i * 4 + 1] = k === 2 ? 14 + 34 * h() : k ? 16 + 44 * h() : 16 + 22 * h(); q[i * 4 + 2] = k === 2 ? 0.8 + 0.5 * h() : 1.5 + 1.3 * h(); q[i * 4 + 3] = k === 2 ? -(18 + 16 * h()) : 2.8 + 4 * h() * h(); }
  const b = new THREE.BufferGeometry(); b.setAttribute("position", new THREE.BufferAttribute(p, 3)); b.setAttribute("aQ", new THREE.BufferAttribute(q, 4)); b.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 90, 0), 190);
  const c = new THREE.Points(b, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, fog: false,
    vertexShader: "uniform float uT, uP, uD; attribute vec4 aQ; varying vec2 vL; void main() { float y = position.y / 520.0, d = clamp((0.45 + 0.06 - y) / 0.45, 0.0, 1.0), ax = (sin(y * 8.0 + uT * 0.35) * 0.02 + sin(y * 17.0 - uT * 0.6) * 0.007) * d + d * d * 0.09 * sin(uT * 0.09 + 0.8), w = aQ.x + uT * aQ.z, s = sin(w); vL = vec2(0.6 + 0.4 * s, step(aQ.w, 0.0)); vec4 m = modelViewMatrix * vec4(ax * 520.0 + cos(w) * aQ.y * (0.5 + 0.5 * uD), 14.0 + (position.y - 14.0) * uD + sin(uT * 1.3 + aQ.x * 3.0) * 3.0, 5.0 + s * aQ.y * 0.5, 1.0); gl_Position = projectionMatrix * m; gl_PointSize = max(1.6, abs(aQ.w) * uP / -m.z); }",
    fragmentShader: "uniform float uD, uK; varying vec2 vL; void main() { float e = length(gl_PointCoord - 0.5), a = mix(step(abs(gl_PointCoord.x - 0.5) * 0.5 + abs(gl_PointCoord.y - 0.5), 0.3) * vL.x, smoothstep(0.5, 0.0, e) * 0.34, vL.y) * uD * uK; if (a < 0.02) discard; gl_FragColor = vec4(mix(vec3(1.0, 0.66, 0.34) * (0.55 + 0.45 * vL.x), vec3(0.62, 0.52, 0.72), vL.y), a); }" }));
  c.renderOrder = -0.4; c.userData.keepDraw = 1; c.name = "debris"; HOR.m.add(c); }
/* c : descente de l'entonnoir, de 0 (nuage seul) à 1 (au sol) · w : temps depuis la 1re paie, en jeu */
function tor2Tick(dt) { const T = TOR2, M = TEMP1; if (!T.on || !T.U) return; const n = typeof nightK === "number" ? nightK : 0;
  if (M.st === 1) { if (T.c < 0) T.c = M.n ? 1 : 0; if (M.n) { T.w += dt; T.c = Math.min(1, T.c + dt / 1.05); if (T.w < 5) HOR.ft = Math.min(HOR.ft, T.w < 0.1 ? 0 : 0.9); } HOR.U.uC.value = T.c * (0.55 + T.c * (1.35 - 0.9 * T.c)); }
  const c = Math.max(0, T.c), d = clamp((HOR.U.uC.value - 0.7) / 0.3, 0, 1); T.U.uD.value = d; T.U.uG.value = n * Math.min(0.9, T.F * (T.w ? Math.min(1, T.w * 4) : c) * (T.w < 20 ? 1.7 : 1) + T.E * HOR.U.uF.value * (0.35 + 0.65 * Math.min(1, c * 3)));
  T.U.uP.value = renderer.getDrawingBufferSize(T.v || (T.v = new THREE.Vector2())).y * camera.projectionMatrix.elements[5] * 0.5 * M.s; }
/* V310.326 · TEMPETE1 :""")
rep('m.name = "menace"; scene.add(m); };', 'm.name = "menace"; scene.add(m); tor2Make(); };')
rep("if (scene.fog) U.uB.value.copy(scene.fog.color); };", "if (scene.fog) U.uB.value.copy(scene.fog.color); tor2Tick(dt); };")
rep("function tqVise(axe, L) { ", "function tqVise(axe, L) { if (TOR2.on && TEMP1.n) return tor2Vise(axe, L); ")
rep("if (T.re || !tqVoit(T.but, T.L, 90))", "if (T.re || TOR2.on || !tqVoit(T.but, T.L, 90))")
rep("r = T.vc ? Math.min(0.05,", "r = TOR2.on && TOR2.c < 0.1 ? 0.5 : T.vc ? Math.min(0.05,")
open(f, "w", encoding="utf-8").write(s)
print("variante posée")
