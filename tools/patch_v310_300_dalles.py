# V310.300 · herbe « sur l'eau » : sur les zips des plateformes (CGL), les dalles de sol à plus de 900 m se construisent après les modèles,
# dans l'ordre de la liste · l'herbe y poussait déjà (au-dessus de la mer visible dessous) · maintenant : dalle la plus proche du joueur d'abord,
# et pas d'herbe sur une dalle pas encore construite (elle repousse dès que la dalle est là)
import sys
f = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(f, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

rep("""const contTile = (X, Zt, TS, SEG) => { if (CGL.on && Math.hypot(Math.max(0, Math.abs(X + TS / 2) - TS / 2), Math.max(0, Math.abs(Zt + TS / 2) - TS / 2)) > 900) CGL.tiles.push([X, Zt, TS, SEG]);""",
"""const contTile = (X, Zt, TS, SEG) => { if (CGL.on && Math.hypot(Math.max(0, Math.abs(X + TS / 2) - TS / 2), Math.max(0, Math.abs(Zt + TS / 2) - TS / 2)) > 900) { CGL.tiles.push([X, Zt, TS, SEG]); CONT_PEND.add(contKey(X + TS / 2, Zt + TS / 2)); }""")

rep("""function contTile0(X, Zt, TS, SEG) {""",
"""/* V310.300 : dalles de sol pas encore construites (zips des plateformes) · grille de 480 m calée sur X -2160, Z -3840 */
const CONT_PEND = new Set(); function contKey(x, z) { return Math.floor((x + 2160) / 480) * 1000 + Math.floor((z + 3840) / 480); }
function contPend(x, z) { return CONT_PEND.size > 0 && CONT_PEND.has(contKey(x, z)); }
function contTile0(X, Zt, TS, SEG) {""")

rep("""const tl = () => { const t = CGL.tiles.shift(); if (!t) {""",
"""const tl = () => { let bi = 0; try { const o = target(); if (o) { let bd = 1e18; CGL.tiles.forEach((q, i) => { const d = (q[0] + q[2] / 2 - o.x) ** 2 + (q[1] + q[2] / 2 - o.z) ** 2; if (d < bd) { bd = d; bi = i; } }); } } catch (e) {} const t = CGL.tiles.splice(bi, 1)[0]; /* V310.300 : la dalle la plus proche du joueur d'abord */ if (t) { CONT_PEND.delete(contKey(t[0] + t[2] / 2, t[1] + t[2] / 2)); setTimeout(() => { GRS.cx = 1e9; GFIELD.cx = 1e9; GFIELD.cool = 0; }, 0); } if (!t) {""")

rep("""const gk = gfKind(GFIELD.cN, i * 262144 + j, x, z), k = gk[0]; if (!k) continue;""",
"""const gk = gfKind(GFIELD.cN, i * 262144 + j, x, z), k = gk[0]; if (!k || contPend(x, z)) continue;""")

rep("""const R = regAt(x, z); if (!R) continue; const h = typeof landH""",
"""const R = regAt(x, z); if (!R || contPend(x, z)) continue; const h = typeof landH""")

open(f, 'w', encoding='utf8').write(s); print('ok')
