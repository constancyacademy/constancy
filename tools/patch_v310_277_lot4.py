# V310.277 · lot 4 · finition
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# 1) givre sur toutes les voitures : le pare-brise givré de Noël (vue intérieure) venait seulement avec le tableau de bord 3D · les voitures de luxe (tableau de bord en image) et la Constancy City / Givre (cockpit à part) l'ont aussi
rep('if (nacreFP) { nacreCockpitCam(dt); return; }', 'if (nacreFP) { try { if (cockpit) xmasCock(dt); } catch (e) {} /* V310.277 : givre aussi dans la Constancy City et la Givre */ nacreCockpitCam(dt); return; }')
rep('    if (cockpit) { const land = window.innerWidth > window.innerHeight;', '    if (cockpit && !cockpit.visible && !two && !(RIDES[G.ride.kind] && RIDES[G.ride.kind].boat)) { try { xmasCock(dt); } catch (e) {} } /* V310.277 : givre aussi avec le tableau de bord en image (voitures de luxe) */\n    if (cockpit) { const land = window.innerWidth > window.innerHeight;')
open(dst, "w", encoding="utf-8").write(s)
print("ok")

# 2) A10 (Thomas) : téléphone moins gros · 7 applis (6 sans l'invitation), il prend ~72 % de la hauteur au lieu de 86 %
s = open(dst, encoding="utf-8").read()
rep('width:min(340px,88vw,calc(86vh * 9 / 19.5));max-width:none;max-height:86vh;', 'width:min(300px,78vw,calc(72vh * 9 / 19.5));max-width:none;max-height:72vh;')
rep('.phone .wall .clk{position:static;right:auto;top:auto;font:300 62px/1.05 Inter', '.phone .wall .clk{position:static;right:auto;top:auto;font:300 52px/1.05 Inter')
rep('{.phone{--phs:1.05}}', '{.phone{--phs:1}}'); rep('{.phone{--phs:1.15}}', '{.phone{--phs:1.05}}'); rep('{.phone{--phs:1.3}}', '{.phone{--phs:1.15}}'); rep('{.phone{--phs:1.5}}', '{.phone{--phs:1.3}}')
open(dst, "w", encoding="utf-8").write(s)
print("ok A10")

# 3) liste C (Thomas) : « retour en ville » à tort près de l'aéroport · le bouton OVNI « Perdu loin de la ville ? » ne sort plus à l'aéroport ni sur son parvis (on y va exprès, à pied, pour prendre un avion)
s = open(dst, encoding="utf-8").read()
rep('const far = G.onFoot && !G.inside && !G.para && !G.ufoRide && Math.hypot(G.me.x, G.me.z) > HALF + 260 && !(UFO.st);',
    'const far = G.onFoot && !G.inside && !G.para && !G.ufoRide && Math.hypot(G.me.x, G.me.z) > HALF + 260 && !(UFO.st) && !(Math.abs(G.me.x) < AP.x1 + 120 && G.me.z > AP.zg - 160 && G.me.z < AP.z1 + 120); /* V310.278 : pas à l\'aéroport */')
open(dst, "w", encoding="utf-8").write(s)
print("ok ovni")
