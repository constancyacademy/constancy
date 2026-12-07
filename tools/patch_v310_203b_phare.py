# V310.203 · LISTE DU SALON (a41, Thomas : « Phare avec un vrai faisceau lumineux ») · le Phare de la Pointe allume la nuit deux longs faisceaux qui
# tournent (8 s par tour), avec la lampe qui brille en haut · rien en plein jour, montée et descente douces avec la tombée de la nuit · aucun tirage
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('updateCarLights(); updateTrafficLights();', 'updateCarLights(); updateTrafficLights(); try { updateLighthouse(dt); } catch (e) {}')
rep('function poiPut(key, x, z, ry = 0, sc = 1, dy = 0) {',
    'const LHB = { g: null, a: 0 }; /* V310.203 : faisceaux du phare */\n'
    'function updateLighthouse(dt) { const L = typeof POI !== "undefined" && POI.lh; if (!L) return; const k = Math.max(0, Math.min(1, (nightK - 0.25) / 0.5)); if (!LHB.g) { if (k <= 0) return;\n'
    '  const g = new THREE.Group(), c = document.createElement("canvas"); c.width = 4; c.height = 128; const gg = c.getContext("2d"), gr = gg.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.25, "rgba(255,255,255,.45)"); gr.addColorStop(1, "rgba(255,255,255,0)"); gg.fillStyle = gr; gg.fillRect(0, 0, 4, 128);\n'
    '  const mat = new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), color: 0xfff1c4, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false });\n'
    '  for (const sd of [1, -1]) { const geo = new THREE.CylinderGeometry(1.1, 16, 210, 18, 1, true); geo.translate(0, -105, 0); geo.rotateZ(sd * (Math.PI / 2 - 0.03)); const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; g.add(m); }\n'
    '  const lamp = new THREE.Mesh(new THREE.SphereGeometry(1.6, 12, 10), new THREE.MeshBasicMaterial({ color: 0xfff6d8, transparent: true, opacity: 0, fog: false })); g.add(lamp); g.userData = { mat, lamp };\n'
    '  g.position.set(L[0], L[1] + 2, L[2]); scene.add(g); LHB.g = g; }\n'
    '  const u = LHB.g.userData; LHB.g.visible = k > 0.01; if (!LHB.g.visible) return; LHB.a += dt * (Math.PI * 2 / 8); LHB.g.rotation.y = LHB.a; u.mat.opacity = 0.55 * k; u.lamp.material.opacity = k; }\n'
    'function poiPut(key, x, z, ry = 0, sc = 1, dy = 0) {')
open(P, 'w', encoding='utf-8').write(s); print('V310.203b appliqué')
