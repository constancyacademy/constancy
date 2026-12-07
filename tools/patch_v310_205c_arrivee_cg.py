#!/usr/bin/env python3
"""V310.205c (expert jeu, 7/12 10h40) · À appliquer APRÈS tools/patch_v310_205a_id_survit.py (version du doc claude/constancy-correctif-id-survit-07-12.txt).
Ferme la « limite connue » de 205a : Sur CrazyGames, la 1re ligne « Accueil · 0 % » partait AVANT que SDK.data ait rendu la partie,
sous un identifiant provisoire → une fausse arrivée par joueur qui revient (arrivées gonflées, conversion et retour faussés).
Après : Sur cg, la 1re ligne attend SDK.data (1,5 s au plus, puis part comme avant). Au moment d'envoyer, si une partie est dans le
localStorage (rendue par la plateforme), c'est un joueur qui revient : Pas de ligne d'arrivée, l'identifiant de la partie remplace
le provisoire, et c'est plSend (jeu chargé) qui écrit sa ligne. Le départ pendant le chargement (pagehide) part toujours.
Usage : python3 tools/patch_v310_205c_arrivee_cg.py index.html
"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "V310.205a (expert) : identifiant repris de la partie" not in s:
    sys.exit("ARRÊT : appliquer d'abord tools/patch_v310_205a_id_survit.py")
R = [
 ('go=function(){try{fetch(U+"?action=pl&id="+id+',
  'go=function(){try{try{var sv2=JSON.parse(localStorage.getItem("constancy-beta-v1")||"null");if(sv2&&sv2.pid&&/^[a-z0-9]{6,14}$/.test(sv2.pid)){var t2="";try{t2=sessionStorage.getItem("cst-pl-tmp")||"";}catch(e){}if(id===t2){id=sv2.pid;localStorage.setItem("cst-pl-id",id);try{sessionStorage.removeItem("cst-pl-tmp");}catch(e){}}return;}}catch(e){}/* V310.205c (expert) : partie déjà là = joueur qui revient, pas d\'arrivée */fetch(U+"?action=pl&id="+id+'),
 ('}catch(e){}};go();addEventListener("pagehide",function(){if(window.__plPct==null)go();});',
  '}catch(e){}};if(q==="cg"){var w0=Date.now(),wt=setInterval(function(){if(window.__cgDataReady||window.__cgEarlyErr||Date.now()-w0>1500){clearInterval(wt);go();}},100);}else go();/* V310.205c (expert) : sur CrazyGames, la 1re ligne attend SDK.data (1,5 s au plus) */addEventListener("pagehide",function(){if(window.__plPct==null)go();});'),
]
for a, b in R:
    n = s.count(a)
    if n != 1:
        sys.exit("ARRÊT : morceau trouvé %d fois (attendu 1) : %s" % (n, a[:90]))
for a, b in R:
    s = s.replace(a, b)
open(f, "w", encoding="utf-8").write(s)
print("OK · V310.205c appliqué (%d remplacements)" % len(R))
