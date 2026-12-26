#!/usr/bin/env python3
# • Développeur · Physique · V310.323 · À PIED CONTRE UN MUR (constat du • Réalisateur, 23.12.2026 : choc à moto contre une maison de campagne (−160, −1045), caméra dans la maison, « Petit coup de pouce » en boucle)
# usage : python3 tools/patch_physique_murs.py index.html   (rejouable : « déjà posé »)   témoin : ?murs=0
# 1. contre une maison, le coup de pouce ne part que si le joueur est vraiment coincé (aucune direction libre) · ailleurs (relief, cuvette, eau) il marche comme avant
# 2. hors de la ville, à pied, la caméra s'approche au lieu d'entrer dans une maison (comme en ville) · en voiture, rien ne change
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
MAISON = """function mursMaison(x, z) { const t = b => { if (b[6] || Math.min(b[2], b[3]) < 2.2) return false; const dx = x - b[0], dz = z - b[1], cs = Math.cos(b[4]), sn = Math.sin(b[4]); return Math.abs(dx * cs - dz * sn) < b[2] + 1.4 && Math.abs(dx * sn + dz * cs) < b[3] + 1.4; }; const l = SUDB.map.get(Math.floor(x / SUDB.cell) + "," + Math.floor(z / SUDB.cell)); return !!(l && l.some(t)) || !!(CS_BOX && z < -470 && CS_BOX.some(t)); } /* collé à une maison : partout ailleurs (relief, cuvette, eau), le coup de pouce marche comme avant */
"""
if "const MURS = " in s:
    if "function mursMaison" in s: print("déjà posé"); sys.exit(0)
    a = "function mursLibre(me) { if (!MURS.on) return false;"; assert s.count(a) == 1  # première version (18h50) déjà posée : seule la règle du coup de pouce est complétée
    s = s.replace(a, MAISON + "function mursLibre(me) { if (!MURS.on || !mursMaison(me.x, me.z)) return false;"); open(p, "w", encoding="utf-8").write(s); print("mis à jour"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

rep("const UNST = { t: 0, x: 0, z: 0 };", """const UNST = { t: 0, x: 0, z: 0 };
/* V310.323 · À PIED CONTRE UN MUR · ?murs=0 remet l'ancien comportement */
const MURS = { on: !/[?&]murs=0\\b/.test(location.search) };
""" + MAISON + """function mursLibre(me) { if (!MURS.on || !mursMaison(me.x, me.z)) return false; let n = 0; for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6, sx = Math.sin(a), cz = Math.cos(a), o = { x: me.x, z: me.z }; for (let q = 0; q < 6; q++) { o._lx = o.x; o._lz = o.z; o.x += sx * 0.25; o.z += cz * 0.25; collide(o, 0.6, false); } if ((o.x - me.x) * sx + (o.z - me.z) * cz > 1.2 && !isWater(o.x, o.z)) n++; } return n >= 3; } /* au moins 3 directions sur 12 où l'on avance de plus d'1,2 m : pas coincé */
function mursCam(o, tx, tz, cy, gy) { if (!MURS.on || !G.onFoot || G.inside || cy > gy + 7) return 1; const L = []; const near = (l, z0) => { if (l) for (const b of l) { if (b[6] || Math.min(b[2], b[3]) < 2.2 || L.includes(b)) continue; const R = Math.hypot(b[2], b[3]) + 12; if (Math.abs(o.x - b[0]) < R && Math.abs(o.z - b[1]) < R) L.push(b); } };
  const c = SUDB.cell, i0 = Math.floor(Math.min(o.x, tx) / c), i1 = Math.floor(Math.max(o.x, tx) / c), j0 = Math.floor(Math.min(o.z, tz) / c), j1 = Math.floor(Math.max(o.z, tz) / c); for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) near(SUDB.map.get(i + "," + j)); if (o.z < -470 && CS_BOX) near(CS_BOX); if (!L.length) return 1;
  const dans = (b, x, z, m) => { const dx = x - b[0], dz = z - b[1], cs = Math.cos(b[4]), sn = Math.sin(b[4]); return Math.abs(dx * cs - dz * sn) < b[2] + m && Math.abs(dx * sn + dz * cs) < b[3] + m; };
  for (let s = 1; s <= 12; s++) { const t = s / 12, x = o.x + (tx - o.x) * t, z = o.z + (tz - o.z) * t; for (const b of L) if (dans(b, x, z, 0.3) && !dans(b, o.x, o.z, -0.2)) return Math.max(0.12, (s - 1.5) / 12); } return 1; }""")
rep("UNST.t += dt; if (UNST.t < 1.4) return; UNST.t = 0;", "UNST.t += dt; if (UNST.t < 1.4) return; UNST.t = 0; if (mursLibre(me)) return;")
rep("if (G.inside || Math.abs(o.x) > HALF + 20 || Math.abs(o.z) > HALF + 20) return 1;", "if (G.inside || Math.abs(o.x) > HALF + 20 || Math.abs(o.z) > HALF + 20) return mursCam(o, tx, tz, cy, gy);")
open(p, "w", encoding="utf-8").write(s); print("ok")
