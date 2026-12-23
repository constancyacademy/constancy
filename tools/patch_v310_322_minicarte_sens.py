# V310.322 · La mini-carte tourne avec la vue (Thomas, 23.12.2026 à 15h58, essai sur son iPhone : « La map, attention, elle est à l'envers.
#   La map [en bas à gauche], à l'envers, donc il faut bien la mettre à l'endroit. »)
#   Avant : le nord toujours en haut. Au départ la voiture roule vers le sud : la flèche et le trajet descendaient pendant que le joueur avançait.
#   Maintenant : ce qui est devant le joueur à l'écran est en haut de la mini-carte, comme dans les grands jeux de ville. Le fond, le trajet et les
#   repères tournent, les lettres des repères restent droites, la pastille « N » fait le tour du cadran pour montrer le nord.
#   Inchangés : le plan de l'appartement, la grande carte et la carte 3D, la bascule 3D en roulant, la mini-carte dessinée dans le rendu (elle reçoit la même image).
#   Témoin : ?mmnord=1 (nord en haut, comme avant). Console : __MMH.on = false ou true, sans recharger.
# usage : python3 tools/patch_v310_322_minicarte_sens.py index.html   (après patch_v310_322_minicarte.py)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

rep('function drawMinimap() {\n',
    '/* V310.322 (Thomas, 23.12 15h58 : « la map en bas à gauche est à l\'envers, il faut la mettre à l\'endroit ») : la mini-carte tourne avec la vue, ce qui est devant le joueur est en haut · ?mmnord=1 : nord en haut, comme avant */\n'
    'const MMH = { on: !/[?&]mmnord=1/.test(location.search), a: 0, ok: false, v: new THREE.Vector3() }; window.__MMH = MMH;\n'
    'function mmHead() { if (!MMH.on) return 0; try { camera.getWorldDirection(MMH.v); const x = MMH.v.x, z = MMH.v.z; if (x * x + z * z > 0.04) { const t = Math.atan2(x, z) - Math.PI; if (!MMH.ok) { MMH.a = t; MMH.ok = true; } else { const d = t - MMH.a; MMH.a += Math.atan2(Math.sin(d), Math.cos(d)) * 0.5; } } } catch (e) {} return MMH.a; }\n'
    'function drawMinimap() {\n')
rep('  const W = mm.width, R = 130 * (1 + 0.45 * MMK.k), s = W / (R * 2), me = target(), cx = me.x, cz = me.z;\n'
    '  mctx.save(); mctx.clearRect(0, 0, W, W);\n'
    '  mctx.beginPath(); mctx.arc(W / 2, W / 2, W / 2, 0, Math.PI * 2); mctx.clip();\n'
    '  mctx.drawImage(mapBase, (cx - R + MO) * MS, (cz - R + MO) * MS, R * 2 * MS, R * 2 * MS, 0, 0, W, W);\n',
    '  const W = mm.width, R = 130 * (1 + 0.45 * MMK.k), s = W / (R * 2), me = target(), cx = me.x, cz = me.z, ro = mmHead(), cr = Math.cos(ro), sr = Math.sin(ro);\n'
    '  mctx.save(); mctx.clearRect(0, 0, W, W);\n'
    '  mctx.beginPath(); mctx.arc(W / 2, W / 2, W / 2, 0, Math.PI * 2); mctx.clip();\n'
    '  if (ro) { mctx.save(); mctx.translate(W / 2, W / 2); mctx.rotate(ro); mctx.translate(-W / 2, -W / 2); }\n'
    '  mctx.drawImage(mapBase, (cx - R + MO) * MS, (cz - R + MO) * MS, R * 2 * MS, R * 2 * MS, 0, 0, W, W);\n'
    '  if (ro) mctx.restore();\n')
rep('    let px = (x - cx) * s, pz = (z - cz) * s;\n    const dd = Math.hypot(px, pz), lim = W / 2 - 16, edge = dd > lim;',
    '    let px = (x - cx) * s, pz = (z - cz) * s; if (ro) { const q = px * cr - pz * sr; pz = px * sr + pz * cr; px = q; }\n    const dd = Math.hypot(px, pz), lim = W / 2 - 16, edge = dd > lim;')
rep('gp.pts.forEach(([x, z], i) => { const px = (x - cx) * s + W / 2, pz = (z - cz) * s + W / 2; i ? mctx.lineTo(px, pz) : mctx.moveTo(px, pz); });',
    'gp.pts.forEach(([x, z], i) => { const ux = (x - cx) * s, uz = (z - cz) * s, px = ux * cr - uz * sr + W / 2, pz = ux * sr + uz * cr + W / 2; i ? mctx.lineTo(px, pz) : mctx.moveTo(px, pz); });')
rep('mctx.translate(W / 2, W / 2); mctx.rotate(-me.h + Math.PI);', 'mctx.translate(W / 2, W / 2); mctx.rotate(-me.h + Math.PI + ro);')
rep('mctx.fillStyle = "#ff2d95"; mctx.beginPath(); mctx.arc(c, 15, 11, 0, 6.283); mctx.fill(); mctx.fillStyle = "#fff"; mctx.font = "800 13px Inter, sans-serif"; mctx.textAlign = "center"; mctx.textBaseline = "middle"; mctx.fillText("N", c, 16); }',
    'const nx = c + (c - 15) * sr, ny = c - (c - 15) * cr; mctx.fillStyle = "#ff2d95"; mctx.beginPath(); mctx.arc(nx, ny, 11, 0, 6.283); mctx.fill(); mctx.fillStyle = "#fff"; mctx.font = "800 13px Inter, sans-serif"; mctx.textAlign = "center"; mctx.textBaseline = "middle"; mctx.fillText("N", nx, ny + 1); }')
open(p, "w", encoding="utf-8").write(s)
print("ok, mini-carte dans le sens de la vue")
