#!/usr/bin/env python3
"""V310.204h : le sapin géant sortait de la rivière (-28,140 : isWater, GH 0).
Il part au centre du parc « 9,7 » (140,28), plein est du Dépôt, sur la même rangée."""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
R = [
 ("const XM = { built: false, off: false, X: -28, Z: 140 }",
  "const XM = { built: false, off: false, X: 140, Z: 28 /* V310.204h : hors de la rivière, parc à l'est du Dépôt */ }"),
 ("est dans le parc juste au sud du Dépôt. Un cadeau",
  "est dans le parc juste à l'est du Dépôt. Un cadeau"),
]
for a, b in R:
    if b in s: continue
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s)
print("204h ok")

# 2e partie : les palmiers du parc (InstancedMesh) qui traversent le sapin sont retirés à 6 m autour (échelle 0), une seule fois à la construction
s = open(p, encoding="utf-8").read()
a = '  scene.add(g); XM.g = g; stat("noel-sapin"); }'
b = ('  scene.add(g); XM.g = g; stat("noel-sapin"); try { const M = new THREE.Matrix4(), V = new THREE.Vector3(), Z = new THREE.Matrix4().makeScale(0, 0, 0); scene.traverse(o => { if (!o.isInstancedMesh || o.parent === g) return; let ch = false; o.updateMatrixWorld(); for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, M); V.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld); if (Math.abs(V.x - XM.X) < 6 && Math.abs(V.z - XM.Z) < 6 && Math.hypot(V.x - XM.X, V.z - XM.Z) < 6) { o.setMatrixAt(i, Z); ch = true; } } if (ch) o.instanceMatrix.needsUpdate = true; }); } catch (e) {} /* V310.204h : plus de palmier à travers le sapin */ }')
if b not in s:
    assert s.count(a) == 1, "fin xmasBuild"
    s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s)
print("204h palmiers ok")
