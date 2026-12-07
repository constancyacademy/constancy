#!/usr/bin/env python3
"""V310.208a · TÉLÉPHONE LISIBLE SUR ORDINATEUR (bug 12 du gameplay de Thomas, 7/12 16h49 : « téléphone trop petit, textes illisibles »)
Sur un grand écran à la souris, le téléphone du jeu (340 px de large) est agrandi par le navigateur (scale), sans toucher à sa mise en page :
×1,05 dès 800 px de haut, ×1,15 dès 900 px, ×1,3 dès 1 000 px, ×1,5 dès 1 250 px. Il tient toujours dans l'écran (86 % de la hauteur au plus).
Téléphones et tablettes : inchangé. Usage : python3 tools/patch_v310_208a_telephone_pc.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
s = p.read_text(encoding="utf-8")
def rep(old, new, n=1):
    global s
    c = s.count(old); assert c == n, (c, old[:80]); s = s.replace(old, new)
rep('rotateY(-7deg);transform-style:preserve-3d;animation:phoneIn', 'rotateY(-7deg) scale(var(--phs,1));transform-style:preserve-3d;animation:phoneIn')
rep('to{opacity:1;transform:perspective(1300px) rotateX(5deg) rotateY(-7deg)}}@media (prefers-reduced-motion:reduce){.phone{animation:none}}',
    'to{opacity:1;transform:perspective(1300px) rotateX(5deg) rotateY(-7deg) scale(var(--phs,1))}}@media (prefers-reduced-motion:reduce){.phone{animation:none}}'
    '@media (pointer:fine) and (min-height:800px) and (min-width:900px){.phone{--phs:1.05}}@media (pointer:fine) and (min-height:900px) and (min-width:1000px){.phone{--phs:1.15}}@media (pointer:fine) and (min-height:1000px) and (min-width:1100px){.phone{--phs:1.3}}@media (pointer:fine) and (min-height:1250px) and (min-width:1400px){.phone{--phs:1.5}}')
p.write_text(s, encoding="utf-8")
print("OK V310.208a")
