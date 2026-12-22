# V310.313 · retours de Thomas du 22.12 10h45 (gameplay filmé) · base V310.310.1, rien d'autre du validé ne change
#   · traces de pas dans la neige : empreintes gauche/droite à chaque pas à pied (même cadence que le bruit de pas), 240 au plus, posées au sol
#   · bruit des pas dans la neige : crissement (craquements filtrés + sourd), remplace le bruit du sol quand la ville est blanche
#   · téléphone : anticrénelage du halo ×2 au lieu de ×4 (piste 2, à mesurer sur l'iPhone de Thomas)
#   · carré noir sous le joueur à pied : ombre de contact des personnes ronde et douce (rectangle de voiture depuis la V310.286)
#   · traces de pneus dans la neige plus sombres (peu visibles sur l'iMac de Thomas)
#   · voiture à contresens : la décapotable du défi du crew roule à droite comme le trafic
#   · bruit des roues sur la neige : crissement continu qui suit la vitesse, plus fort en virage, voitures et deux-roues seulement
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# pas : empreintes
rep("else if (d > (G.sprint ? 1.35 : 0.95)) { w.x = me.x; w.z = me.z; footstep(); } }",
    "else if (d > (G.sprint ? 1.35 : 0.95)) { const px0 = w.x, pz0 = w.z; w.x = me.x; w.z = me.z; footstep(); try { snowPrint(px0, pz0, me); } catch (e) {} } }")
# bruit des pas dans la neige
rep("  const r3 = a => a[Math.floor(Math.random() * a.length)];\n  if (k === \"herbe\")",
    "  const r3 = a => a[Math.floor(Math.random() * a.length)];\n  if (SNOW.k > 0.5 && k !== \"bois\" && !me.lvl) { if (!SND.stepB.snow) SND.stepB.snow = [0, 1, 2, 3].map(() => noiseBuf(0.26, q => Math.sin(Math.min(1, q * 5) * Math.PI / 2) * Math.pow(1 - q, 1.3) * (Math.random() < 0.35 ? 1 : 0.3))); grain(r3(SND.stepB.snow), \"bandpass\", 1500 + Math.random() * 500, 0.9, 0.2); grain(r3(SND.stepB.snow), \"lowpass\", 520, 0.6, 0.12); thump(75, 42, 0.09, 0.035); return; } /* V310.313 : pas dans la neige */\n  if (k === \"herbe\")")
rep("function footstep() {",
    "/* V310.313 (Thomas 22.12) : empreintes dans la neige, une par pas, gauche puis droite */\nconst SPRINT_ = { im: null, n: 240, i: 0, side: 1 };\nfunction snowPrint(x0, z0, me) { if (!(SNOW.k > 0.5) || G.inside || me.lvl || G.swimming) return; const dx = me.x - x0, dz = me.z - z0, L = Math.hypot(dx, dz); if (L < 0.3) return; const gy = GH(me.x, me.z); if (typeof meMesh !== \"undefined\" && meMesh && Math.abs(meMesh.position.y - gy) > 0.45) return;\n  const S = SPRINT_; if (!S.im) { const cv = document.createElement(\"canvas\"); cv.width = 32; cv.height = 64; const x = cv.getContext(\"2d\"); x.fillStyle = \"#000\"; x.fillRect(0, 0, 32, 64); x.fillStyle = \"#fff\"; x.beginPath(); x.ellipse(16, 20, 10, 15, 0, 0, 6.29); x.fill(); x.beginPath(); x.ellipse(16, 50, 8, 10, 0, 0, 6.29); x.fill(); const am = new THREE.CanvasTexture(cv); const g = new THREE.PlaneGeometry(0.17, 0.36); g.rotateX(-Math.PI / 2); const m = new THREE.MeshLambertMaterial({ color: 0x6c7788, alphaMap: am, transparent: true, opacity: 0.95, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }); m.userData.noSnow = true; S.im = new THREE.InstancedMesh(g, m, S.n); S.im.frustumCulled = false; S.im.renderOrder = 1; const M0 = new THREE.Matrix4().makeTranslation(0, -99, 0); for (let i = 0; i < S.n; i++) S.im.setMatrixAt(i, M0); scene.add(S.im); S.M = new THREE.Matrix4(); S.Q = new THREE.Quaternion(); S.E = new THREE.Euler(); S.V = new THREE.Vector3(); S.U = new THREE.Vector3(1, 1, 1); }\n  S.side = -S.side; const a = Math.atan2(dx, dz), o = 0.11 * S.side; S.E.set(0, a, 0); S.Q.setFromEuler(S.E); S.V.set(me.x + Math.cos(a) * o, gy + 0.035, me.z - Math.sin(a) * o); S.M.compose(S.V, S.Q, S.U); S.im.setMatrixAt(S.i, S.M); S.i = (S.i + 1) % S.n; S.im.instanceMatrix.needsUpdate = true; S.im.visible = true; }\nfunction footstep() {")
# roues sur la neige
rep("  SKID.k += (k - SKID.k) * Math.min(1, dt * 10); skidSound(SKID.k);",
    "  SKID.k += (k - SKID.k) * Math.min(1, dt * 10); skidSound(SKID.k); try { snowRoll(SNOW.k > 0.5 && !(G.ride && RIDES[G.ride.kind] && (RIDES[G.ride.kind].boat || RIDES[G.ride.kind].plane)) ? sp : 0, lat); } catch (e) {}")
