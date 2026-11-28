# V310.138 · URGENCE ÉCRAN NOIR SUR ORDINATEUR (Thomas 15h14, Mac, site + appli installée)
# Cause mesurée sur l'iMac de Thomas : le nombre de lumières ponctuelles de la ville change en cours de partie (aura, salle, maison, jungle, miroir : 2 → 5, ajoutées au fil
# du chargement différé), three.js recompile alors les matériaux, et le pilote graphique du Mac rend un programme qui attend 4 lumières quand le source en déclare 3
# → « Cannot read properties of undefined (reading 'position') » à chaque image, écran noir (la V310.137 recompilait, sans effet).
# Correctif : 5 lumières ponctuelles éteintes posées dès la création de la ville ; chaque vraie lumière ajoutée prend la place d'une éteinte (et la rend en partant),
# donc le nombre ne bouge plus jamais, une seule version des shaders, plus de recompilation en cours de partie.
import os, re
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('  sun = new THREE.DirectionalLight(0xffe2c0, 0.8); scene.add(sun); scene.add(sun.target);\n',
    '  sun = new THREE.DirectionalLight(0xffe2c0, 0.8); scene.add(sun); scene.add(sun.target);\n'
    '  /* V310.138 · nombre de lumières ponctuelles fixe (5) du début à la fin : plus de recompilation des shaders en cours de partie (écran noir sur Mac) */\n'
    '  { const POOL = []; for (let i = 0; i < 5; i++) { const d = new THREE.PointLight(0x000000, 0, 1); d.userData.pool = 1; d.position.set(0, -5000, 0); POOL.push(d); THREE.Object3D.prototype.add.call(scene, d); }\n'
    '    const A = THREE.Object3D.prototype.add, D = THREE.Object3D.prototype.remove, real = o => o && o.isPointLight && !o.userData.pool;\n'
    '    scene.add = function (...a) { for (const o of a) if (real(o) && o.parent !== scene) { const d = POOL.find(x => x.parent === scene); if (d) D.call(scene, d); } return A.apply(scene, a); };\n'
    '    scene.remove = function (...a) { const back = a.filter(o => real(o) && o.parent === scene).length; const r = D.apply(scene, a); for (let k = 0; k < back; k++) { const d = POOL.find(x => x.parent !== scene); if (d) A.call(scene, d); } return r; };\n'
    '    window.__plPool = () => { let k = 0; scene.traverse(o => { if (o.isPointLight) k++; }); return k; }; }\n')
open(p, "w", encoding="utf-8").write(s)
w = os.path.join(R, "sw.js"); ws = open(w, encoding="utf-8").read(); ws2 = re.sub(r"const V = 'constancy-\d+';", "const V = 'constancy-202611281620';", ws, count=1); assert ws2 != ws; open(w, "w", encoding="utf-8").write(ws2)
print("OK", n, "remplacements")
