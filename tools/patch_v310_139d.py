# V310.139 (suite) · Thomas 15h57 (itch.io) : « on ressemble déjà à un bodybuilder dopé… on est censé démarrer obèse »
# Silhouette du départ (fat = 1) réglée sur capture : gros ventre (+70 %), torse plus large et profond, hanches et jambes plus épaisses, bras moins « gonflés » (0,9).
# Elle s'affine pas à pas avec glowK (12 paliers, ~5 jours, V310.139).
import os
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('u.fatParts.forEach(m => { m.visible = fat > 0.02; m.scale.copy(m.userData.s0).multiplyScalar(0.55 + 0.45 * fat); });',
    'u.fatParts.forEach((m, i) => { m.visible = fat > 0.02; m.scale.copy(m.userData.s0).multiplyScalar(0.55 + (i ? 0.8 : 1.15) * fat); }); /* V310.139 : vrai ventre au départ */')
rep('+ fat * 0.16, chest', '+ fat * 0.04, chest')
rep('+ fat * 0.06, hip', '+ fat * 0.23, hip')
rep('0.95) + fat * 0.32;', '0.95) + fat * 0.5;')
rep('u.torso.scale.set(chest + fat * 0.34, 1, chest + fat * 0.4);', 'u.torso.scale.set(chest + fat * 0.37, 1, chest + fat * 0.67);')
rep('if (u.belly) u.belly.scale.set(1 + fat * 0.2, 1, 1 + fat * 0.3);', 'if (u.belly) u.belly.scale.set(1 + fat * 0.5, 1, 1 + fat * 0.8);')
open(p, "w", encoding="utf-8").write(s); print("OK", n, "remplacements")