rep("function skidSound(k) {",
    "/* V310.313 (Thomas 22.12) : crissement des pneus sur la neige, suit la vitesse, plus fort en virage */\nfunction snowRoll(sp, lat) { const c = SND.ctx; if (!c) return; if (!SND.snR) { if (!(sp > 0)) return; const n = c.sampleRate * 2, b = c.createBuffer(1, n, c.sampleRate), d = b.getChannelData(0); let l = 0; for (let i = 0; i < n; i++) { const w = Math.random() * 2 - 1; l = l * 0.6 + w * 0.4; d[i] = Math.random() < 0.02 ? w : l * 0.7; }\n    const src = c.createBufferSource(); src.buffer = b; src.loop = true; const lp = c.createBiquadFilter(); lp.type = \"lowpass\"; lp.frequency.value = 900; lp.Q.value = 0.7; const g = c.createGain(); g.gain.value = 0; src.connect(lp); lp.connect(g); g.connect(c.destination); src.start(); SND.snR = { g, lp }; }\n  const on = SND.on && G.mode === \"play\" && !G.onFoot && sp > 1.5, k = on ? clamp(sp / 28, 0, 1) * 0.07 + clamp((lat || 0) / 14, 0, 1) * 0.06 : 0; SND.snR.g.gain.setTargetAtTime(k, c.currentTime, 0.12); SND.snR.lp.frequency.setTargetAtTime(700 + clamp(sp / 30, 0, 1) * 900, c.currentTime, 0.2); }\nfunction skidSound(k) {")
# carré noir sous le joueur à pied : l'ombre de contact des personnes (1,2 × 1,2 m) prenait la forme de voiture (rectangle) depuis la V310.286 · elle redevient une tache ronde et douce, voitures inchangées
rep("const m = new THREE.Mesh(new THREE.PlaneGeometry(w, l), carShadowMat()); m.renderOrder = 1; m.userData.carShadow = 1;",
    "const m = new THREE.Mesh(new THREE.PlaneGeometry(w, l), w === l && w < 1.5 ? humShadowMat() : carShadowMat()); m.renderOrder = 1; m.userData.carShadow = 1;")
rep("function addBlob(parent, w, l) {",
    "/* V310.313 (Thomas 22.12 : « un carré noir sous nous ») : ombre de contact ronde et douce pour les personnes */\nfunction humShadowMat() { return CARSH_MAT.h || (CARSH_MAT.h = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, uniforms: { uA: { value: 0.42 } }, vertexShader: \"varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }\", fragmentShader: \"uniform float uA; varying vec2 vUv; void main(){ float d = length(vUv - 0.5) * 2.0; float a = uA * (1.0 - smoothstep(0.15, 0.95, d)); gl_FragColor = vec4(0.0, 0.0, 0.0, a * a / uA); }\" })); }\nfunction addBlob(parent, w, l) {")
# traces de pneus dans la neige plus marquées (Thomas ne les voyait pas sur l'iMac) : sillon plus sombre, sculptures plus contrastées
rep('SKID.snM = new THREE.MeshLambertMaterial({ color: 0xaab3bf, map: t, alphaMap: am, transparent: true, opacity: 0.9,', 'SKID.snM = new THREE.MeshLambertMaterial({ color: 0x5f6875, map: t, alphaMap: am, transparent: true, opacity: 0.95,')
rep('x.fillStyle = "#9097a0"; for (let y = -8', 'x.fillStyle = "#4a515b"; for (let y = -8')
# voiture « à l'envers » (gameplay 21.12, 2:36-2:46) : la décapotable du défi du crew roulait sur la voie de gauche (lane −3 = contresens) en partant collée à nous · elle prend la voie de droite comme tout le trafic (3,6)
rep('const mesh = actCar("crewcar", 0x15151a); const a = agent(mesh, 0, n0, -3);', 'const mesh = actCar("crewcar", 0x15151a); const a = agent(mesh, 0, n0, 3.6); /* V310.313 */')
rep('if (ACT.cd <= 0) { a.speed = a.base = Math.min(40, carDef().max * 0.93); stat("act-crew-depart"); }',
    'if (ACT.cd <= 0) { a.speed = a.base = Math.min(40, carDef().max * 0.93); stat("act-crew-depart"); crewSnap(a); }')
rep("function actClean() {",
    "/* V310.313 : au départ du défi du crew, la décapotable reprend son trajet là où elle est (avant : elle reculait vers le carrefour de départ) */\nfunction crewSnap(a) { try { if (!a.to) a.to = chooseTo(ACT.fx, ACT.fz)(a); const fx = rc(a.from[0]), fz = rc(a.from[1]), dx = rc(a.to[0]) - fx, dz = rc(a.to[1]) - fz, L2 = dx * dx + dz * dz; if (L2 > 1) a.t = clamp(((a.x - fx) * dx + (a.z - fz) * dz) / L2, 0, 0.95); } catch (e) {} }\nfunction actClean() {")
# piste 2 téléphone (coordinateur 22.12 10h46) : anticrénelage du rendu avec halo ×2 au lieu de ×4 sur téléphone
rep("rt.samples = 4;", "rt.samples = PHONE ? 2 : 4; /* V310.313 */")
rep('const GAME_V = "310.310.1";', 'const GAME_V = "310.313";')
open(p, "w", encoding="utf-8").write(s); print("ok")
