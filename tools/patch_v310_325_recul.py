#!/usr/bin/env python3
"""• Développeur, 29.12.2026 · ENVERS1, fin : aucune voiture ne recule (refus du • Testeur sur e7f032b, point 6).
Avant : au bout d'une route hors ville, la voiture repartait dans l'autre sens pendant que son nez regardait encore l'ancien (jusqu'à 2,9 m en arrière). Sur les ponts, le nez suivait la route en retard.
· Demi-tour sur un vrai demi-cercle, d'une voie à l'autre, en 1,8 s : Le nez regarde toujours là où la voiture va. Elle ralentit avant et reprend son allure après.
· Ponts : Même demi-tour, et le nez suit les virages de près.
?envers=0 pour revenir. Usage : python3 tools/patch_v310_325_recul.py index.html · rejouable, après demitour et choc1. Banc : tools/banc_developpeur/recul.js"""
MARQUE = "function demiTour("
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function updateDecks(dt) {", """/* V310.325 · ENVERS1 : au bout d'une route ou d'un pont, la voiture c décrit un demi-cercle de rayon r (m) d'une voie à l'autre · L = longueur (m), d = sens (1 ou -1), v = vitesse (m/s), e = mètres de l'axe par vrai mètre · la position s suit l'axe, c.dm va de 1 à 0 */
function demiTour(c, s, L, r, d, v, dt, e = 1) { if (c.dm > 0) { c.dm = Math.max(0, c.dm - dt / 1.8); return [c.ds - d * r * c.de * Math.sin(Math.PI * c.dm), d]; }
  const b = r * e; s += d * Math.min(v, r * 1.75 * e + Math.max(0, Math.min(s, L - s) - b) * 0.7) * dt; if (d > 0 ? s > L - b : s < b) { c.ds = s; c.de = e; c.dm = 1; d = -d; } return [s, d]; }
/* cap de la route entre les points i et i + 1, sans cassure d'un segment à l'autre (sinon la voiture du côté intérieur d'un virage faisait un petit pas en arrière à chaque point) */
function capRoute(P, i, t) { const A = P[i > 0 ? i - 1 : 0], B = P[i], C = P[i + 1], D = P[i + 2] || C, k = t < 0 ? 0 : t > 1 ? 1 : t, x0 = C[0] - A[0], z0 = C[1] - A[1], x1 = D[0] - B[0], z1 = D[1] - B[1], l0 = (1 - k) / (Math.hypot(x0, z0) || 1), l1 = k / (Math.hypot(x1, z1) || 1); return Math.atan2(x0 * l0 + x1 * l1, z0 * l0 + z1 * l1); }
function updateDecks(dt) {""")
# ponts
rep("c.u += (c.lane > 0 ? 1 : -1) * c.sp * 26 * dt / Lt; if (c.u > 1) {",
    "if (DROITE > 0) { const q = demiTour(c, c.u * Lt, Lt, Math.abs(c.lane), c.lane > 0 ? 1 : -1, c.sp * 26, dt); c.u = q[0] / Lt; if (q[1] * c.lane < 0) c.lane = -c.lane; } else c.u += (c.lane > 0 ? 1 : -1) * c.sp * 26 * dt / Lt; if (DROITE > 0) c.lv = c.lane * Math.cos(Math.PI * (c.dm || 0)); else if (c.u > 1) {")
rep("c.lv = c.lv == null ? c.lane : c.lv + (c.lane - c.lv) * Math.min(1, dt * 1.4); }",
    "if (DROITE < 0) c.lv = c.lv == null ? c.lane : c.lv + (c.lane - c.lv) * Math.min(1, dt * 1.4); }")
rep("c.yw += dy * Math.min(1, dt * 2.2); c.m.rotation.set(", "c.yw += dy * Math.min(1, dt * 2.2); if (DROITE > 0) c.yw = yt - Math.PI * (c.dm || 0); c.m.rotation.set(")
rep("y = a[2] + (b[2] - a[2]) * t, h = Math.atan2(b[0] - a[0], b[1] - a[1]), ox =", "y = a[2] + (b[2] - a[2]) * t, h = DROITE > 0 ? capRoute(S, i, t) : Math.atan2(b[0] - a[0], b[1] - a[1]), ox =")
rep("h = Math.atan2(B[0] - A[0], B[1] - A[1]), off = (q.type", "h = DROITE > 0 ? capRoute(P, i, t) : Math.atan2(B[0] - A[0], B[1] - A[1]), off = (q.type")
rep("o.lv = o.lane; o.yw = q.h; }", "o.lv = o.lane; o.yw = q.h; o.dm = 0; }")
# routes hors ville
a = s.index("/* V310.325 : demi-tour en 1,8 s */"); b = s.index("const dmt = c.dm > 0 ? c.dm * c.dm * (3 - 2 * c.dm) : 0;", a)
fin = b + len("const dmt = c.dm > 0 ? c.dm * c.dm * (3 - 2 * c.dm) : 0;")
assert fin - a < 420, fin - a
s = s[:a] + "if (DROITE > 0) { const j = Math.max(0, Math.min(n - 1, Math.floor(c.u))), q = demiTour(c, c.u * 4, n * 4, c.Q.w / 4, c.dir, c.sp, dt, 4 / Math.max(1.5, Math.hypot(P[j + 1][0] - P[j][0], P[j + 1][1] - P[j][1]))); c.u = q[0] / 4; c.dir = q[1]; } else { c.u += c.dir * c.sp * dt / 4; if (c.u > n) { c.u = n; c.dir = -1; } if (c.u < 0) { c.u = 0; c.dir = 1; } } const dmt = c.dm || 0;" + s[fin:]
rep("const i = Math.min(n - 1, Math.floor(c.u)), t = c.u - i, [ax, az] = P[i]", "const i = Math.max(0, Math.min(n - 1, Math.floor(c.u))), t = c.u - i, [ax, az] = P[i]")
rep("side = (c.Q.w / 4) * c.dir * DROITE * (1 - 2 * dmt), x = ax + tx * t - tz / tl * side, z = az + tz * t + tx / tl * side;",
    "side = (c.Q.w / 4) * c.dir * DROITE * Math.cos(Math.PI * dmt), cap = DROITE > 0 ? capRoute(P, i, t) : Math.atan2(tx, tz), x = ax + tx * t - Math.cos(cap) * side, z = az + tz * t + Math.sin(cap) * side;")
rep("Math.atan2(tx, tz) + (c.dir < 0 ? Math.PI : 0) - Math.PI * dmt, 0", "cap + (c.dir < 0 ? Math.PI : 0) - Math.PI * dmt, 0")

open(f, "w", encoding="utf-8").write(s)
print("recul posé")
