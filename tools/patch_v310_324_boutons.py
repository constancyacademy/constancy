#!/usr/bin/env python3
"""V310.324 · Boutons au-dessus de la mini-carte (Thomas, 24.12.2026 à 16h16) : téléphone, photo et radio toujours centrés sur la carte, à pied (2) comme en voiture (3), sans trou, ordinateur et téléphone.
Seulement du CSS. Usage : python3 tools/patch_v310_324_boutons.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "V310.324 · rangée centrée" in s:
    print("déjà posé"); sys.exit(0)
a = ".tl .row{gap:12px!important}#minimap{width:100px!important;height:100px!important}}\n</style>"
assert s.count(a) == 1
s = s.replace(a, a[:-len("</style>")] + """/* V310.324 · rangée centrée sur la mini-carte : elle a la largeur de la carte et déborde autant des deux côtés */
.blrow{align-self:flex-start;box-sizing:border-box;width:clamp(120px,30vw,160px);justify-content:center!important}.blrow .menu-btn{flex:none}
@media (orientation:landscape) and (max-height:500px){.blrow{width:100px;gap:6px}.blrow .menu-btn{width:38px;height:38px;min-width:38px}.blrow .menu-btn svg{width:19px;height:19px}.bl{left:max(18px,env(safe-area-inset-left,0px))}}
@media (orientation:portrait) and (pointer:coarse){.blrow{width:100px}.blrow:has(#radioBtn:not(.hidden)){gap:8px!important}.bl{left:max(20px,env(safe-area-inset-left,0px))}}
</style>""")
open(f, "w", encoding="utf-8").write(s); print("posé")
