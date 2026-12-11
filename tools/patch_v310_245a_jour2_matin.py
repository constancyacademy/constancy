# V310.245a · THOMAS (MODIFICATION, en gras, 10/12) : « On doit pas passer au jour 2 à 21 h. Il faut pas qu'on passe de la nuit au jour : il faut qu'il y ait une levée du soleil. »
# Cause : depuis la 139, chaque ouverture du jeu mettait la nuit (creatorSetHour(21)) · au Jour 2 et après, ça avançait la journée de 13 h d'un coup (8 h → 21 h).
# Correctif : la nuit à l'ouverture reste pour le Jour 1 seulement (la nuit d'arrivée, de 21 h à 8 h) · à partir du Jour 2 on reprend à l'heure de la partie,
# et une journée qui commence (avant 9 h) commence par le lever du soleil (5 h 24 → 8 h en 75 s, comme à la fin d'un bilan de nuit). Même endroit, même météo.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('G.nightGo = 1; const h = hourNow(); if (h > 6 && h < 20.5) { creatorSetHour(21); G.dawn = 0; stat("depart-nuit"); } }',
    'G.nightGo = 1; const h = hourNow(); if (P.day === 1) { if (h > 6 && h < 20.5) { creatorSetHour(21); G.dawn = 0; stat("depart-nuit"); } } else if (h >= 7.9 && h < 9 && !(G.dawn > 0)) { G.dawn = 2.6; stat("depart-lever-soleil"); } } /* V310.245a : la nuit à l\'ouverture seulement au Jour 1 · Jour 2 et après : l\'heure de la partie, lever du soleil si la journée commence */')
open(p, "w", encoding="utf-8").write(s); print("245a ok")
