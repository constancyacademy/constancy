# V310.299 · « herbes vers l'Arizona » (Thomas 17.12 15h15) + R25 (route poussiéreuse et sable qui vole)
import sys
f = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(f, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# 1 · carte de sécheresse
rep("// V299 : herbe et fleurs autour du joueur sur les nouvelles terres",
"""/* V310.298 · « herbes vers l'Arizona » : sécheresse de 0 (ville, Pavillons, campagne) à 1 (route du Désert, Canyon Rouge), fondue sur ~300 m */
function aridAt(x, z) { if (x < 470 || z > 40 || z < -1450) return 0; return sstep(40, -260, z) * sstep(470, 660, x) * (1 - sstep(-1330, -1450, z)); }
const DRY_C = [[2.0, 1.15, 1.55], [2.2, 1.35, 1.9], [1.8, 1.0, 1.3], [1.35, 1.1, 1.6]]; /* multiplient la couleur verte des touffes (sommet 0,55/0,66/0,3) */ /* paille, blé clair, herbe brûlée, armoise gris-vert */
// V299 : herbe et fleurs autour du joueur sur les nouvelles terres""")

# 2 · touffes autour du joueur : plus rares, plus basses, sèches
rep("""    const s = (0.8 + hsh * 0.9) * clamp((rad - Math.hypot(x - x0, z - z0)) / 18, 0.25, 1); /* V306 : bord du disque d'herbe fondu (plus de « cercle » vu de haut) */ o.position.set(x, h - 0.03, z); o.rotation.set(0, hsh * 6.28, 0); o.scale.set(s, s * (0.8 + vhash(gx * 3, gz) * 0.7), s);""",
"""    const ar = aridAt(x, z); if (R.id !== "canyon" && ar > 0.05 && vhash(gx + 5, gz + 9) < ar * 0.5) continue; /* V310.298 : touffes plus rares vers le désert */
    const s = (0.8 + hsh * 0.9) * clamp((rad - Math.hypot(x - x0, z - z0)) / 18, 0.25, 1); /* V306 : bord du disque d'herbe fondu (plus de « cercle » vu de haut) */ o.position.set(x, h - 0.03, z); o.rotation.set(0, hsh * 6.28, 0); o.scale.set(s * (1 + 0.2 * ar), s * (0.8 + vhash(gx * 3, gz) * 0.7) * (1 - 0.38 * ar), s * (1 + 0.2 * ar));""")
rep("""    const fl = vhash(gx + 11, gz + 13); if (R.id === "canyon") c.setRGB(1.25, 1.05, 0.6); else if (fl > 0.965) c.setRGB(2.2, 0.9, 1.4); else if (fl > 0.93) c.setRGB(2.0, 1.9, 0.6); else c.setRGB(R.id === "east" ? 0.8 : 1.0, R.id === "east" ? 1.05 : 1.0, R.id === "east" ? 0.75 : 0.85); GRS.im.setColorAt(n, c); n++; }""",
"""    const fl = vhash(gx + 11, gz + 13); if (ar < 0.35 && fl > 0.965) c.setRGB(2.2, 0.9, 1.4); else if (ar < 0.35 && fl > 0.93) c.setRGB(2.0, 1.9, 0.6); else c.setRGB(R.id === "east" ? 0.8 : 1.0, R.id === "east" ? 1.05 : 1.0, R.id === "east" ? 0.75 : 0.85);
    c.setRGB(1, 1, 1); /* V310.299 : hors désert, touffes comme avant (les teintes de fleurs n'avaient jamais été appliquées) */ if (ar > 0.02) { const dk = vhash(gx + 21, gz - 17), D = DRY_C[dk < 0.2 ? 3 : dk < 0.5 ? 0 : dk < 0.78 ? 1 : 2], v = 0.9 + hsh * 0.2; c.setRGB(c.r + (D[0] * v - c.r) * ar, c.g + (D[1] * v - c.g) * ar, c.b + (D[2] * v - c.b) * ar); } /* V310.298 : l'herbe jaunit en allant vers l'Arizona (plus d'herbe vert vif sur le sable) */ GRS.im.setColorAt(n, c); n++; }""")

# 3 · herbe de la campagne (champ proche et couronne lointaine) : jaunit côté canyon
rep("""    const t = tint[k], v = 0.85 + h1 * 0.3, dry = h2 > 0.82 ? 0.25 : 0; GFIELD.im.setColorAt(n, col.setRGB(t[0] * v + dry, t[1] * v - dry * 0.2, t[2] * v - dry * 0.3)); n++; }""",
"""    const t = tint[k], v = 0.85 + h1 * 0.3, dry = h2 > 0.82 ? 0.25 : 0; col.setRGB(t[0] * v + dry, t[1] * v - dry * 0.2, t[2] * v - dry * 0.3); { const ar = aridAt(x, z); if (ar > 0.02) col.setRGB(col.r + (2.7 * v - col.r) * ar, col.g + (1.05 * v - col.g) * ar, col.b + (1.6 * v - col.b) * ar); } GFIELD.im.setColorAt(n, col); n++; }""")
rep("""      const t = tint[k], v = 0.8 + h1 * 0.3; GFIELD.far.setColorAt(m, col.setRGB(t[0] * v, t[1] * v, t[2] * v)); m++; }""",
"""      const t = tint[k], v = 0.8 + h1 * 0.3; col.setRGB(t[0] * v, t[1] * v, t[2] * v); { const ar = aridAt(x, z); if (ar > 0.02) col.setRGB(col.r + (2.7 * v - col.r) * ar, col.g + (1.05 * v - col.g) * ar, col.b + (1.6 * v - col.b) * ar); } GFIELD.far.setColorAt(m, col); m++; }""")

# 4 · routes du désert : bitume poussiéreux, sable qui gagne les bords
rep("""  const dirtM = new THREE.MeshLambertMaterial({ color: 0xd9c7a8, map: (() => { const t = terrTex("dirt").clone(); t.needsUpdate = true; return t; })() });
  RDX.list.forEach(Q => {""",
"""  const dirtM = new THREE.MeshLambertMaterial({ color: 0xd9c7a8, map: (() => { const t = terrTex("dirt").clone(); t.needsUpdate = true; return t; })() });
  let asphD = null; /* V310.298 (R25) : sur la route du Désert et l'autoroute qui longe le canyon, le bitume prend la poussière et le sable gagne les bords, en ondulant */
  const dustMat = () => { if (asphD) return asphD; asphD = asph.clone(); asphD.onBeforeCompile = sh => { sh.vertexShader = "attribute float arid;\\nvarying float vAr;\\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\\n vAr = arid;");
      sh.fragmentShader = "varying float vAr;\\n" + sh.fragmentShader.replace("#include <map_fragment>", "#include <map_fragment>\\n { float e = abs(vUv.x - 0.5) * 2.0, n = 0.5 + 0.5 * sin(vUv.y * 0.9 + sin(vUv.y * 0.37) * 3.0), n2 = 0.5 + 0.5 * sin(vUv.y * 2.7 + 1.3); vec3 dc = diffuseColor.rgb * vec3(1.32, 1.12, 0.84) + vec3(0.05, 0.035, 0.0); diffuseColor.rgb = mix(diffuseColor.rgb, dc, vAr * 0.8); float dr = smoothstep(0.86 - 0.42 * n * vAr, 1.0, e) + 0.35 * smoothstep(0.7, 1.0, n2) * smoothstep(0.35, 0.0, abs(e - 0.45)) * vAr; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.86, 0.72, 0.52), clamp(dr, 0.0, 1.0) * vAr * 0.9); }"); };
    asphD.customProgramCacheKey = () => "asphD298"; return asphD; };
  RDX.list.forEach(Q => {""")
rep("""const m = new THREE.Mesh(g, Q.D.dirt ? dirtM : asph); m.receiveShadow = true; scene.add(m);""",
"""let dm = null; if (!Q.D.dirt && asph.map) { const A = new Float32Array(P.length * 2); let mx = 0; P.forEach(([x, z], i) => { const a = aridAt(x, z); A[i * 2] = A[i * 2 + 1] = a; mx = Math.max(mx, a); }); if (mx > 0.05) { g.setAttribute("arid", new THREE.BufferAttribute(A, 1)); dm = dustMat(); } } const m = new THREE.Mesh(g, Q.D.dirt ? dirtM : dm || asph); m.receiveShadow = true; scene.add(m);""")

# 5 · poussière de la voiture couleur sable dans le désert
rep("""FX.mat.uniforms.col.value.setHex(sand ? 0xd8c39a : dirt ? 0xa88a62 : 0x9a968e);""",
"""FX.mat.uniforms.col.value.setHex(sand ? 0xd8c39a : dirt ? (aridAt(c.x, c.z) > 0.4 ? 0xcdb08a : 0xa88a62) : 0x9a968e);""")

# 6 · sable qui vole
rep("// V299 : herbe et fleurs autour du joueur sur les nouvelles terres",
"""/* V310.298 (R25) · sable qui vole là où c'est sec : grains au ras du sol et voiles de sable poussés par le vent, autour du joueur, par rafales · ?nosand=1 */
const SANDW = { pts: null, wisps: [], k: 0, t: 0, off: /[?&]nosand=1/.test(location.search) };
function sandInit() { const N = PHONE ? 70 : 150, g = new THREE.BufferGeometry(); SANDW.N = N; SANDW.p = new Float32Array(N * 3); SANDW.a = new Float32Array(N); SANDW.L = new Float32Array(N); SANDW.age = new Float32Array(N); SANDW.v = new Float32Array(N);
  for (let i = 0; i < N; i++) { SANDW.age[i] = 1e3; SANDW.L[i] = 1; }
  g.setAttribute("position", new THREE.BufferAttribute(SANDW.p, 3)); g.setAttribute("alpha", new THREE.BufferAttribute(SANDW.a, 1));
  const mat = new THREE.ShaderMaterial({ uniforms: { uC: { value: new THREE.Color(0xe2c79c) }, uO: { value: 0 }, uH: { value: 400 } }, transparent: true, depthWrite: false,
    vertexShader: "attribute float alpha; varying float vA; uniform float uH; void main() { vA = alpha; vec4 mv = modelViewMatrix * vec4(position, 1.0); gl_PointSize = clamp(0.16 * uH * projectionMatrix[1][1] / -mv.z, 1.0, 9.0); gl_Position = projectionMatrix * mv; }",
    fragmentShader: "uniform vec3 uC; uniform float uO; varying float vA; void main() { vec2 d = gl_PointCoord - 0.5; float r = dot(d, d) * 4.0; if (r > 1.0) discard; gl_FragColor = vec4(uC, (1.0 - r) * vA * uO); }" });
  SANDW.pts = new THREE.Points(g, mat); SANDW.pts.frustumCulled = false; SANDW.pts.renderOrder = 3; scene.add(SANDW.pts);
  const c = document.createElement("canvas"); c.width = 128; c.height = 48; const x = c.getContext("2d");
  for (let k = 0; k < 26; k++) { const px = 14 + Math.random() * 100, py = 16 + Math.random() * 18, r = 8 + Math.random() * 14, gr = x.createRadialGradient(px, py, 1, px, py, r); gr.addColorStop(0, "rgba(255,255,255,0.32)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 128, 48); }
  const tex = new THREE.CanvasTexture(c);
  for (let k = 0; k < (PHONE ? 3 : 5); k++) { const m = new THREE.SpriteMaterial({ map: tex, color: 0xdcc093, transparent: true, depthWrite: false, opacity: 0, fog: true }), sp = new THREE.Sprite(m); sp.visible = false; scene.add(sp); SANDW.wisps.push({ s: sp, age: 1e3, L: 1, x: 0, z: 0, y: 0, v: 1 }); } }
function updateSand(dt) { if (SANDW.off || typeof camera === "undefined") return; dt = Math.min(dt, 0.05); const o = target(), cp = camera.position;
  const want = o && G.mode === "play" && G.started && !G.inside && !(G.ride && isPlane(G.ride.kind)) && cp.y - (o.y || 0) < 60 ? aridAt(o.x, o.z) : 0;
  SANDW.k += (want - SANDW.k) * Math.min(1, dt * 0.7); if (SANDW.k < 0.03) { if (SANDW.pts && SANDW.pts.visible) { SANDW.pts.visible = false; SANDW.wisps.forEach(w => { w.s.visible = false; w.age = 1e3; }); } return; }
  if (!SANDW.pts) sandInit(); SANDW.pts.visible = true; SANDW.t += dt; const T = SANDW.t, wa = 0.7 + 0.5 * Math.sin(T * 0.045), gust = 0.45 + 0.55 * Math.max(0, Math.sin(T * 0.23) * 0.6 + Math.sin(T * 0.71 + 1.0) * 0.5), ws = 5 + 6 * gust, wx = Math.cos(wa), wz = Math.sin(wa), nk = typeof nightK === "number" ? nightK : 0;
  SANDW.pts.material.uniforms.uO.value = SANDW.k * (0.75 - 0.45 * nk); SANDW.pts.material.uniforms.uH.value = renderer.domElement.height * 0.5;
  const P = SANDW.p, A = SANDW.a, N = SANDW.N, live = Math.round(N * (0.35 + 0.65 * gust));
  for (let i = 0; i < N; i++) { SANDW.age[i] += dt; if (SANDW.age[i] >= SANDW.L[i]) { if (i >= live) { A[i] = 0; continue; } const r = 6 + Math.random() * 38, a = Math.random() * 6.283, x = o.x + Math.cos(a) * r - wx * 12, z = o.z + Math.sin(a) * r - wz * 12;
      P[i * 3] = x; P[i * 3 + 2] = z; P[i * 3 + 1] = GH(x, z) + 0.08 + Math.random() * Math.random() * 1.6; SANDW.age[i] = 0; SANDW.L[i] = 1.6 + Math.random() * 2.6; SANDW.v[i] = 0.7 + Math.random() * 0.6; }
    const v = ws * SANDW.v[i]; P[i * 3] += wx * v * dt; P[i * 3 + 2] += wz * v * dt; P[i * 3 + 1] += Math.sin(T * 7 + i) * 0.25 * dt; A[i] = Math.sin(Math.PI * SANDW.age[i] / SANDW.L[i]); }
  SANDW.pts.geometry.attributes.position.needsUpdate = SANDW.pts.geometry.attributes.alpha.needsUpdate = true;
  SANDW.wisps.forEach((w, k) => { w.age += dt; if (w.age >= w.L) { if (gust < 0.35 && Math.random() < 0.6) { w.s.visible = false; return; } const a = wa + Math.PI + (Math.random() - 0.5) * 1.6, r = 14 + Math.random() * 26; w.x = o.x + Math.cos(a) * r + (Math.random() - 0.5) * 20; w.z = o.z + Math.sin(a) * r + (Math.random() - 0.5) * 20; w.y = GH(w.x, w.z); w.age = 0; w.L = 4 + Math.random() * 3; w.v = 0.8 + Math.random() * 0.5; const sc = 9 + Math.random() * 8; w.s.scale.set(sc, sc * 0.32, 1); }
    w.x += wx * ws * w.v * dt; w.z += wz * ws * w.v * dt; w.s.position.set(w.x, w.y + 0.9 + 0.3 * Math.sin(T + k), w.z); w.s.visible = true; w.s.material.opacity = Math.sin(Math.PI * w.age / w.L) * SANDW.k * (0.55 + 0.45 * gust) * (0.62 - 0.4 * nk); }); }
// V299 : herbe et fleurs autour du joueur sur les nouvelles terres""")
rep("updateGrass(dt); try { smokeTick(dt); } catch (e) {} updatePOI(dt);", "updateGrass(dt); try { smokeTick(dt); } catch (e) {} try { updateSand(dt); } catch (e) {} updatePOI(dt);")

# 7 · piste en terre du canyon (C1) noire : le clone de la texture était pris avant son chargement (image vide)
rep("""map: (() => { const t = terrTex("dirt").clone(); t.needsUpdate = true; return t; })() });""", """map: terrTex("dirt") }); /* V310.299 : texture partagée (le clone pris avant le chargement restait sans image = piste noire) */""")


# 8 · couleurs des touffes jamais appliquées : instanceColor créé après la 1re compilation du matériau (three r128 ne recompile pas)
rep("""GRS.im = new THREE.InstancedMesh(grassGeo(), mat, N); GRS.im.count = 0;""", """GRS.im = new THREE.InstancedMesh(grassGeo(), mat, N); GRS.im.setColorAt(0, new THREE.Color(1, 1, 1)); GRS.im.count = 0;""")

open(f, 'w', encoding='utf8').write(s)
print('ok')
