# V310.179 · DATA · SAVOIR CE QUI SE PASSE APRÈS LE MESSAGE DE THOMAS (file de l'expert jeu du 3/12 17h30, tâche 3)
# Entre « Après le message » (6,6) et « Coupé néon » (7), trois étapes envoyées au même endroit que les autres (une fois chacune) :
# carte [6.7 « Après la carte »] (carte « Make it yours » fermée : look choisi, « Later » ou ignorée), mission2 [6.8 « 2e livraison »], mission3 [6.9 « 3e livraison »].
# Rien ne change à l'image.
import sys
src = sys.argv[1]; s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
rep('msgfin: [6.6, "Après le message"] /* V310.168 (expert) */, coupe:', 'msgfin: [6.6, "Après le message"] /* V310.168 (expert) */, carte: [6.7, "Après la carte"], mission2: [6.8, "2e livraison"], mission3: [6.9, "3e livraison"] /* V310.179 (expert) */, coupe:')
rep('[/^prologue-fin$/, "msgfin"] /* V310.168 */,', '[/^prologue-fin$/, "msgfin"] /* V310.168 */, [/^portail-avatar-(choisi|plus-tard|ignore)$/, "carte"], [/^livraison-2$/, "mission2"], [/^livraison-3$/, "mission3"] /* V310.179 */,')
rep('P.deliveries++; P.counts.livraison = (P.counts.livraison || 0) + 1;', 'P.deliveries++; P.counts.livraison = (P.counts.livraison || 0) + 1; if (P.deliveries === 2 || P.deliveries === 3) stat("livraison-" + P.deliveries); /* V310.179 */', 3)
open(src, "w", encoding="utf-8").write(s); print("OK V310.179 étapes carte, 2e et 3e livraison")
