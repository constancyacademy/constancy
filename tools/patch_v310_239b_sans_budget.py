# V310.239b (Thomas, 9/12 10h15 : « on roule sur l'eau », montagnes de l'Arizona et Mont Constancy invisibles, palmiers qui apparaissent au fur et à mesure)
# · cause : le budget de dessin (215c) cachait tout objet dont le CENTRE était à plus de 60 m (petits) ou 350 m (grands) sur téléphone : routes géantes (on voyait la mer dessous), corps des mesas, Mont Constancy, palmiers
# · Thomas : « le réalisme passe avant » · budget coupé partout · reste seulement le tri par le brouillard (distCull), qui n'enlève que ce qui est déjà invisible
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.239b" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('BUD.ds = BUD.s * BUD.s; BUD.dl = BUD.l * BUD.l; BUD.on = !(BUD.s >= 160 && BUD.l >= 1e5) || t < 120;', 'BUD.ds = BUD.s * BUD.s; BUD.dl = BUD.l * BUD.l; BUD.on = false; /* V310.239b : budget de dessin coupé (routes, montagnes et palmiers ne disparaissent plus) */')
open(f, "w", encoding="utf-8").write(s); print("V310.239b appliqué", f)
