#!/usr/bin/env python3
# V310.323 · L1j : à pied, ta voiture garée ne disparaît plus quand la caméra s'en approche, la caméra passe au-dessus · python3 tools/patch_file_voiture_garee.py index.html
# Aucun dessin en plus. Témoin : ?garee=0
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const CGAR = " in s: print("L1j : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('function camShield() { try {', r'''const CGAR = { on: !/[?&]garee=0\b/.test(location.search), t: new THREE.Vector3(), d: new THREE.Vector3() }; /* V310.323 · L1j : la caméra monte au-dessus de la voiture garée au lieu de la faire disparaître · témoin ?garee=0 */
function camOver(m) { if (!CGAR.on || !G.onFoot || G.fpv || CINE.on || G.map3d || !m || !m.visible) return; const cp = camera.position, dx = cp.x - m.position.x, dz = cp.z - m.position.z; if (dx * dx + dz * dz > 64) return;
  m.updateMatrixWorld(); const b = camBox(m), sc = Math.max(0.2, m.scale.x || 1), v = m.worldToLocal(CSH.v.copy(cp)), hx = Math.max(b.min.x - v.x, 0, v.x - b.max.x), hz = Math.max(b.min.z - v.z, 0, v.z - b.max.z), k = 1 - sstep(0.3, 1.6, Math.hypot(hx, hz) * sc); if (k <= 0) return;
  const top = m.position.y + b.max.y * sc + 0.45, y = cp.y + (top - cp.y) * k; if (y <= cp.y + 0.005) return; const o = G.me, L = Math.max(1.5, Math.hypot(o.x - cp.x, o.z - cp.z)); camera.getWorldDirection(CGAR.d); CGAR.t.copy(cp).addScaledVector(CGAR.d, L); cp.y = y; camera.lookAt(CGAR.t); camera.updateMatrixWorld(); }
function camShield() { try {''')
rep('if (!camera || G.inside) return; const cp = camera.position;\n  const test = (m, r, mg = 0.25)', 'if (!camera || G.inside) return; if (G.parked) camOver(G.parked.mesh); const cp = camera.position;\n  const test = (m, r, mg = 0.25)')
open(p, "w", encoding="utf-8").write(s); print("L1j : posé (2 remplacements) · témoin ?garee=0")
