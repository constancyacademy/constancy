# V310.220a · t07 intérieurs, étape 2 (réserve 3 de l'Expert) : en vue conducteur des voitures de luxe (mêmes voitures que le volant 3D de 212a),
# le tableau de bord Tripo (habitacle_tableau.glb, 8294f974, 102 Ko) remplace le combiné numérique · 3 cadrans à aiguilles qui bougent :
# vitesse (centre), compte-tours (gauche, rapport par rapport), température qui monte doucement (droite) · chargé à la 1re vue conducteur d'une voiture de luxe
# repli : le combiné numérique si le fichier manque · stat tableau-3d · le siège Tripo n'est pas posé (invisible en vue conducteur)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('const CKV = { g: null, p: 0 };', '''const CKV = { g: null, p: 0 };
/* V310.220a : tableau de bord Tripo, centres des cadrans relevés sur le modèle (vue de face, rayon lancé) */ const CKD = { g: null, p: 0, n: [], tw: 0 };
function ckDash(on) { if (!cockpit) return; const clu = cockpit.userData.modern && cockpit.userData.modern[0]; if (on && !CKD.g && !CKD.p && THREE.GLTFLoader) { CKD.p = 1; new THREE.GLTFLoader().load("assets/3d/habitacle_tableau.glb", gl => { try { const m = gl.scene; m.updateMatrixWorld(true);
      m.traverse(o => { if (o.isMesh && o.material) { [].concat(o.material).forEach(mt => { if (mt.map) { mt.emissive = new THREE.Color(0x2a2a30); mt.emissiveMap = mt.map; } mt.needsUpdate = true; }); o.frustumCulled = false; } });
      const P0 = new THREE.Vector3(-0.017, 0.392, 0.066), inner = new THREE.Group(); m.position.copy(P0).multiplyScalar(-1); inner.add(m);
      const red = new THREE.MeshBasicMaterial({ color: 0xff2a3a }), hubM = new THREE.MeshBasicMaterial({ color: 0x111114 });
      [[-0.017, 0.392, 0.066, 0.068], [-0.23, 0.342, 0.016, 0.062], [0.23, 0.352, 0.015, 0.058]].forEach(([x, y, z, r]) => { const piv = new THREE.Group(); piv.position.set(x - P0.x, y - P0.y, z - P0.z + 0.006); const nd = new THREE.Mesh(new THREE.BoxGeometry(0.006, r, 0.003), red); nd.position.y = r * 0.42; piv.add(nd); const hb = new THREE.Mesh(new THREE.CylinderGeometry(0.009, 0.009, 0.006, 12), hubM); hb.rotation.x = Math.PI / 2; piv.add(hb); inner.add(piv); CKD.n.push(piv); });
      const g = new THREE.Group(); g.add(inner); g.scale.setScalar(0.7); g.rotation.x = -0.12; g.position.set(0, -0.545, -1.07); CKD.g = g; cockpit.add(g); stat("tableau-3d"); ckDash(CKD.on); } catch (e) { CKD.g = null; } }, undefined, () => { CKD.p = 2; }); }
  CKD.on = on; const t = on && !!CKD.g; if (CKD.g) CKD.g.visible = t; if (clu) clu.visible = !t; }
function ckDashNeedles(kmh) { const n = CKD.n; if (n.length < 3) return; const max = Math.max(120, ((CARS.find(c => c.id === P.car) || {}).max || 200)), v = Math.min(1, Math.abs(kmh) / max), A = k => (0.75 - 1.5 * k) * Math.PI * 0.95;
  n[0].rotation.z = A(v); const rpm = (G.eng && G.eng.rpm) || (0.12 + (v * 5 % 1) * 0.7); n[1].rotation.z = A(Math.min(1, rpm)); CKD.tw = Math.min(0.55, CKD.tw + 0.0004); n[2].rotation.z = A(0.2 + CKD.tw); }''')
rep('CKV.on = on; const t = on && !!CKV.g;', 'try { ckDash(on); } catch (e) {} CKV.on = on; const t = on && !!CKV.g;')
rep('function drawGauge(kmh) {', 'function drawGauge(kmh) { try { if (CKD.g && CKD.g.visible) ckDashNeedles(kmh); } catch (e) {}')
rep('const GAME_V = "310.219";', 'const GAME_V = "310.220";')
open(p, "w", encoding="utf-8").write(s); print("220a OK")
