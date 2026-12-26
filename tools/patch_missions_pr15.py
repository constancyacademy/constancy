#!/usr/bin/env python3
# PR15 · La série sur la plaque (idée du • Producteur, levier 4a, lot LP validé) : « DAY 1 », « DAY 7 », « DAY 30 » sur chaque voiture du joueur.
#   Cousue dans la carrosserie : 0 dessin en plus. ?pr15=0 = sans plaque, comme avant.
# usage : python3 tools/patch_missions_pr15.py index.html
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("PR15", "const PLQ =", [
    ('function plateTex(txt) {', 'function plateTex(txt, bas) {'),
    ('g.font = "bold 34px Inter, Arial, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.shadowColor = "#ff2d95"; g.shadowBlur = 12; g.fillStyle = "#ffe8f4"; g.fillText(String(txt || "CONSTANCY").toUpperCase().slice(0, 10), 128, 30);',
     'g.font = (bas ? "bold 28px" : "bold 34px") + " Inter, Arial, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.shadowColor = "#ff2d95"; g.shadowBlur = 12; g.fillStyle = "#ffe8f4"; g.fillText(String(txt || "CONSTANCY").toUpperCase().slice(0, 10), 128, bas ? 22 : 30); if (bas) { g.font = "bold 13px Inter, Arial, sans-serif"; g.shadowBlur = 4; g.fillText(bas, 128, 43); } /* PR15 : la série en petit sous le pseudo */'),
    ('const tex = plateTex(pseudo()),', 'const tex = plateTex(pseudo(), PLQ.off ? "" : plqTxt()),'),
], js="pr15.js", tics="try { plqTick(dt); } catch (e) {}")
