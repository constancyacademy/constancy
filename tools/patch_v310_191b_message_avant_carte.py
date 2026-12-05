# V310.191 (suite) · le message de Thomas après la 1re livraison passait parfois APRÈS la carte « Make it yours » et après la livraison suivante (course entre trois minuteries lancées
# en même temps à la 1re livraison : message à 1,2 s, livraison suivante à 1,2 s, carte dès 2 instants libres) · vu dans 3 recettes sur 6 (pub Playgama et GamePix décalées de plusieurs minutes)
# → tant que le message est en attente (20 s au plus), ni la livraison suivante ni la carte ne partent · ordre garanti : livraison 1 → message de Thomas → carte → livraison suivante
import re, sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)
rep('function proloAfterM1() { if (PROLO_OFF || !P || P.prologue || P.proloM1 || CREATOR || /noprologue/.test(location.search)) return; P.proloM1 = 1; saveNow();',
    'function proloAfterM1() { if (PROLO_OFF || !P || P.prologue || P.proloM1 || CREATOR || /noprologue/.test(location.search)) return; P.proloM1 = 1; saveNow(); G.proloWait = performance.now(); /* V310.191 : le message passe avant tout le reste */')
rep('stat("prologue-apres-mission");', 'stat("prologue-apres-mission"); G.proloWait = 0;')
rep('function j1Tick() { if (!G.j1Arm || G.mode !== "play" || G.mission || G.inside || CINE.on',
    'function j1Tick() { if (G.proloWait && performance.now() - G.proloWait < 20000) return; /* V310.191 */ if (!G.j1Arm || G.mode !== "play" || G.mission || G.inside || CINE.on')
rep('const busy = CINE.on || G.mode !== "play" || G.inside || G.entering || document.getElementById("guide") || document.getElementById("lookCard");',
    'const busy = CINE.on || (G.proloWait && performance.now() - G.proloWait < 20000) || G.mode !== "play" || G.inside || G.entering || document.getElementById("guide") || document.getElementById("lookCard");')
open(P, 'w', encoding='utf-8').write(s)
print('V310.191 · message de Thomas avant la carte et la livraison suivante')
