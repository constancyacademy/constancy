#!/usr/bin/env python3
"""• Monde · Routes dégagées (23.12.2026, retour du • Testeur sur la V310.323)
Rien ne se trouve plus sur la chaussée des routes raccordées : image ET obstacle.
À passer APRÈS tools/patch_monde_routes.py. Même témoin : ?routes=0.
Usage : python3 tools/patch_monde_routes_degagees.py index.html
"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const RTC = {" in s:
    print("déjà posé"); sys.exit(0)
assert "const RTE = {" in s, "passer d'abord tools/patch_monde_routes.py"

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:120])
    s = s.replace(a, b)

# 1. tracé des routes lisible AVANT leur construction (la campagne est plantée avant roadsPrepare)
rep("const PATHS = [[[95, -830], ", """/* • Monde, 23.12.2026 (• Testeur : « 20 orangers sur la route des Pins ») · ROUTES DÉGAGÉES : distance au bord de la chaussée, connue avant que les routes soient construites.
   Les tirages au sort restent les mêmes, le reste du décor ne bouge pas */
const RTC = { on: RTE.on, h: null, cs: 32,
  prep() { const h = new Map(), L = RDX.ready ? RDX.list.map(Q => [Q.P, Q.w]) : RDS_DEF.map(D => [crPts(!RTE.ok && RTE.K[D.id] ? RTE.K[D.id](D.K) : D.K, 4), D.w]).concat(RTE.ok ? [] : RTE.add.map(D => [crPts(D.K, 4), D.w]));
    for (const [P, w] of L) for (let i = 0; i < P.length - 1; i++) { const [ax, az] = P[i], [bx, bz] = P[i + 1], q = [ax, az, bx - ax, bz - az, w / 2], m = w / 2 + 5; for (let a = Math.floor((Math.min(ax, bx) - m) / this.cs); a <= Math.floor((Math.max(ax, bx) + m) / this.cs); a++) for (let b = Math.floor((Math.min(az, bz) - m) / this.cs); b <= Math.floor((Math.max(az, bz) + m) / this.cs); b++) { const k = a * 100003 + b; if (!h.has(k)) h.set(k, []); h.get(k).push(q); } }
    this.h = h; this.rdy = RDX.ready; },
  // [distance au bord (négative sur la chaussée), point de l'axe le plus proche] · null au-delà de 5 m et en ville (rues d'origine)
  near(x, z) { if (!this.on || (Math.abs(x) < 400 && Math.abs(z) < 400)) return null; if (!this.h || this.rdy !== RDX.ready) { try { this.prep(); } catch (e) { return null; } } const L = this.h.get(Math.floor(x / this.cs) * 100003 + Math.floor(z / this.cs)); if (!L) return null; let bd = 5, r = null;
    for (const q of L) { const t = Math.max(0, Math.min(1, ((x - q[0]) * q[2] + (z - q[1]) * q[3]) / (q[2] * q[2] + q[3] * q[3] || 1))), dx = x - q[0] - q[2] * t, dz = z - q[1] - q[3] * t, l = Math.hypot(dx, dz), d = l - q[4]; if (d < bd) { bd = d; r = [d, q[0] + q[2] * t, q[1] + q[3] * t, l > 0.01 ? dx / l : -q[3] / Math.hypot(q[2], q[3]), l > 0.01 ? dz / l : q[2] / Math.hypot(q[2], q[3]), q[4]]; } } return r; },
  d(x, z) { const r = this.near(x, z); return r ? r[0] : 1e9; },
  // un arbre planté sur la chaussée glisse sur le bas-côté : [x, z, écart de hauteur du sol] ou null s'il ne gêne pas
  side(x, z, lim, m) { let r = this.near(x, z); if (!r || r[0] > lim) return null; let nx = x, nz = z; for (let k = 0; k < 6 && r && r[0] < m - 0.05; k++) { nx = r[1] + r[3] * (r[5] + m); nz = r[2] + r[4] * (r[5] + m); r = this.near(nx, nz); } let dy = 0; try { dy = GH(nx, nz) - GH(x, z); if (!(Math.abs(dy) < 6)) dy = 0; } catch (e) {} return [nx, nz, dy]; } };
