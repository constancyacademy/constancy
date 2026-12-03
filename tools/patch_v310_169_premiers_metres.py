# V310.169 (expert jeu, 3/12 13h30) : deux étapes de plus entre « En jeu » et « 1re mission » sur les plateformes, pour savoir POURQUOI 52 % des joueurs CrazyGames partent en jeu sans livrer (client à 80 m sans effet sur les 61 premières arrivées de V310.166)
# « En jeu · a bougé » = le joueur a roulé ou marché au moins une fois pendant la 1re livraison · « En jeu · près du client » = il est arrivé à moins de 30 m du client
# Usage : python3 tools/patch_v310_169_premiers_metres.py index.html (compatible avec V310.168, avant ou après)
import sys
src = sys.argv[1]; s = open(src, encoding="utf-8").read()
a = 'enjeu: [5, "En jeu"], mission1: [6, "1re mission"]'
b = 'enjeu: [5, "En jeu"], roule: [5.3, "En jeu · a bougé"], pres: [5.6, "En jeu · près du client"] /* V310.169 (expert) */, mission1: [6, "1re mission"]'
assert s.count(a) == 1, "PL_STEPS"; s = s.replace(a, b)
a = '[/^partie-lancee$/, "enjeu"], [/^livraison-1$/, "mission1"]'
b = '[/^partie-lancee$/, "enjeu"], [/^r3-roule$/, "roule"], [/^r3-pres-client$/, "pres"] /* V310.169 */, [/^livraison-1$/, "mission1"]'
assert s.count(a) == 1, "FUNNEL"; s = s.replace(a, b)
a = 'if (!still || !R3A.i0) R3A.i0 = nw; R3A.idle = (nw - R3A.i0) / 1000; /* temps réel */'
b = a + ' if (!still && !R3A.mv) { R3A.mv = 1; try { stat("r3-roule"); } catch (e) {} } if (dd < 30 && !R3A.pres) { R3A.pres = 1; try { stat("r3-pres-client"); } catch (e) {} } /* V310.169 (expert) : 1er mouvement et arrivée près du client, une fois */'
assert s.count(a) == 1, "updateR3Guide"; s = s.replace(a, b)
open(src, "w", encoding="utf-8").write(s); print("OK V310.169 : étapes « En jeu · a bougé » et « En jeu · près du client »")
