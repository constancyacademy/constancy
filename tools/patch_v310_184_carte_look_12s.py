# Expert jeu (3/12 19h55, reporté sur main 9829e2e le 4/12) · TEMPS DE JEU ET CONVERSION CRAZYGAMES (priorité de Thomas du 3/12 19h31) : la carte « Make it yours » ne bloque plus le jeu 45 s.
# Constat : Après le message de Thomas, la carte s'ouvre et la mission suivante attend sa fermeture (j1Spec). Ignorée, elle restait 45 s : 45 s sans mission juste après la 1re livraison,
# là où 18 % des arrivées CrazyGames s'arrêtent (« Après le message »).
# Maintenant : Une barre rose fine se vide en 12 s. Pas touchée en 12 s : La carte se ferme seule (stat portail-avatar-ignore, comme avant), la mission suivante part.
# Touchée : Elle reste comme avant (45 s au plus). Rien d'autre ne change. V310.184 (après V310.183).
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = 'document.body.appendChild(d); setTimeout(() => { if (d.isConnected) { stat("portail-avatar-ignore"); d.remove(); } }, 45000); }'
b = ('document.body.appendChild(d); { const bar = document.createElement("div"); bar.id = "lookBar"; bar.style.cssText = "height:3px;margin:8px auto 0;width:100%;background:#ff2d95;border-radius:2px;transition:width 12s linear"; d.appendChild(bar); '
     'requestAnimationFrame(() => requestAnimationFrame(() => { bar.style.width = "0%"; })); d.addEventListener("pointerdown", () => { d.dataset.t = "1"; bar.style.transition = "none"; bar.style.opacity = "0"; }, { once: true }); } '
     'setTimeout(() => { if (d.isConnected && !d.dataset.t) { stat("portail-avatar-ignore"); d.style.transition = "opacity .4s"; d.style.opacity = "0"; setTimeout(() => d.remove(), 420); } }, 12000); /* expert 3/12 : 12 s au lieu de 45 s sans mission (temps de jeu CrazyGames) */ '
     'setTimeout(() => { if (d.isConnected) { stat("portail-avatar-ignore"); d.remove(); } }, 45000); }')
assert s.count(a) == 1, ("ancre carte du look", s.count(a))
s = s.replace(a, b)
s, k = re.subn(r'const GAME_V = "310\.\d+";', 'const GAME_V = "310.184";', s); assert k == 1, "GAME_V"
open(p, "w", encoding="utf-8").write(s); print("OK carte du look 12 s", p)
