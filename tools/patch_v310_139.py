# V310.139 · Thomas 28/11 15h51-15h57
# 1. « le jeu doit démarrer la nuit, toujours, comme sur constancy.fr… sur Crazy Game ou les autres plateformes » : à chaque ouverture du jeu (1re entrée en jeu de la page),
#    s'il fait jour, l'horloge passe à 21 h (hors rêve). Nouveau joueur : déjà 21 h (jour 1 de nuit).
# 2. « à peine on a notre perso du début… on ressemble déjà à un bodybuilder dopé… on est censé démarrer obèse » : la transformation ne suit plus le niveau (qui monte
#    en quelques livraisons) mais le temps de jeu ET les jours : 12 silhouettes réparties sur ~5 jours de 25-30 min (une seule journée ne dépasse pas la moitié du chemin).
import os, re
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('function startPlay() {\n', 'function startPlay() {\n  /* V310.139 · départ de nuit à chaque ouverture, partout */ try { if (!G.nightGo && P && !P.dream && !(typeof DREAM !== "undefined" && DREAM.on)) { G.nightGo = 1; const h = hourNow(); if (h > 6 && h < 20.5) { creatorSetHour(21); G.dawn = 0; stat("depart-nuit"); } } } catch (e) { console.warn("nuit", e); }\n')
rep('function glowK() { if (P && P.glowOverride != null) return P.glowOverride; if (!P) return 0; const l = playerLevel().lvl, se = P.sessions || 0; return clamp((l - 1) / 11 + Math.min(se, 1) * 0.12 + se * 0.02, 0, 1); }',
    'function glowK() { if (P && P.glowOverride != null) return P.glowOverride; if (!P) return 0; /* V310.139 : temps de jeu (60 %) + jours (40 %), 12 silhouettes, ~5 jours de 25-30 min · avant : le niveau, qui montait en quelques livraisons */ const mins = (P.playS || 0) / 60, days = Math.max(0, (P.day || 1) - 1); const t = Math.min(mins / 140, 1) * 0.6 + Math.min(days / 5, 1) * 0.4; return Math.round(clamp(t, 0, 1) * 11) / 11; }')
open(p, "w", encoding="utf-8").write(s)
w = os.path.join(R, "sw.js"); ws = open(w, encoding="utf-8").read(); ws2 = re.sub(r"const V = 'constancy-\d+';", "const V = 'constancy-202611281710';", ws, count=1); assert ws2 != ws; open(w, "w", encoding="utf-8").write(ws2)
print("OK", n, "remplacements")
