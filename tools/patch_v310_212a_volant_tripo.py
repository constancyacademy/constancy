# V310.212a · t07 intérieurs de voiture, étape 1 : en vue conducteur, les voitures de luxe (150 000 $ et plus : Éclipse, Minuit, GT, Hyper…, hors Citadine rétro et SUV)
# prennent le vrai volant 3D Tripo (cuir, palettes, moyeu, 7 600 triangles, 124 Ko) à la place du volant dessiné · il tourne avec la direction comme avant
# chargé seulement à la première vue conducteur dans une voiture de luxe · repli : le volant dessiné si le fichier manque · stat volant-3d
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "function cockpitTheme() {"
assert s.count(a) == 1
s = s.replace(a, """const CKV = { g: null, p: 0 };
function ckVolant(on) { const W = cockpit && cockpit.userData.wheelModern; if (!W) return; if (on && !CKV.g && !CKV.p && THREE.GLTFLoader) { CKV.p = 1; new THREE.GLTFLoader().load("assets/3d/volant.glb", gl => { try { const m = gl.scene; m.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(m), c = bb.getCenter(new THREE.Vector3()), sz = bb.getSize(new THREE.Vector3()), k = 0.43 / Math.max(sz.x, sz.y);
      m.traverse(o => { if (o.isMesh && o.material) { const ms = [].concat(o.material); ms.forEach(mt => { if (mt.map) { mt.emissive = new THREE.Color(0x3a3a40); mt.emissiveMap = mt.map; } mt.needsUpdate = true; }); o.frustumCulled = false; } });
      const g = new THREE.Group(); m.position.set(-c.x, -c.y, -c.z); g.add(m); g.scale.setScalar(k); g.position.z = 0.01; CKV.g = g; W.add(g); stat("volant-3d"); ckVolant(CKV.on); } catch (e) { CKV.g = null; } }, undefined, () => { CKV.p = 2; }); }
  CKV.on = on; const t = on && !!CKV.g; if (CKV.g) CKV.g.visible = t; W.children.forEach(ch => { if (ch !== CKV.g) ch.visible = !t; }); } /* V310.212a (t07) : volant Tripo des voitures de luxe */
function cockpitTheme() { cockpitTheme0(); try { const id = P.car, pr = (CARS.find(c => c.id === id) || {}).price || 0, own = !G.ride || G.ride.kind === "own"; ckVolant(own && pr >= 150000 && id !== "citadine" && id !== "suv"); } catch (e) {} }
function cockpitTheme0() {""")
open(p, "w", encoding="utf-8").write(s); print("212a ok")
