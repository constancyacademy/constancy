# V310.284 · lot 4 · chargement des zips (zip-quitte au chargement) : le chargement léger de Poki (< 8 Mo) s'applique à tous les portails en chargement léger (Y8, Newgrounds, Playgama, CrazyGames) et aux nouveaux joueurs du site
# Voitures du trafic en version 3, ambulance, camion de pompiers, hélico, bougainvilliers et stands de la fête foraine : téléchargés une fois en jeu (−3,2 Mo avant « Starting your engine »)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)
rep('const late_ = k => CG_LATER.test(k) || (PORTAL === "pk" && PK_LATER.test(k));', 'const late_ = k => CG_LATER.test(k) || PK_LATER.test(k); /* V310.284 : léger partout où CGL.on */')
rep('const pkStandLate = k => PORTAL === "pk" && CGL.on && PK_LATER.test(k);', 'const pkStandLate = k => CGL.on && PK_LATER.test(k); /* V310.284 */')
open(dst, "w", encoding="utf-8").write(s)
print("ok chargement")
