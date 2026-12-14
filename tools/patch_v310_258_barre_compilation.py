# V310.258 · Chargement « bloqué à 94 % » sur iPhone (file de l'Expert n°3)
# Mesure (tests/progtime.js, ×6) : 92 programmes de dessin compilés avant la 1re image · 67 dans compileSliced (barre 92 → 94 %, soit 2 points pour la plus longue étape sur iPhone) et 25 dans warmPlay (0,1 point par programme) · essai « seulement à 400 m du départ » : 89 programmes restent nécessaires (3 de gagnés), abandonné (essai_v310_258_compile_pres_du_depart.py)
# Donc la barre ne bouge presque plus pendant la compilation · elle donne maintenant 38 % de la construction à la compilation et 7 points à la chauffe : elle avance tout le long, rien d'autre ne change
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
rep("const BWP = { f: 0, c: 0 };", "const BWP = { f: 0, c: 0 }; function bwBar(f) { f = f || 0; return f < 0.86 ? f / 0.86 * 0.62 : Math.min(1, 0.62 + (f - 0.86) / 0.14 * 0.38); } /* V310.258 : la compilation (0,86 → 1) a sa vraie place dans la barre */")
rep("Math.max(60 * (bwF > 0 ? 1 : Math.min(1, real)) + 37 * bwF + 2.9 * (window.__plWarmD ? 1 : window.__plWarmF || 0), 60 * fake)",
    "Math.max(60 * (bwF > 0 ? 1 : Math.min(1, real)) + 33 * bwBar(bwF) + 6.9 * (window.__plWarmD ? 1 : window.__plWarmF || 0), 60 * fake)")
rep("tgt = Math.min(99, 4 + 30 * real + 65 * bw);", "tgt = Math.min(99, 4 + 30 * real + 65 * bwBar(bw));")
assert s.count('GAME_V = "310.257"')==1; s=s.replace('GAME_V = "310.257"','GAME_V = "310.258"')
open(p,'w').write(s); print("ok")
