# V310.307.1 (Thomas 19.12 21h28) : pas de neige au sol (ville blanche SNOW de la 275) tant que le 60 i/s pur n'est pas mesuré partout · la neige qui tombe reste · ?neige=1 pour la tester
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = 'const d = typeof xmasDay === "function" ? xmasDay() : 0, on = d >= 22 && d <= 37, inside = !!G.inside;'
assert s.count(a) == 1
s = s.replace(a, 'const d = typeof xmasDay === "function" ? xmasDay() : 0, on = SNOW.ok && d >= 20 && d <= 37, inside = !!G.inside; /* V310.307.1 : bloquée tant que le 60 i/s pur n\'est pas mesuré */')
b = 'const SNOW = { u: { value: 0 }, k: 0, foot: null, day: -1 };'
assert s.count(b) == 1
s = s.replace(b, 'const SNOW = { u: { value: 0 }, k: 0, foot: null, day: -1, ok: /[?&]neige=1/.test(location.search) }; /* V310.307.1 : ok = feu vert 60 i/s (Thomas), seulement ?neige=1 pour l\'instant */')
# GAME_V : seulement si présent (copies de test)
s = s.replace('const GAME_V = "310.307";', 'const GAME_V = "310.307.1";')
open(p, "w", encoding="utf-8").write(s); print("ok")
