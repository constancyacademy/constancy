# V310.195 · SABLE SUREXPOSÉ LA NUIT (Thomas 5/12 19h02, capture CrazyGames : « trop éclairé… typiquement quand on est sur le sable, sur la plage »)
# Cause (tests/plage_nuit.js) : le sable de la plage est blanc (Lambert, texture claire) : la lumière de nuit le rend rose uni sans détail, et le halo rose
# qui suit le perso (et la voiture) le brûle en blanc · 1) le sable s'assombrit avec la nuit (jusqu'à 37-45 %, teinte froide) · 2) sur le sable, le halo passe à 35 %
import sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('sand.rotation.x = -Math.PI / 2; sand.position.y = -0.05; scene.add(sand);', 'sand.rotation.x = -Math.PI / 2; sand.position.y = -0.05; scene.add(sand); AURA.sandM = sand.material; /* V310.195 : assombri la nuit (updateAura) */')
rep('  { const q = 1 - Math.exp(-Math.min(0.1, dt || 0.016) * 2.2); /* V310.193',
    '  { /* V310.195 : sable de nuit et halo sur le sable */ const sm = AURA.sandM; if (sm) sm.color.setRGB(1 - 0.52 * nightK, 1 - 0.5 * nightK, 1 - 0.45 * nightK); if (o && AURA.light.intensity > 0 && surfAt(o.x, o.z) === "sable") AURA.light.intensity *= 0.35; }\n  { const q = 1 - Math.exp(-Math.min(0.1, dt || 0.016) * 2.2); /* V310.193')
open(P, 'w', encoding='utf-8').write(s); print('V310.195a appliqué')
