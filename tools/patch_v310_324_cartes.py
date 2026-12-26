#!/usr/bin/env python3
"""V310.324 · Une carte à la fois pendant les missions (retours du • Testeur du 24.12.2026 sur d5e6e89)
1. L'écran « Objectif principal atteint » attend que la médaille de la mission soit partie.
2. La carte « Ton coffre t'attend » ne s'ouvre plus pendant une mission, une revanche ou devant la porte du Dino Resort, et se retire si une mission commence.
3. La carte « Demain » ne s'ouvre plus pendant une mission.
4. En vertical, la médaille passe sous la distance du dépôt.
Après patch_v310_324_porte.py et les lots de missions. Usage : python3 tools/patch_v310_324_cartes.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "carteHold" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep('function checkGoal() {\n  if (!P.goal || P.goal.done) return;', 'function checkGoal() {\n  if (!P.goal || P.goal.done || MIS.end) return; /* V310.324 : la médaille d\'abord, l\'écran du palier ensuite */')
rep('function chestToast() { if (!chestDue()', '/* V310.324 : une mission en cours, sa revanche ou la porte du Dino Resort passent avant les cartes du coffre et de « Demain » */\nfunction carteHold() { return actOn() || misHold() || !!RES_GATE.key; }\nfunction chestToast() { if (carteHold()) { const b = document.getElementById("chestGo"), c = b && !P.chestOpen && b.closest(".chestt"); if (c) { c.classList.remove("in"); setTimeout(() => c.remove(), 700); G.chestTT = 0; } return; } if (!chestDue()')
rep('const busy = G.mode !== "play" || !G.started || (typeof CINE !== "undefined" && CINE.on) || G.msgOn || G.lookWait ||', 'const busy = G.mode !== "play" || !G.started || carteHold() || (typeof CINE !== "undefined" && CINE.on) || G.msgOn || G.lookWait ||')
rep('#misEnd.on{opacity:1;transform:translate(-50%,-50%) scale(1)}', '#misEnd.on{opacity:1;transform:translate(-50%,-50%) scale(1)}@media (orientation:portrait){#misEnd{top:40%}}')
open(f, "w", encoding="utf-8").write(s)
print("posé")
