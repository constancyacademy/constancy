#!/usr/bin/env python3
# V310.323 · Montagne : les buttes font monter et sauter au lieu de freiner (Thomas, 23.12.2026 17h36)
#   1. Voiture hors route : la pente se juge sur 14 m, plus sur 3 m. L'élan reste, la vitesse baisse peu à peu dans une vraie côte (le sommet se gagne toujours en 4×4 ou en moto).
#   2. Relief : le véhicule garde son élan vertical et décolle quand le sol se dérobe sous lui, hors route, au-dessus de 7 m/s.
#   3. Terrain de motocross : on roule sur les bosses, les tremplins et les virages relevés, on ne passe plus à travers.
#   4. Quitter la route ne freine plus d'un coup. Le message du saut est réservé aux vrais sauts.
# usage : python3 tools/patch_v310_323_montagne.py index.html   (après patch_v310_322_pilote.py · rejouable · ?butte=0 : comme avant)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const BUTTE" in s: print("montagne : déjà posé"); sys.exit(0)
assert "const PILO" in s, "poser patch_v310_322_pilote.py avant"
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:90]); s = s.replace(a, b)
rep('/* pilote et véhicule ensemble dans les sauts', '''/* buttes et pentes de la montagne (?butte=0) · y, v : hauteur et élan vertical du véhicule posé sur le relief */
const BUTTE = { on: !/[?&]butte=0/.test(location.search), y: null, v: 0 };
/* pilote et véhicule ensemble dans les sauts''')
# 1. pente
rep('  if (offRoad && c.z < -470 && !ok4 && c.v > 0) { const gh0',
    '''  if (BUTTE.on && offRoad && c.z < -470 && !ok4 && c.v > 0) { const sx = Math.sin(c.h), sz = Math.cos(c.h), sl = (GH(c.x + sx * 11, c.z + sz * 11) - GH(c.x - sx * 3, c.z - sz * 3)) / 14;
    if (sl > 0.24 && !(c.air > 0)) { const vm = Math.max(2.5, def.max * 0.6 * (1 - (sl - 0.24) / 0.3)); if (c.v > vm) c.v = Math.max(vm, c.v - (6 + 26 * (sl - 0.24)) * dt); if (c.v < 4 && (!G.slopeHint || performance.now() - G.slopeHint > 15000)) { G.slopeHint = performance.now(); help("Trop raide pour cette voiture. Le sommet se gagne en <b>4×4 (SUV)</b> ou en <b>moto-cross</b> : il y en a au pied de la montagne.", 6); } } }
  else if (!BUTTE.on && offRoad && c.z < -470 && !ok4 && c.v > 0) { const gh0''')
# 3. terrain de motocross : la hauteur de la piste (dessinée par buildMX) compte comme un tremplin
rep('function rampH(x, z) { let m = 0;', '''function mxTop(x, z) { if (typeof MX === "undefined" || !MX.ok || !MX.S || !BUTTE.on || Math.abs(x - MXC.cx) > 95 || Math.abs(z - MXC.cz) > 95) return 0; const S = MX.S, n = S.n; let b = 1e9, j = 0;
  for (let i = 0; i < n; i++) { const dx = x - S.x[i], dz = z - S.z[i], d = dx * dx + dz * dz; if (d < b) { b = d; j = i; } } if (b > 36) return 0;
  const lat = (x - S.x[j]) * S.nx[j] + (z - S.z[j]) * S.nz[j], al = Math.abs(lat), u = ((x - S.x[j]) * S.nz[j] - (z - S.z[j]) * S.nx[j]) / MX.step, q = (j + (u > 0 ? 1 : -1) + n) % n, t = Math.min(1, Math.abs(u)), h = S.hp[j] * (1 - t) + S.hp[q] * t, bank = Math.sign(S.k[j]) === Math.sign(lat) ? Math.min(1.5, Math.abs(S.k[j]) * 26) * Math.min(1, al / 4) : 0;
  return (h + bank + 0.12) * (al < 4 ? 1 : Math.max(0, 1 - (al - 4) / 1.8)); } /* hauteur de la piste de motocross */
function rampH(x, z) { let m = z < -1300 ? mxTop(x, z) : 0;''')
# 4. quitter la route
rep('else c.v += (vmax - c.v) * Math.min(1, dt * 1.5); }', 'else c.v += (vmax - c.v) * Math.min(1, dt * (BUTTE.on && offRoad && c.z < -470 ? 0.5 : 1.5)); }')
# 2. saut sur le relief
# bord d'un tremplin : l'élan de la montée est gardé à toutes les cadences d'image · face raide d'une bosse : on monte dessus en quelques images, sans être catapulté
rep('/ 1.4 : 0; c.jv = rh > 0 ? sl', '''/ 1.4 : 0, face = BUTTE.on && rh > 0 && gnd - c.jy > 0.6; if (BUTTE.on && rh > 0) { const rf = rampH(c.x + fx * 0.7, c.z + fz * 0.7); if (rf < rh - 0.5) sl = (rh - rampH(c.x - fx * 0.7, c.z - fz * 0.7)) / 0.7; sl = face ? 0.15 : clamp(sl, -0.8, 0.62); } c.jv = rh > 0 ? sl''')
rep('const fx = Math.sin(c.h), fz = Math.cos(c.h), sl = rh > 0', 'const fx = Math.sin(c.h), fz = Math.cos(c.h); let sl = rh > 0')
rep('c.jy = gnd; c.air = 0; c.air0 = null; if (rh > 0) pitch = -Math.atan(sl); }',
    '''c.jy = face ? Math.min(gnd, c.jy + Math.max(3, c.v) * dt) : gnd; c.air = 0; c.air0 = null; if (rh > 0) pitch = -Math.atan(sl);
    if (BUTTE.on && offRoad && !rh && c.z < -470 && !DK.onDeck && !(DREAM && DREAM.on) && c.v > 7) { const vs = clamp((ghF - ghB) / 4.4 * c.v * Math.cos(c.vh - c.h), -40, 14); if (BUTTE.y != null && Math.abs(BUTTE.y - gnd) > 4) BUTTE.y = null; if (BUTTE.y != null) { BUTTE.v -= 23 * dt; BUTTE.y += BUTTE.v * dt; }
      if (BUTTE.y == null || BUTTE.y <= gnd) { BUTTE.y = gnd; BUTTE.v = vs; } else { c.jy = Math.min(BUTTE.y, gnd + 0.34); if (BUTTE.y > gnd + 0.12) { c.jy = BUTTE.y; c.jv = BUTTE.v; c.air = dt; c.air0 = { x: c.x, z: c.z }; c.butte = 1; BUTTE.y = null; } } } else BUTTE.y = null; }''')
rep('if (c.air > 0.4) landJump(d, c.air);', 'if (c.air > (c.butte ? 0.8 : 0.4)) landJump(d, c.air); else if (c.butte && c.air > 0.3 && typeof thump === "function") thump(0.18); c.butte = 0; BUTTE.y = null;')
rep('BUTTE.y = null; c.jy = gnd;', 'BUTTE.y = null; if (!(BUTTE.on && rh > 0 && gnd - c.jy > 0.6)) c.jy = gnd;')
open(p, "w", encoding="utf-8").write(s); print("montagne posée", len(s))
