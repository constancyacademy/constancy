# V310.168 (expert jeu, 3/12 10h) : deux étapes de plus dans « Dernière étape » des plateformes, pour savoir si les joueurs partent pendant le message de Thomas qui suit la 1re livraison
# Usage : python3 tools/patch_v310_168_etape_message.py index.html
import sys
src = sys.argv[1]; s = open(src, encoding="utf-8").read()
a = 'mission1: [6, "1re mission"], coupe: [7, "Coupé néon"]'
b = 'mission1: [6, "1re mission"], msg: [6.3, "Message de Thomas"], msgfin: [6.6, "Après le message"] /* V310.168 (expert) */, coupe: [7, "Coupé néon"]'
assert s.count(a) == 1, "PL_STEPS"; s = s.replace(a, b)
a = '[/^coupe-achetee$/, "coupe"]'
b = '[/^prologue-apres-mission$/, "msg"], [/^prologue-fin$/, "msgfin"] /* V310.168 */, [/^coupe-achetee$/, "coupe"]'
assert s.count(a) == 1, "FUNNEL"; s = s.replace(a, b)
a = 'function endPrologue() {\n  if (!CINE.on) return; CINE.on = false;'
b = 'function endPrologue() {\n  if (!CINE.on) return; if (CINE.bravo) stat("prologue-fin"); /* V310.168 */ CINE.on = false;'
assert s.count(a) == 1, "endPrologue"; s = s.replace(a, b)
open(src, "w", encoding="utf-8").write(s); print("OK V310.168 : étapes « Message de Thomas » et « Après le message »")
