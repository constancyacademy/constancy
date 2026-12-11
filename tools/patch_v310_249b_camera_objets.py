# V310.249b · ta tâche 2 de l'Expert jeu : CAMÉRA JAMAIS DANS UN OBJET (surface violette plein écran 9 s après la livraison, portière plein écran au début de « Bravo »)
# camClip ne protège la caméra que des immeubles. Les voitures (circulation, voiture garée du joueur quand il est à pied) et les passants n'étaient pas protégés.
# Juste avant chaque image : si la caméra est DANS la boîte d'un de ces objets (boîte exacte du modèle dans son repère, + 25 cm), l'objet n'est pas dessiné pour cette image (comme les jeux à la 3e personne) · rien d'autre ne bouge
# · la voiture que le joueur conduit n'est jamais concernée (vue conducteur) · coût : quelques distances par image, boîte calculée une fois par modèle
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
FN = '''/* V310.249b · caméra jamais dans un objet (voitures, passants) */
const CSH = { hid: [], v: new THREE.Vector3(), b: new THREE.Box3(), n: 0 };
function csBox(m) { let b = m.userData.csb; if (b) return b; const p = m.position.clone(), q = m.quaternion.clone(), sc = m.scale.clone(), par = m.parent; m.position.set(0, 0, 0); m.quaternion.identity(); m.scale.set(1, 1, 1); m.updateMatrixWorld(true); if (par) { m.matrixWorld.copy(m.matrix); m.children.forEach(c => c.updateMatrixWorld(true)); } b = new THREE.Box3().setFromObject(m); m.position.copy(p); m.quaternion.copy(q); m.scale.copy(sc); m.updateMatrixWorld(true); if (!isFinite(b.min.x) || b.isEmpty()) b = new THREE.Box3(new THREE.Vector3(-0.4, 0, -0.4), new THREE.Vector3(0.4, 1.9, 0.4)); m.userData.csb = b; return b; }
function camShield() { try { for (const m of CSH.hid) m.visible = true; CSH.hid.length = 0; if (!camera || G.inside) return; const cp = camera.position;
  const test = (m, r) => { if (!m || !m.visible) return; const dx = cp.x - m.position.x, dz = cp.z - m.position.z; if (dx * dx + dz * dz > r * r) return; m.updateMatrixWorld(); const v = m.worldToLocal(CSH.v.copy(cp)), b = csBox(m), e = 0.25 / Math.max(0.2, m.scale.x || 1); if (v.x > b.min.x - e && v.x < b.max.x + e && v.y > b.min.y - e && v.y < b.max.y + e && v.z > b.min.z - e && v.z < b.max.z + e) { m.visible = false; CSH.hid.push(m); CSH.n++; if (CSH.n === 1) stat("camera-objet-cache"); } };
  for (const a of traffic) if (a && a.mesh) test(a.mesh, 8); if (G.parked && G.parked.mesh && G.parked.mesh !== carMesh) test(G.parked.mesh, 6);
  for (const q of peds) if (q && q.mesh) test(q.mesh, 2); for (const W of WALKERS) if (W && W.h) test(W.h, 2); } catch (e) {} }
'''
rep('function renderFrame0() {', FN + 'function renderFrame0() {')
rep('  if (FXR.on && FXR.comp && !MIR.on && !(DREAM && DREAM.on)) { const nk = typeof nightK', '  camShield(); /* V310.249b */\n  if (FXR.on && FXR.comp && !MIR.on && !(DREAM && DREAM.on)) { const nk = typeof nightK')
open(p, "w", encoding="utf-8").write(s); print("249b ok")
