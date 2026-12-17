# V310.281 · lot 2 c « sensation de conduite » : le champ de vision s'ouvre plus tôt et un peu plus avec la vitesse (dès 36 km/h, jusqu'à +8° vers 160 km/h, avant +5° à partir de 43 km/h) · commandes inchangées
# Usage : python3 tools/patch_v310_281_vitesse.py entree.html sortie.html
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

rep('!G.fpv ? clamp((Math.abs(G.car.v) - 12) / 40, 0, 1) * 5 : 0);', '!G.fpv ? Math.pow(clamp((Math.abs(G.car.v) - 10) / 35, 0, 1), 1.3) * 8 : 0); /* V310.281 : sensation de vitesse */')
open(dst, "w", encoding="utf-8").write(s)
print("ok vitesse")
