# V310.162 · les enclos ne se touchent plus (Thomas 2/12 16h14 : « l'enclos du T-rex et celui de l'eau se touchent »)
# Mesuré (tests/enclos_mesure.js) : clôture de l'enclos des T-rex (rayon 84 m) à 0,1 m de celle de la lagune et à 8 m du mur de la ZONE 0
# → clairière des T-rex resserrée et décalée vers le sud : [60, -2960, 80] → [60, -2978, 66] · écarts visés : 15 m et plus
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep("const JG_CLEAR = [[-260, -2860, 70], [60, -2960, 80], [330, -2780, 60], [-420, -2760, 55]];",
    "const JG_CLEAR = [[-260, -2860, 70], [60, -2978, 66] /* V310.162 : plus de clôture collée à la lagune ni à la ZONE 0 (avant : [60, -2960, 80]) */, [330, -2780, 60], [-420, -2760, 55]];")
open(p, 'w').write(s); print('OK enclos', p)
