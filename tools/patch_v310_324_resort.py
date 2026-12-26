#!/usr/bin/env python3
"""V310.324 · Entrée du Dino Resort (Thomas, 24.12.2026 : « la porte est fermée, on ne peut même pas entrer dans le parc »)
1. Sans verrou ici : celui des 2 missions est remis, avec un panneau, par patch_v310_324_porte.py (demande de Thomas du 24.12 à 15h48).
2. Une vraie rampe monte sous l'arche : la dalle faisait un mur de presque 3 m devant l'entrée.
3. Aucun arbre ni herbe dans le passage : un palmier y arrêtait les voitures.
Témoin : ?resort=0. Usage : python3 tools/patch_v310_324_resort.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "RES_OK" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep('function resLocalInv(x, z) {', '''const RES_OK = !/[?&]resort=0/.test(location.search); /* V310.324 : entrée ouverte, rampe de 16 m de large sous l'arche */
/* position dans le passage de l'entrée [côté, distance au centre], ou null */
function resPath(x, z, m) { if (!RES_OK || z > -2820 || z < -3000 || x > 10 || x < -160) return null; const a = Math.atan2(JW.hub[0] - RES.c[0], JW.hub[1] - RES.c[1]), c = Math.cos(a), s = Math.sin(a), dx = x - RES.c[0], dz = z - RES.c[1], lx = dx * c - dz * s, lz = dx * s + dz * c; return Math.abs(lx) < 8 + m && lz > RES.R - 2 && lz < RES.R + 52 ? [lx, lz, a] : null; }
/* un arbre tiré au milieu du passage se plante sur le côté, sans changer les tirages suivants */
function resSide(x, z) { const q = resPath(x, z, 4); if (!q) return null; const lx = (q[0] < 0 ? -1 : 1) * (14 + Math.abs(q[0]) * 0.5); return [RES.c[0] + lx * Math.cos(q[2]) + q[1] * Math.sin(q[2]), RES.c[1] - lx * Math.sin(q[2]) + q[1] * Math.cos(q[2])]; }
/* la rampe part du bord de la dalle et rejoint le terrain là où il est à la même hauteur */
function resRamp() { if (RES.rp) return RES.rp; const Y = RES.y, at = (lx, lz) => { const q = resLocal(lx, lz); return landH(q[0], q[1]); }; let e = 150; for (let l = 108; l < 150; l += 2) if (Math.min(at(-8, l), at(0, l), at(8, l)) > Y - 0.35 - (l - 100) * 0.07) { e = l; break; } return RES.rp = { e, y0: Y + 0.02, y1: at(-8, e) + 0.03, y2: at(8, e) + 0.03 }; }
function resRampY(lx, lz) { const r = resRamp(), y = r.y1 + (r.y2 - r.y1) * (lx + 8) / 16; return r.y0 + (y - r.y0) * clamp((lz - RES.R) / (r.e - RES.R), 0, 1); }
function resRampH(x, z) { const q = resPath(x, z, 0.3); return q && q[1] <= resRamp().e ? resRampY(q[0], q[1]) : null; }
function buildResRamp(deckM, white, neon) { const r = resRamp(), z0 = RES.R - 0.6, L = r.e - z0, g = new THREE.Group(), box = (w, top, bot, x, m) => { const b = new THREE.BoxGeometry(w, 1, L, 1, 1, 16), p = b.attributes.position, u = b.attributes.uv; for (let i = 0; i < p.count; i++) { const lz = p.getZ(i) + z0 + L / 2, y = resRampY(p.getX(i) + x, lz) - RES.y + (p.getY(i) > 0 ? top : bot); p.setXYZ(i, p.getX(i) + x, y, lz); u.setXY(i, (p.getX(i)) / 8, lz / 8); } b.computeVertexNormals(); b.computeBoundingSphere(); return new THREE.Mesh(b, m); };
  g.position.set(RES.c[0], RES.y, RES.c[1]); g.rotation.y = RES.ang; g.userData.noSolid = true; g.add(box(16.4, 0, -6, 0, deckM)); [-1, 1].forEach(s => { g.add(box(0.5, 0.75, -6, s * 8.4, white), box(0.54, 0.86, 0.75, s * 8.4, neon)); });
  scene.add(g); RES.rampG = g; const N = 5; [-1, 1].forEach(s => { for (let k = 0; k < N; k++) { const d = L / N, q = resLocal(s * 8.4, z0 + d * (k + 0.5)); obstBar(q[0], q[1], 0.5, d, RES.ang); } }); }
function resLocalInv(x, z) {''')
rep('if (dr < R[2]) { if (RES.lag)', 'if (RES_OK && dr >= R[2] - 1 && dr < R[2] + 52) { const rr = resRampH(x, z); if (rr != null) return Math.max(h, rr); } if (dr < R[2]) { if (RES.lag)')
rep('const ed = new THREE.Mesh(new THREE.TorusGeometry(RES.R, 0.35, 6, 96), P(0xf3eee4)); ed.rotation.x = Math.PI / 2;', 'const eg = RES_OK ? 0.085 : 0, ed = new THREE.Mesh(new THREE.TorusGeometry(RES.R, 0.35, 6, 96, Math.PI * 2 - eg * 2), P(0xf3eee4)); ed.rotation.x = Math.PI / 2; if (eg) ed.rotation.z = Math.PI / 2 + eg;')
rep("  // palmiers autour de la promenade\n  { const n = 46,", "  if (RES_OK) buildResRamp(RES.deckM, P(0xf3eee4), neonP);\n  // palmiers autour de la promenade\n  { const n = 46,")
rep('if (G.mode === "play" && P && !CREATOR && (P.storyI || 0) < 2) { const o = G.onFoot ? G.me : G.car; if (o) { const dx = o.x - RES.c[0]', 'if (!RES_OK && G.mode === "play" && P && !CREATOR && (P.storyI || 0) < 2) { const o = G.onFoot ? G.me : G.car; if (o) { const dx = o.x - RES.c[0]')
rep('RES.grp.visible = show; if (!show) return;', 'RES.grp.visible = show; if (RES.rampG) RES.rampG.visible = d < 900; if (!show) return;')
rep('if (pkgHole(x, z, 4)) z -= 24;\n  addProp(x, z, 0.4);', 'if (pkgHole(x, z, 4)) z -= 24; { const q = resSide(x, z); if (q) { x = q[0]; z = q[1]; } }\n  addProp(x, z, 0.4);')
rep('if (pkgHole(x, z, 3)) z -= 24; const n = 5 + Math.floor(r() * 2);', 'if (pkgHole(x, z, 3)) z -= 24; { const q = resSide(x, z); if (q) { x = q[0]; z = q[1]; } } const n = 5 + Math.floor(r() * 2);')
rep('function grassBlocked(x, z) { if (RTC.d(x, z) < 0.5) return true;', 'function grassBlocked(x, z) { if (RTC.d(x, z) < 0.5) return true; if (resPath(x, z, 0.6)) return true;')
open(f, "w", encoding="utf-8").write(s)
print("posé")
