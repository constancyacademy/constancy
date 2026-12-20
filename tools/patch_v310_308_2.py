# V310.308.2 · refus de Thomas (20.12 14h22) : voiture noire, traînées géantes, neige invisible, ville fantôme de loin, carte dézoomée
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# 1 · VOITURE NOIRE : les reflets (V310.294.1) clonaient les matériaux, la copie transformait les couleurs de la saleté en nombres,
#     au changement de saleté suivant la carrosserie passait en « non-nombre » = noire sur vraie carte graphique
rep('const c = m.clone(); if (m.hasOwnProperty("onBeforeCompile")) c.onBeforeCompile = m.onBeforeCompile;',
    'const c = m.clone(); for (const k of ["c0", "e0", "p0"]) if (m.userData[k] && m.userData[k].isColor) c.userData[k] = m.userData[k].clone(); /* V310.308.2 : couleurs de la saleté gardées (sinon voiture noire) */ if (m.hasOwnProperty("onBeforeCompile")) c.onBeforeCompile = m.onBeforeCompile;')
rep('(Array.isArray(m.material) ? m.material : [m.material]).forEach(x => { if (!x.userData || !x.userData.c0) return; const k = d * (x.transparent ? 0.35 : 0.6);',
    '(Array.isArray(m.material) ? m.material : [m.material]).forEach(x => { if (!x.userData || x.userData.c0 == null) return; for (const q of ["c0", "e0", "p0"]) if (typeof x.userData[q] === "number") x.userData[q] = new THREE.Color(x.userData[q]); /* V310.308.2 */ const k = d * (x.transparent ? 0.35 : 0.6);')
# 2 · traînées néon de la Constancy City : elles s'effacent avant d'arriver sous la caméra (plus de grandes bandes colorées sur la route)
rep('const f = (1 - age) * (1 - age) * H[i].k * (0.7 + 0.5 * nk) * Math.min(1, i / 2 + 0.3);',
    'const f = (1 - age) * (1 - age) * H[i].k * (0.7 + 0.5 * nk) * Math.min(1, i / 2 + 0.3) * clamp((Math.hypot(vx, vy, vz) - 4) / 8, 0, 1); /* V310.308.2 */')
# 3 · NEIGE QUI TOMBE : rideau de flocons calculé par la carte graphique (1 seul dessin, plus de boucle par flocon), 4 fois plus dense, dès le titre et le rêve
a = s.index('function xmasSnowInit() {'); b = s.index('\n', a)
s = s[:a] + r'''function xmasSnowInit() { /* V310.308.2 (Thomas 20.12 : « de la neige visible, c'était la base ») : les flocons suivent la caméra dans un volume fixe du monde, animés par la carte graphique */
  const N = TOUCH_DEV() ? 2800 : 5600, A = new Float32Array(N * 3), S = new Float32Array(N); for (let i = 0; i < N * 3; i++) A[i] = Math.random(); for (let i = 0; i < N; i++) S[i] = 0.55 + Math.random() * 0.75;
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(A, 3)); g.setAttribute("aS", new THREE.BufferAttribute(S, 1));
  const c = document.createElement("canvas"); c.width = c.height = 32; const x = c.getContext("2d"), gr = x.createRadialGradient(16, 16, 1, 16, 16, 15); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.45, "rgba(244,248,255,0.8)"); gr.addColorStop(1, "rgba(230,240,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 32, 32);
  XM.snowU = { uT: { value: 0 }, uCam: { value: new THREE.Vector3() }, uBox: { value: new THREE.Vector3(56, 34, 56) }, uPx: { value: 500 }, uOp: { value: 1 }, map: { value: new THREE.CanvasTexture(c) } };
  const m = new THREE.ShaderMaterial({ uniforms: XM.snowU, transparent: true, depthWrite: false, fog: false,
    vertexShader: "attribute float aS; uniform float uT; uniform vec3 uCam; uniform vec3 uBox; uniform float uPx; varying float vA;\nvoid main() { vec3 B = uBox; float sp = 1.2 + aS * 1.1, y0 = uCam.y - B.y * 0.35; vec3 w;\n w.y = y0 + mod(position.y * B.y - uT * sp, B.y);\n w.x = uCam.x - B.x * 0.5 + mod(position.x * B.x - uCam.x + sin(uT * (0.5 + aS * 0.5) + position.z * 60.0) * 0.8, B.x);\n w.z = uCam.z - B.z * 0.5 + mod(position.z * B.z - uCam.z + uT * 0.3, B.z);\n vec4 mv = viewMatrix * vec4(w, 1.0); gl_Position = projectionMatrix * mv; float d = max(-mv.z, 0.05), hz = length(w.xz - uCam.xz) / (B.x * 0.5), vy = (w.y - y0) / B.y;\n vA = (1.0 - smoothstep(0.72, 1.0, hz)) * smoothstep(0.0, 0.06, vy) * (1.0 - smoothstep(0.92, 1.0, vy)) * smoothstep(0.5, 1.8, d);\n gl_PointSize = clamp(0.28 * aS * uPx * projectionMatrix[1][1] / d, 1.6, uPx * 0.045); }",
    fragmentShader: "uniform sampler2D map; uniform float uOp; varying float vA;\nvoid main() { vec4 t = texture2D(map, gl_PointCoord); float a = t.a * vA * uOp; if (a < 0.02) discard; gl_FragColor = vec4(vec3(0.95, 0.97, 1.0) * t.rgb, a); }" });
  m.userData.noSnow = true; XM.snow = new THREE.Points(g, m); XM.snow.frustumCulled = false; XM.snow.renderOrder = 6; XM.snow.visible = false; scene.add(XM.snow); }
function snowFallTick(dt) { if (!(XM.day >= 1) || !camera || !renderer) return; if (G.mode !== "play" && G.mode !== "title") { if (XM.snow) XM.snow.visible = false; return; } if (!XM.snow) xmasSnowInit();
  const sn = XM.snow, cp = camera.position, hi = cp.y - Math.max(0, GH(cp.x, cp.z)) > 90; sn.visible = !G.inside && !G.map3d && !hi; if (!sn.visible) return; const U = XM.snowU; U.uT.value += Math.min(dt, 0.1); U.uCam.value.copy(cp); U.uPx.value = renderer.domElement.height * 0.5; }''' + s[b:]
