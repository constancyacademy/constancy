#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · BEBE1 : le bébé porté reste devant son parent en marche (retouche du validé, limitée à ce point, 27.12 à 17h27).
Avant : accroché à l'os du buste, 0,6 m plus bas. Dès que le buste se penche pour marcher, il passait dans le corps ou dans le dos. Il suit maintenant le corps entier, contre le ventre, avec le petit balancement du pas.
?bebe=0 pour revenir. Usage : python3 tools/patch_v310_325_bebe.py index.html · rejouable."""
MARQUE = "const BEB = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function pedBaby(h) {", "/* V310.325 (BEBE1) · ?bebe=0 */ const BEB = !/[?&]bebe=0\\b/.test(location.search);\nfunction pedBaby(h) {")
rep("  ch.add(bb); h.position.copy(s0);", """  if (BEB) { const S = h.scale; bb.scale.set(bb.scale.x * ws.x / (S.x || 1), bb.scale.y * ws.y / (S.y || 1), bb.scale.z * ws.z / (S.z || 1)); bb.position.set(0, 0.98, 0.25); bb.quaternion.identity(); h.add(bb); bb.userData.porte = ch; } else ch.add(bb);
  h.position.copy(s0);""")
rep("if (p.baby) p.baby.visible = p.mesh.visible;", "if (p.baby) { p.baby.visible = p.mesh.visible; if (BEB) p.baby.position.y = 0.98 + Math.sin(performance.now() / 1000 * 7 + p.i) * 0.012; }")
open(f, "w", encoding="utf-8").write(s); print("posé")