const PATHS = [[[95, -830], """)

# 2. verger d'orangers : aucun arbre à moins de 7 m de l'axe, couronne comprise (mêmes tirages)
rep("nearPath(x, z) < 5 || (RTE.on && roadDist(x, z) < 4)) continue; const h = csH(x, z), s = 0.85 + r() * 0.35;",
    "nearPath(x, z) < 5) continue; const h = csH(x, z), s = 0.85 + r() * 0.35; if (RTC.d(x, z) < 3.6) { for (let k = 0; k < 15; k++) r(); continue; }")

# 3. palmiers, palmiers du parc, arbres : sur le bas-côté
rep("if (underDeck(x, z, 3)) return; addProp(x, z, 0.35);", "if (underDeck(x, z, 3)) return; { const q = RTC.side(x, z, 0.5, 1.4); if (q) { x = q[0]; z = q[1]; y0 += q[2]; } } addProp(x, z, 0.35);")
rep("function jpalm(x, z, r, y0, big) {\n", "function jpalm(x, z, r, y0, big) { { const q = RTC.side(x, z, 0.6, 1.8); if (q) { x = q[0]; z = q[1]; y0 += q[2]; } }\n")
rep("function realTree(key, x, y, z, ry, sc) {\n", "function realTree(key, x, y, z, ry, sc) { { const q = RTC.side(x, z, 0.8, 1.8); if (q) { x = q[0]; z = q[1]; y += q[2]; } }\n")

# 4. lampadaire d'une route posé sur une autre : retiré (les lampadaires des ponts restent)
rep("function lamp(x, z, y0 = 0) {\n", "function lamp(x, z, y0 = 0) { if (RTC.d(x, z) < 0.25 && Math.abs(y0 - GH(x, z)) < 2.5) return;\n")

# 5. glissière d'une route qui barrait une autre route
rep("if (id === \"D2\" && (z > -700 || z < -1700)) continue; if (Math.abs(GH(", "if (id === \"D2\" && (z > -700 || z < -1700)) continue; if (RTC.d(px, pz) < 0.5) continue; if (Math.abs(GH(")

# 6. hautes herbes et touffes : plus rien sur le bitume
rep("function grassBlocked(x, z) { if (padMask(x, z) > 0.02) return true;", "function grassBlocked(x, z) { if (padMask(x, z) > 0.02 || RTC.d(x, z) < 0.5) return true;")

# (haies et buissons de la campagne : mêmes tirages, pas de buisson sur la chaussée)
rep("addModelGeo(tk[Math.floor(r() * tk.length)], x, h - 0.15, z, r() * 6.28, 0.7 + r() * 0.7); }", "{ const b = RTC.side(x, z, 1.2, 2.6) || [x, z, 0]; addModelGeo(tk[Math.floor(r() * tk.length)], b[0], h - 0.15 + b[2], b[1], r() * 6.28, 0.7 + r() * 0.7); } }")

# 7. port à conteneurs : à côté du Boulevard de l'Est, plus dessus
rep("[[1010, 150, 1.2], [560, 300, 0.4]].forEach(([x, z, ry]) => {", "[RTE.on ? [968, 124, 1.2] : [1010, 150, 1.2], [560, 300, 0.4]].forEach(([x, z, ry]) => {")

# 8. autoroute du Sud : passe à l'est de l'immeuble et ne frôle plus le suivant
rep("A5: K => [...K, [680, 1010], [630, 1090], [560, 1140], [500, 1190],", "A5: K => [...K.slice(0, 5), [714, 925], [708, 970], [684, 1025], [626, 1080], [549, 1125], [495, 1179],")
# 9. aucun entrepôt posé au hasard le long du nouveau tronçon de l'autoroute du Sud (il traversait le périphérique)
rep("for (const sd of [-1, 1]) { const t = kind === \"mix\" ?", "if (RTE.on && Q.D.id === \"A5\" && z > 900) break; for (const sd of [-1, 1]) { const t = kind === \"mix\" ?")

# 10. fougères et buissons du parc : ni sur la route ni par-dessus
rep("function jfern(x, z, y0, r, sc) { ", "function jfern(x, z, y0, r, sc) { { const q = RTC.side(x, z, 1.5, 2.6); if (q) { x = q[0]; z = q[1]; y0 += q[2]; } } ")
rep('else if (q < 0.92) addModelGeo("w_bush", x, h - 0.2, z, r() * 6.28, 1.6 + r() * 1.8);', 'else if (q < 0.92) { const b = RTC.side(x, z, 2, 3.4) || [x, z, 0]; addModelGeo("w_bush", b[0], h - 0.2 + b[2], b[1], r() * 6.28, 1.6 + r() * 1.8); }')
open(f, "w", encoding="utf-8").write(s)
print("posé")
