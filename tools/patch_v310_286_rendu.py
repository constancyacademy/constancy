# V310.286 · lot graphismes et conduite (Thomas 17.12 15h15 : niveau GTA IV, vérifié à l'écran)
# 1) Citadine du départ (car_city3, aussi dans le trafic) : la portière beige cuite dans le modèle prend la couleur de la carrosserie
# 2) Conducteur : les mollets et les pieds ne passent plus sous le plancher (repliés sous le tableau de bord, invisibles de l'extérieur)
# 3) Avions de tourisme (Aérodrome du Mont, piste et bord du terrain) : vraies couleurs rouge, bleu, jaune (la peinture ne prenait pas : matériaux sans nom)
# 4) Ombre de contact sous chaque véhicule : forme de voiture, plus dense, jamais cachée par la route
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# 4) ombre de contact
rep('''function addBlob(parent, w, l) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, l), new THREE.MeshBasicMaterial({ map: BLOB, transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; m.position.y = 0.08; parent.add(m); return m;''',
'''const CARSH_MAT = {}; function carShadowMat() { /* V310.286 : ombre de contact en forme de voiture (rectangle arrondi flou, calculé dans le shader : la texture de l'ancienne tache ronde ne s'affichait plus) */ return CARSH_MAT.m || (CARSH_MAT.m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, uniforms: { uA: { value: 0.66 } },
  vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
  fragmentShader: "uniform float uA; varying vec2 vUv; void main(){ vec2 p = abs(vUv - 0.5) * 2.0; vec2 q = p - vec2(0.55, 0.68); float d = length(max(q, 0.0)) + min(max(q.x, q.y), 0.0); float a = uA * (1.0 - smoothstep(0.0, 0.34, d)); gl_FragColor = vec4(0.0, 0.0, 0.0, a); }" })); }
function addBlob(parent, w, l) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, l), carShadowMat()); m.renderOrder = 1; m.userData.carShadow = 1;
  m.rotation.x = -Math.PI / 2; m.position.y = 0.05; parent.add(m); return m;''')

# 1) portière beige de la citadine
rep('''function modelInstance(key, o = {}) {
  const M = MODELS[key]; if (!M) return null;''', '''function city3Door(proto) { /* V310.286 : la portière cuite en beige dans le modèle prend la couleur de la carrosserie (bleu-vert), ombrage gardé */ let best = null; proto.traverse(o => { if (o.isMesh && o.geometry && o.geometry.attributes.color && (!best || o.geometry.attributes.position.count > best.geometry.attributes.position.count)) best = o; }); if (!best) return 0;
  const g = best.geometry, C = g.attributes.color, Pp = g.attributes.position; g.computeBoundingBox(); const mx = Math.max(-g.boundingBox.min.x, g.boundingBox.max.x); let tr = 0, tg = 0, tb = 0, tn = 0;
  for (let i = 0; i < C.count; i++) { const r = C.getX(i), gg = C.getY(i), b = C.getZ(i); if (gg > r * 1.5 && b > r * 1.3 && gg > 0.12) { tr += r; tg += gg; tb += b; tn++; } } if (tn < 50) return 0; tr /= tn; tg /= tn; tb /= tn; const lt = 0.3 * tr + 0.59 * tg + 0.11 * tb; let n = 0;
  for (let i = 0; i < C.count; i++) { const r = C.getX(i), gg = C.getY(i), b = C.getZ(i); if (Math.abs(Pp.getX(i)) > mx * 0.72 && r > gg * 1.12 && gg > b * 1.2 && r > 0.1) { const k = Math.min(1.6, (0.3 * r + 0.59 * gg + 0.11 * b) / lt); C.setXYZ(i, tr * k, tg * k, tb * k); n++; } } C.needsUpdate = true; return n; }
function planePaint(mesh, col) { /* V310.286 : les matériaux des avions n'ont pas de nom · on peint le plus gros (carrosserie blanche en couleurs de sommets) */ let best = null; mesh.traverse(o => { if (o.isMesh && o.material && o.material.vertexColors && (!best || o.geometry.attributes.position.count > best.geometry.attributes.position.count)) best = o; }); if (!best) return false; best.material = best.material.clone(); best.material.color.setHex(col); return true; }
function modelInstance(key, o = {}) {
  const M = MODELS[key]; if (!M) return null; if (key === "car_city3" && !M.dfix) { M.dfix = 1; try { M.dfixN = city3Door(M.proto); } catch (e) {} }''')

# 3) avions peints
rep('mesh.traverse(o => { if (!done && o.isMesh && /white|lightblue|body|paint|main/i.test(o.material.name || "")) { o.material = o.material.clone(); o.material.color.setHex(col); done = true; } });',
    'planePaint(mesh, col);', 2)
rep("let done = false; planePaint(mesh, col);", "planePaint(mesh, col);", 2)

# 2) jambes du conducteur
rep('if (g === meMesh) jumpPose(g, dt); } else syncRig(g);', 'if (g === meMesh) { jumpPose(g, dt); legTuck(g); } } else syncRig(g);')
rep('function rigScales(g) {', '''function legTuck(g) { /* V310.286 : assis dans une voiture, mollets et pieds repliés sous le tableau de bord (ils passaient sous le plancher, visibles de l'extérieur) */ const u = g.userData; if (!u.calfB) { u.calfB = []; g.traverse(o => { if (o.isBone && /calf|shin|lowerleg|leftleg$|rightleg$/i.test(o.name) && !/twist/i.test(o.name)) u.calfB.push(o); }); }
  const on = !G.onFoot && !G.fpv && u.clip === "Driving_Loop" && carMesh && carMesh.userData && carMesh.userData.isCar, k = on ? 0.02 : 1; for (const b of u.calfB) b.scale.set(k, k, k); }
function rigScales(g) {''')
open(dst, "w", encoding="utf-8").write(s)
print("ok rendu")
