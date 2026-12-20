# V310.309.6 · 60 i/s sans changement visuel (309.5 : 33 i/s, calcul 26 ms, rendu 16,4 ms sur l'iMac)
#   Le tri hors champ (309.4, −8 ms mesurés) s'étend à TOUS les groupes du décor dont la forme est stable (avant : passants et voitures seulement)
#   Exclus (leur boîte ne dit pas où ils se dessinent) : séries (InstancedMesh), nuages de points, lumières, shaders qui déplacent les sommets, objets toujours dessinés, objets avec un rappel avant rendu
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('for (const o of scene.children) { if (!o.isGroup || o === carMesh || o === meMesh || (G.parked && o === G.parked.mesh)) continue; let e = old.get(o);',
    'for (const o of scene.children) { if (!(o.isGroup || o.type === "Object3D") || o === carMesh || o === meMesh || o === camera || (G.parked && o === G.parked.mesh)) continue; let e = old.get(o);')
rep('let sk = false, bad = false; o.traverse(c => { if (c.isSkinnedMesh) sk = true; if (c.isLight || c.isCamera) bad = true; }); const ok = !bad && (sk || !!u.isCar);',
    'let sk = false, bad = false, n = 0; const OBR = THREE.Object3D.prototype.onBeforeRender; o.traverse(c => { n++; if (c.isSkinnedMesh) sk = true; if (c.isLight || c.isCamera || c === camera || c.isInstancedMesh || c.isPoints || c.isLine) bad = true; else if (c !== o && c.onBeforeRender !== OBR) bad = true; else if (c.material && !c.isSkinnedMesh && !(c.userData && c.userData.carShadow)) { for (const m of [].concat(c.material)) if (m && (m.isShaderMaterial || m.isRawShaderMaterial)) bad = true; if (c.frustumCulled === false) bad = true; } }); const ok = !bad && (sk || !!u.isCar || n >= 3); /* V310.309.6 : tous les groupes stables */')
rep('const GAME_V = "310.309.5";', 'const GAME_V = "310.309.6";')
open(p, "w", encoding="utf-8").write(s); print("ok")