rep('if (XM.day == null) { XM.day = xmasDay(); if (!XM.day) { XM.off = true; return; } } if (G.mode !== "play" || !G.playT0 || performance.now() - G.playT0 < 12000) return;',
    'if (XM.day == null) { XM.day = xmasDay(); if (!XM.day) { XM.off = true; return; } } try { snowFallTick(dt); } catch (e) {} /* V310.308.2 : neige dès le titre et le rêve */ if (G.mode !== "play" || !G.playT0 || performance.now() - G.playT0 < 12000) return;')
a = s.index('  if (XM.day >= 1) { if (!XM.snow) xmasSnowInit(); /* V310.204 : dès le 1er décembre */'); b = s.index('a.needsUpdate = true; } }', a) + len('a.needsUpdate = true; } }')
assert b - a < 700, b - a
s = s[:a] + '  /* V310.308.2 : neige qui tombe dans snowFallTick */' + s[b:]
# 4 · VILLE DE NUIT VUE DE LOIN (Thomas : « on a l'impression que la ville est fantôme ») : phares et feux du trafic jusqu'à 3 km quand on regarde d'en haut,
#     plus gros avec l'altitude, lampadaires en points de lumière vus d'en haut, vue d'ensemble de la carte assombrie la nuit
rep('const k = clamp((nightK - 0.25) / 0.45, 0, 1); CARL.head.material.opacity = k;',
    '{ const cp = camera.position, agl = cp.y - Math.max(0, GH(cp.x, cp.z)), hiC = agl > 120 || !!G.map3d, o0 = target(); CARL.cx = G.map3d && typeof M3 !== "undefined" ? M3.x : hiC ? cp.x : o0.x; CARL.cz = G.map3d && typeof M3 !== "undefined" ? M3.z : hiC ? cp.z : o0.z; CARL.R = hiC ? Math.min(3200, 900 + agl * 1.3) : 900; CARL.agl = agl; CARL.dC = G.map3d && typeof M3 !== "undefined" ? Math.hypot(cp.x - M3.x, cp.y, cp.z - M3.z) : agl; } /* V310.308.2 */\n  const k = clamp((nightK - 0.25) / 0.45, 0, 1); { const wpx = (CARL.agl > 120 || G.map3d) ? CARL.dC / Math.max(200, innerHeight * 0.5) : 0; CARL.head.material.size = Math.max(2.6, 3.6 * wpx); CARL.tail.material.size = Math.max(1.4, 2.8 * wpx); } try { lampGlowTick(k); } catch (e) {} CARL.head.material.opacity = k;')
rep('CARL.head = mk(0xfffaf0, 2.6); CARL.tail = mk(0xff2418, 1.4);', 'CARL.head = mk(0xfffaf0, 2.6); CARL.tail = mk(0xff2418, 1.4); CARL.head.layers.enable(1); CARL.tail.layers.enable(1); /* V310.308.2 : visibles aussi sous la vue d\'ensemble de la carte */')
rep('traffic.forEach(a => { if (a.gone || !a.mesh || n + 2 > H.count) return; const d = Math.hypot(a.x - o.x, a.z - o.z); if (d > 900) return;',
    'traffic.forEach(a => { if (a.gone || !a.mesh || n + 2 > H.count) return; const d = Math.hypot(a.x - CARL.cx, a.z - CARL.cz); if (d > CARL.R) return;')
