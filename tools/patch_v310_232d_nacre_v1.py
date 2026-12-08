# V310.232d (Thomas, 8/12 17h37, captures : « c'est quoi cette bagnole ») : la Constancy City redevient le modèle de la bande-annonce (m_car_nacre.json, avant la 217)
# · le modèle Tripo 511f7909 (décapotable bosselée) n'est plus chargé · ?nacre=v3 pour le revoir
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
a = 'const NACV1 = /[?&]nacre=v1\\b/.test(location.search)'
assert s.count(a) == 1
s = s.replace(a, 'const NACV1 = !/[?&]nacre=v3\\b/.test(location.search) /* V310.232d : la Constancy City de la bande-annonce par défaut */')
open(p, "w", encoding="utf-8").write(s); print("232d ok")
