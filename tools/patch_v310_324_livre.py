#!/usr/bin/env python3
"""V310.324 · Téléphone vertical : « Delivered » recouvrait la distance (« 90 m ») et la barre du but (• Testeur, 23.12.2026)
La colonne des messages se plaçait sous la distance 4 fois par seconde seulement. Elle se place maintenant dès qu'un message ou la distance apparaît ou change de hauteur.
Témoin : ?livre=0. Usage : python3 tools/patch_v310_324_livre.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "MSGL.place" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep('setInterval(() => { try { if (innerWidth > innerHeight || !(document.querySelector(".chestt")', 'const place_ = () => { try { if (innerWidth > innerHeight || !(document.querySelector(".chestt")')
rep('document.documentElement.style.setProperty("--mlt", b + "px"); } } catch (e) {} }, 250);', '''document.documentElement.style.setProperty("--mlt", b + "px"); } } catch (e) {} }; setInterval(place_, 250);
  if (!/[?&]livre=0/.test(location.search)) { MSGL.place = place_; new MutationObserver(place_).observe(h, { attributes: true, attributeFilter: ["class"] }); } /* V310.324 */''')
rep('} const vis = !document.querySelector("#notes .note-bar.on");', 'if (MSGL.place) MSGL.place(); } const vis = !document.querySelector("#notes .note-bar.on");')
open(f, "w", encoding="utf-8").write(s)
print("posé")