rep('if (Math.abs(p.x - o.x) > 900 || Math.abs(p.z - o.z) > 900) return;', 'if (Math.abs(p.x - CARL.cx) > CARL.R || Math.abs(p.z - CARL.cz) > CARL.R) return;')
rep('function updateCarLights() {', r'''function lampGlowTick(k) { /* V310.308.2 (Thomas : « en dézoomant, on est censé voir la ville vraiment éclairée ») : vue d'en haut la nuit, lampadaires et fenêtres allumées en points de lumière de taille fixe à l'écran (2 dessins) */
  if (!CARL.lamp) { if (!lampPos.length || !LAMPI.built || typeof BLOCK_BOXES === "undefined" || !BLOCK_BOXES.size) return; const A = new Float32Array(lampPos.length * 3); lampPos.forEach((q, i) => { A[i * 3] = q[0]; A[i * 3 + 1] = q[1] + 0.4; A[i * 3 + 2] = q[2]; }); const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(A, 3));
    CARL.lamp = new THREE.Points(g, new THREE.PointsMaterial({ map: glowTexture(), color: 0xffc27a, size: 4.2, sizeAttenuation: false, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, opacity: 0 })); CARL.lamp.frustumCulled = false; CARL.lamp.layers.enable(1); scene.add(CARL.lamp);
    const P = [], C = [], cols = [[1, 0.78, 0.46], [1, 0.9, 0.7], [0.82, 0.9, 1], [1, 0.5, 0.82]], rnd = (() => { let t = 3082; return () => { t = (t * 1103515245 + 12345) % 2147483648; return t / 2147483648; }; })(); BLOCK_BOXES.forEach(L => (L || []).forEach(b => { const h = b[4] || 12; if (h < 8) return; const w = b[2] - b[0], d = b[3] - b[1], n = Math.min(120, Math.round((w + d) * 2 * h / 60));
      for (let i = 0; i < n; i++) { if (rnd() < 0.3) continue; const sd = Math.floor(rnd() * 4), y = 3 + rnd() * (h - 4); let x, z; if (sd === 0) { x = b[0] + rnd() * w; z = b[1] - 0.6; } else if (sd === 1) { x = b[0] + rnd() * w; z = b[3] + 0.6; } else if (sd === 2) { x = b[0] - 0.6; z = b[1] + rnd() * d; } else { x = b[2] + 0.6; z = b[1] + rnd() * d; }
        P.push(x, y, z); const r = rnd(), c = cols[r < 0.55 ? 0 : r < 0.8 ? 1 : r < 0.93 ? 2 : 3], kk = 0.55 + rnd() * 0.45; C.push(c[0] * kk, c[1] * kk, c[2] * kk); } }));
    const gw = new THREE.BufferGeometry(); gw.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); gw.setAttribute("color", new THREE.Float32BufferAttribute(C, 3));
    CARL.win = new THREE.Points(gw, new THREE.PointsMaterial({ map: glowTexture(), vertexColors: true, size: 3.4, sizeAttenuation: false, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, opacity: 0 })); CARL.win.frustumCulled = false; CARL.win.layers.enable(1); scene.add(CARL.win); }
  const a = CARL.agl || 0, f = clamp((a - 70) / 90, 0, 1) * k, on = f > 0.01 && !G.inside; CARL.lamp.visible = CARL.win.visible = on; { const ov = typeof M3 !== "undefined" && M3.ov && M3.ov.visible; CARL.head.renderOrder = CARL.tail.renderOrder = ov ? 5 : 0; CARL.lamp.renderOrder = CARL.win.renderOrder = 5; } /* au-dessus de la photo de la vue d'ensemble */ if (!on) return; CARL.lamp.material.opacity = 0.9 * f; CARL.win.material.opacity = 0.95 * f; }
function updateCarLights() {''')
rep('M3.ov.visible = far; M3.ov.material.opacity = far ? k : 0;', 'M3.ov.visible = far; M3.ov.material.opacity = far ? k : 0; { const nk = typeof nightK === "number" ? clamp(nightK, 0, 1) : 0; M3.ov.material.color.setRGB(1 - 0.74 * nk, 1 - 0.7 * nk, 1 - 0.52 * nk); } /* V310.308.2 : la vue d\'ensemble passe de nuit avec la ville */')
# 5 · CARTE DÉZOOMÉE : au-delà de 450 m, les personnages (invisibles à cette hauteur, animés par la carte graphique) ne sont plus dessinés
rep('function m3Overview() {', r'''function m3Humans(on) { if (on !== !!M3.hh) { M3.hh = on; HUMANS.forEach(g => { if (g === meMesh) return; g.traverse(q => { if (on) q.layers.disable(0); else q.layers.enable(0); }); }); } } /* V310.308.2 */
function m3Overview() { try { m3Humans(!!G.map3d && M3.d > 450); } catch (e) {}''')
rep('function m3OvOff() {', 'function m3OvOff() { try { m3Humans(false); } catch (e) {}')
s = s.replace('const GAME_V = "310.308.1";', 'const GAME_V = "310.308.2";')
open(p, "w", encoding="utf-8").write(s)
