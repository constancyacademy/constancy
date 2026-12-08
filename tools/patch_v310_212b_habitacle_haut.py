# V310.212b · t07 : en vue conducteur sur écran large, l'habitacle remonte de 12 cm (volant, combiné et GPS bien visibles au lieu d'être coupés en bas de l'écran)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "cockpit.position.set(0, land ? 0.1 : 0, land ? 0.06 : 0)"
assert s.count(a) == 1
s = s.replace(a, "cockpit.position.set(0, land ? 0.22 : 0.04, land ? 0.1 : 0.02) /* V310.212b */")
open(p, "w", encoding="utf-8").write(s); print("212b ok")
