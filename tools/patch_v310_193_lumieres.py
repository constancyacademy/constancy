# V310.193 · deux bugs visuels signalés par Thomas (5/12)
# 1) 15h19 : « des bugs de lumière où la voiture devient très flashy d'un coup, le personnage » · la lumière rose qui suit le joueur la nuit (aura) et les néons du coupé nacre
#    s'allumaient d'un coup (0 → plein) à chaque sortie d'un menu, d'un intérieur, d'une cinématique, en montant ou descendant de voiture · elles montent et descendent maintenant
#    en douceur (environ 1,5 s), aucun saut d'éclairage
# 2) 15h23, vidéo : sur la carte 3D vue de haut, des plaques bleu-vert clignotent sur le sol de la ville · la mer (repoussée à -0,34 m en altitude) et la dalle couleur bitume de la carte
#    (-0,30 m, V310.52) n'étaient qu'à 4 cm l'une de l'autre : vues de 300 à 1 500 m, la carte graphique ne savait plus laquelle est devant · sur la carte 3D, la mer descend à -1,6 m
import re, sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)
rep('  AURA.ring.visible = foot && k > 0.05 && !G.ufoRide;',
    '  { const q = 1 - Math.exp(-Math.min(0.1, dt || 0.016) * 2.2); /* V310.193 : jamais de saut de lumière (aura, néons du coupé nacre) */ const ta = AURA.light.intensity; AURA.li = AURA.li == null ? ta : AURA.li + (ta - AURA.li) * q; AURA.light.intensity = AURA.li; if (homeLight && AURA.hlOn) { const th = homeLight.intensity; AURA.hi = AURA.hi == null ? 0 : AURA.hi + (th - AURA.hi) * q; homeLight.intensity = AURA.hi; } else AURA.hi = 0; }\n  AURA.ring.visible = foot && k > 0.05 && !G.ufoRide;')
rep('sea.position.y = hiS ? -0.34 : -0.62 + Math.sin(now / 1000 * 0.6) * 0.1;',
    'sea.position.y = G.map3d ? -1.6 : hiS ? -0.34 : -0.62 + Math.sin(now / 1000 * 0.6) * 0.1; /* V310.193 : carte 3D, la mer bien sous la dalle de la carte (plus de plaques bleu-vert qui clignotent) */')
rep('const GAME_V = "310.192";', 'const GAME_V = "310.193";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612051600', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
print('V310.193 appliqué')
