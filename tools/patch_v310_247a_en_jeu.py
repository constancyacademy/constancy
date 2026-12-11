# V310.247a · LE JOUEUR QUI REVIENT (tâche 1 de l'Expert jeu, 11/12 04h15 · bug de ma 239a et de ma 243b)
# Au Jour 2 et après, l'entrée en jeu envoie « retour-jour-N » et pas « partie-lancee ».
#  · 243b : window.__zipIn n'était posé que sur « partie-lancee » → un joueur qui revient puis cache la page partait en faux « zip-quitte »
#  · 239a (GamePix) : gameStart() attendait « partie-lancee » dans __stats → jamais appelé pour un joueur qui revient
# Correctif : un seul drapeau « en jeu » (window.__zipIn) posé à l'entrée en jeu, quel que soit le jour, dans startPlay et dans stat() (partie-lancee ou retour-jour-N) ·
# GamePix lit ce drapeau (patch_gx : la condition « done » se lit maintenant sur __zipIn). Playgama, CrazyGames, GamePush et Poki suivaient déjà G.mode === "play".
# Usage : python3 patch_v310_247a_en_jeu.py index.html            (porte principale)
#         python3 patch_v310_247a_en_jeu.py sortie_gx.html --gx    (sortie de patch_gx_porte.py, en plus)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read(); gx = "--gx" in sys.argv
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
if not gx:
    rep('function stat(name) { try { if (name === "partie-lancee") window.__zipIn = 1;', 'function stat(name) { try { if (name === "partie-lancee" || /^retour-jour-/.test(name)) window.__zipIn = 1; /* V310.247a */')
    rep('  if (!DR && (!G.statDay || G.statDay !== P.day)) { G.statDay = P.day; stat(P.day === 1 ? "partie-lancee" : "retour-jour-" + Math.min(P.day, 30)); }',
        '  if (!DR) window.__zipIn = 1; /* V310.247a : en jeu, quel que soit le jour */\n  if (!DR && (!G.statDay || G.statDay !== P.day)) { G.statDay = P.day; stat(P.day === 1 ? "partie-lancee" : "retour-jour-" + Math.min(P.day, 30)); }')
else:
    rep('const done = (window.__stats || []).includes("partie-lancee"),', 'const done = !!window.__zipIn || (window.__stats || []).includes("partie-lancee"), /* V310.247a : aussi le joueur qui revient (Jour 2 et après) */')
open(p, "w", encoding="utf-8").write(s); print("247a ok" + (" (gx)" if gx else ""))
