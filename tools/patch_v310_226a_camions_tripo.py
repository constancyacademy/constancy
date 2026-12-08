# V310.226a (Tripo t08, liste « inspirations » de l'Expert : camions) : 
# · camion de pompiers de la ville = modèle Tripo « grande échelle » (firetruck4 = assets/m_firetruck4.json, 7 337 triangles, 234 Ko) dans la circulation, l'incendie et l'évasion du Rex · repli ?pompiers=v1
# · la citerne de l'incendie (boîtes et cylindres) devient la citerne Tripo (assets/3d/citerne.glb, 7 768 triangles, 185 Ko), chargée au début de l'incendie · repli : l'ancienne si le modèle ne vient pas en 3 s
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "firetruck4" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('firetruck3: { len: 10, vc: true }', 'firetruck3: { len: 10, vc: true }, firetruck4: { len: 10.5, face: "x" } /* V310.226a */')
rep('keys = keys.filter(k => NACV1', 'keys = keys.filter(k => POMPV1 ? k !== "firetruck4" : k !== "firetruck3"); keys = keys.filter(k => NACV1')
rep('const NACV1 = ', 'const POMPV1 = /[?&]pompiers=v1\\b/.test(location.search); /* V310.226a */ const NACV1 = ')
rep('/^(bus|firetruck)$/', '/^(bus|firetruck\\d?)$/')
rep('else if (key === "firetruck" && MODELS.firetruck3) key = "firetruck3";', 'else if (key === "firetruck" && (MODELS.firetruck4 || MODELS.firetruck3)) key = MODELS.firetruck4 ? "firetruck4" : "firetruck3";')
rep('{ model: MODELS.firetruck3 ? "firetruck3" : "firetruck" }', '{ model: MODELS.firetruck4 ? "firetruck4" : MODELS.firetruck3 ? "firetruck3" : "firetruck" }')
OLD = 'FIRE.grp.add(g); FIRE.tank = g; FIRE.tankC = g.children[1]; }'
NEW = '''FIRE.grp.add(g); FIRE.tank = g; FIRE.tankC = g.children[1];
  /* V310.226a : la citerne Tripo remplace les boîtes (elles restent cachées, la boîte du réservoir sert de centre à l'explosion) · 3 s sans modèle : les anciennes formes, remplacées dès que le modèle arrive */
  g.children.forEach(o => { o.visible = false; }); let done = 0; const show = () => { if (done) return; done = 1; g.children.forEach(o => { if (!o.userData.cit3) o.visible = true; }); };
  setTimeout(() => { if (!g.userData.cit3) { show(); stat("citerne-3d-repli"); } }, 3000);
  try { new THREE.GLTFLoader().load("assets/3d/citerne.glb", gl => { try { if (FIRE.tank !== g || g.userData.cit3) return; done = 1; g.children.forEach(o => { o.visible = false; }); const m = gl.scene; /* arrivée après le repli : les boîtes repartent */ m.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(m), sz = bb.getSize(new THREE.Vector3()), c = bb.getCenter(new THREE.Vector3()); const L = Math.max(sz.x, sz.z), sc = 9.4 / L;
      const w = new THREE.Group(); m.position.set(-c.x, -bb.min.y, -c.z); w.add(m); w.scale.setScalar(sc); if (sz.z > sz.x) w.rotation.y = Math.PI / 2; w.position.y = 0; w.userData.cit3 = 1; m.traverse(o => { if (o.isMesh) { o.castShadow = false; o.frustumCulled = false; } }); g.add(w); g.userData.cit3 = w; stat("citerne-3d"); } catch (e) { show(); } }, undefined, () => show()); } catch (e) { show(); } }'''
rep(OLD, NEW)
rep('function fireTank(sp) {', 'try { window.__FIRE = () => ({ FIRE, fireStart, makeCar, MODELS }); } catch (e) {} /* pour tests/camions.js */\nfunction fireTank(sp) {')
s, n = re.subn(r'GAME_V = "310\.225"', 'GAME_V = "310.226"', s); assert n >= 1
open(p, "w", encoding="utf-8").write(s); print("226a ok")
