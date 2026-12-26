#!/usr/bin/env python3
# • Développeur · Physique · V310.323 · MAISONS SOLIDES (signalé par le • Testeur le 23.12.2026 à 18h28, règle de Thomas : « On doit plus passer à travers les choses »)
# usage : python3 tools/patch_physique_maisons.py index.html   (rejouable : « déjà posé »)   témoin : ?maisons=0
# 1. pavillons de l'est (anneaux et Port-Est) : une boîte pour le corps, une pour le garage, la véranda et l'allée restent ouvertes · 2. leurs haies de 2 m
# 3. maison hantée · villas de la Palme : la boîte existait (corps seul), les bords et les murets qui dépassaient sont fermés · seulement des boîtes, aucun modèle modifié, aucun objet dessiné en plus
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const MAISB = " in s: print("déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

rep("function buildResidence() { const R = REG[4]", """/* V310.323 · MAISONS SOLIDES · ?maisons=0 remet l'ancien comportement */
const MAISB = { on: !/[?&]maisons=0\\b/.test(location.search), n: 0, haies: 0 };
function maisBox(p, lx, lz, w, d) { const c = Math.cos(p.ry), s = Math.sin(p.ry); MAISB.n++; return sudBox(p.x + lx * c + lz * s, p.z - lx * s + lz * c, w, d, p.ry); } /* repère de la maison : façade en z = 0, corps vers les z négatifs */
function maisResi(p) { if (!MAISB.on) return; const W = [11, 12.5, 10][p.v]; maisBox(p, 0, -4.5, W, 9); if (p.v < 2) maisBox(p, W / 2 + 2.4, -3.4, 5.4, 6.5); /* mêmes cotes que la rue des Lilas */
  let a = 1e9, b = -1e9; for (let f = -8.6; f <= 8.6; f += 0.8) { const x = p.x + p.tx * 9.2 - p.nx * (2 + f), z = p.z + p.tz * 9.2 - p.nz * (2 + f); if (roadDist(x, z) < 2.2) continue; a = Math.min(a, f); b = Math.max(b, f); } /* la haie s'arrête avant le trottoir */
  if (b - a > 2) { const m = 2 + (a + b) / 2; sudBox(p.x + p.tx * 9.2 - p.nx * m, p.z + p.tz * 9.2 - p.nz * m, 1.3, b - a + 0.8, Math.atan2(p.nx, p.nz)); MAISB.haies++; } }
function maisLux(q) { if (!MAISB.on || !q.lux) return; if (q.v === 4) maisBox(q, 0, -9, 22, 15); else if (q.v === 5) { maisBox(q, 7.5, -2, 9, 0.9); maisBox(q, 11.9, -9, 0.9, 14); } }
function buildResidence() { const R = REG[4]""")
rep("RESI.n = spots.length;", "RESI.n = spots.length; spots.forEach(maisResi);")
rep("  /* pontons en bois entre les îles voisines", "  V.forEach(maisLux);\n  /* pontons en bois entre les îles voisines")
rep("EGGS.house = { x, y, z, m }; POI_EXCL.push([x, z, 13]);", "EGGS.house = { x, y, z, m }; POI_EXCL.push([x, z, 13]); if (MAISB.on) { const q = { x, z, ry: m.rotation.y }; maisBox(q, 0, -4.5, 12.5, 9); maisBox(q, 8.65, -3.4, 5.4, 6.5); }")
open(p, "w", encoding="utf-8").write(s); print("ok")
