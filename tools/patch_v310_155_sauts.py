# V310.155 · LES SAUTS FLUIDES EN VUE PREMIÈRE PERSONNE (idée de Thomas, sprint 2/12 : « Ça ne va toujours pas. » · tâche 11 de l'expert jeu)
# Avant : au décollage, le balancement de la course s'arrêtait d'un coup (petit saut de la caméra), la réception faisait un creux en sinus qui démarrait sec
# et seulement sur une réception « dure », les mains sautaient avec la hauteur brute du saut.
# Maintenant : balancement qui s'éteint et revient en douceur, réception par un ressort amorti (léger tassement proportionnel à la vitesse d'arrivée, remontée naturelle,
# un peu de regard vers le bas), mains qui suivent le saut avec un temps de retard (lissées), courbe du saut un peu moins brutale à la descente (19 → 16).
import os
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('if ((me.jy || 0) > 0) { me.vy -= (me.vy > 0 ? 12.5 : 19) * dt; me.jy += me.vy * dt; if (me.jy <= 0) { const hard = me.vy < -3; me.jy = 0; me.vy = 0; if (hard) { G.landT = 0.28; sfx.step && sfx.step(); } } }',
    'if ((me.jy || 0) > 0) { me.vy -= (me.vy > 0 ? 12.5 : 16) * dt; me.jy += me.vy * dt; if (me.jy <= 0) { const hard = me.vy < -3, vi = me.vy; me.jy = 0; me.vy = 0; G.fpLv = (G.fpLv || 0) + Math.max(-2.4, vi * 0.32); /* V310.155 : réception amortie en vue première personne */ if (hard) { G.landT = 0.28; sfx.step && sfx.step(); } } }')
rep('    const sv = Math.abs(me.v || 0), bobA = G.swimming || (me.jy || 0) > 0.01 ? 0 : Math.min(0.045, sv * 0.0045), land = G.landT > 0 ? Math.sin(Math.PI * (1 - G.landT / 0.28)) * 0.14 : 0;\n    G.fpBob = (G.fpBob || 0) + dt * (5 + sv * 0.55);\n    camera.position.set(me.x + fx * 0.15, base + (G.swimming ? 0.9 : 2.05) + (me.jy || 0) * 0.92 + Math.abs(Math.sin(G.fpBob)) * bobA - land, me.z + fz * 0.15);\n    { const lh = me.h + (G.lookYaw || 0); camera.lookAt(camera.position.x + Math.sin(lh) * 10, camera.position.y - 0.6 - (G.lookPitch || 0) * 9, camera.position.z + Math.cos(lh) * 10); }',
    '    const sv = Math.abs(me.v || 0), bobT = G.swimming || (me.jy || 0) > 0.01 ? 0 : Math.min(0.045, sv * 0.0045), ddt = Math.min(dt, 0.05);\n    G.fpBobA = (G.fpBobA || 0) + (bobT - (G.fpBobA || 0)) * Math.min(1, ddt * 9); const bobA = G.fpBobA; /* V310.155 : le balancement s\'éteint et revient en douceur au saut */\n    G.fpL = G.fpL || 0; G.fpLv = G.fpLv || 0; G.fpLv += (-160 * G.fpL - 15 * G.fpLv) * ddt; G.fpL += G.fpLv * ddt; if (Math.abs(G.fpL) < 1e-4 && Math.abs(G.fpLv) < 1e-3) { G.fpL = 0; G.fpLv = 0; } const land = -Math.max(-0.2, Math.min(0.06, G.fpL)); /* ressort amorti : tassement puis remontée naturelle */\n    G.fpBob = (G.fpBob || 0) + dt * (5 + sv * 0.55);\n    camera.position.set(me.x + fx * 0.15, base + (G.swimming ? 0.9 : 2.05) + (me.jy || 0) * 0.92 + Math.abs(Math.sin(G.fpBob)) * bobA - land, me.z + fz * 0.15);\n    { const lh = me.h + (G.lookYaw || 0); camera.lookAt(camera.position.x + Math.sin(lh) * 10, camera.position.y - 0.6 - (G.lookPitch || 0) * 9 - land * 2.2, camera.position.z + Math.cos(lh) * 10); }')
rep('const v = Math.abs(G.me.v || 0), U = FPH.userData, air = clamp((G.me.jy || 0) / 0.6, 0, 1),',
    'const v = Math.abs(G.me.v || 0), U = FPH.userData, airT = clamp((G.me.jy || 0) / 0.6, 0, 1); U.air = (U.air || 0) + (airT - (U.air || 0)) * Math.min(1, dt * (airT > (U.air || 0) ? 7 : 10)); const air = U.air, /* V310.155 : les mains suivent le saut avec un peu de retard */')
rep("- (G.landT > 0 ? Math.sin(Math.PI * (1 - G.landT / 0.28)) * 0.05 : 0), -0.27);",
    "+ Math.max(-0.08, Math.min(0.03, G.fpL || 0)) * 0.35, -0.27);")
rep("me.dj = false; me.vy = 5.5; me.jy = 0.02; G.landT = 0;", "me.dj = false; me.vy = 5.5; me.jy = 0.02; G.landT = 0; G.fpLv = (G.fpLv || 0) - 2.5; /* V310.155 : la caméra décolle en douceur (poussée des jambes) */")
open(p, "w", encoding="utf-8").write(s); print("OK", n)
