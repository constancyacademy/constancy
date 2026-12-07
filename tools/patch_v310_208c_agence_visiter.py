#!/usr/bin/env python3
"""V310.208c · AGENCE : « Visiter » PARTOUT (bug 9 du gameplay de Thomas, 7/12 16h49 · Villa La Palme sans « Visiter », seulement « Y aller »)
Chaque logement à vendre a toujours « 🏠 Visiter » (visite guidée depuis le téléphone, ou l'appartement si on est devant) et, si on est loin, « 📍 Y aller » (GPS).
Usage : python3 tools/patch_v310_208c_agence_visiter.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html"); s = p.read_text(encoding="utf-8")
old = '''(!a.price ? "" : `<button class="pbtn" data-visit="${a.id}" data-near="${near ? 1 : 0}" type="button" style="display:inline-block;width:auto;padding:4px 10px;margin:4px 6px 0 0;font-size:12px">${near ? "🏠 Visiter" : "📍 Y aller"}</button>`)'''
new = '''(!a.price ? "" : `<button class="pbtn" data-visit="${a.id}" data-near="1" type="button" style="display:inline-block;width:auto;padding:4px 10px;margin:4px 6px 0 0;font-size:12px">🏠 Visiter</button>` + (near ? "" : `<button class="pbtn" data-visit="${a.id}" data-near="0" type="button" style="display:inline-block;width:auto;padding:4px 10px;margin:4px 6px 0 0;font-size:12px">📍 Y aller</button>`)) /* V310.208c : Visiter partout, Y aller en plus quand on est loin */'''
assert s.count(old) == 1; s = s.replace(old, new)
old2 = 'if (b.dataset.near === "1") { if (E) enterApt(E); else startVisit(a); return; }'
new2 = 'if (b.dataset.near === "1") { const pq = E ? E.door : a.at(), me = G.onFoot ? G.me : G.car, nr = pq && Math.hypot(me.x - pq.x, me.z - pq.z) < (a.id === "penthouse" ? 140 : 110); if (E && nr) enterApt(E); else startVisit(a); return; }'
assert s.count(old2) == 1; s = s.replace(old2, new2)
p.write_text(s, encoding="utf-8"); print("OK V310.208c")
