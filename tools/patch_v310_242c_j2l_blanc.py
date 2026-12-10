# V310.242c · Carte de la coupé : la ligne « Demain : 15 000 $ + ton premier scooter » (et « Tomorrow… ») n'est plus jaune (règle de marque, remarque de l'Expert jeu du 10/12) · blanc cassé, comme le cadeau de la 241
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = 'text-transform:none;color:#ffd27a;text-shadow:0 1px 4px rgba(0,0,0,.7);pointer-events:none}.j2l.on{display:block}'
assert s.count(a) == 1; s = s.replace(a, a.replace('#ffd27a', '#f4f1ea'))
open(p, "w", encoding="utf-8").write(s); print("242c ok")
