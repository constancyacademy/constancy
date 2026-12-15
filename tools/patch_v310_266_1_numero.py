# V310.266.1 · Numéro de version juste (Expert jeu 15/12 3h40 : GAME_V disait encore 310.264 dans 265 et 266) · rien d'autre
import sys, re
src, dst, v = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding="utf-8").read()
n = len(re.findall(r'GAME_V = "[^"]*"', s)); assert n == 1, n
s = re.sub(r'GAME_V = "[^"]*"', 'GAME_V = "%s"' % v, s)
open(dst, "w", encoding="utf-8").write(s); print("GAME_V", v)
