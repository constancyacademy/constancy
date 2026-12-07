#!/usr/bin/env python3
"""V310.204k : faisceaux du phare plus doux (capture de nuit : deux longues lames blanches) · opacité 0,55 → 0,3,
dégradé qui s'éteint plus tôt (0,25 → 0,18 à 25 %), faisceau plus fin au départ et à l'arrivée."""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
R = [('gr.addColorStop(0.25, "rgba(255,255,255,.45)")', 'gr.addColorStop(0.25, "rgba(255,255,255,.18)")'),
     ('new THREE.CylinderGeometry(1.1, 16, 210, 18, 1, true)', 'new THREE.CylinderGeometry(0.7, 11, 210, 18, 1, true)'),
     ('u.mat.opacity = 0.55 * k;', 'u.mat.opacity = 0.3 * k; /* V310.204k */')]
for a, b in R:
    if b in s: continue
    assert s.count(a) == 1, a; s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s); print("204k ok")
