# V310.311 · ESSAI, pas validée (coordinateur 21.12 22h47, gain 1 proposé à Thomas) : la qualité automatique sur ordinateur réagit dès 58 i/s au lieu de 52
#   · même ordre de crans qu'avant (vue un peu moins loin d'abord, puis filtre, halo, définition), seulement sur les machines qui n'atteignent pas 58 i/s
#   · un cran retiré est gardé s'il ramène à 59 i/s (avant : +8 % exigés, impossible à 56 i/s avec l'écran bridé à 60) · sinon il revient et n'est plus essayé
#   · pas d'aller-retour : un cran remonté qui refait tomber sous 58 dans les 15 s redescend et devient le plafond (mécanisme V310.107 inchangé)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep(": 52) ? (PF.bad || 0) + 1 : 0;", ": 58) ? (PF.bad || 0) + 1 : 0;")
rep("if (fps < T0.f * 1.08) {", "if (fps < Math.min(T0.f * 1.08, 59)) {")
rep('const GAME_V = "310.310";', 'const GAME_V = "310.311";')
open(p, "w", encoding="utf-8").write(s); print("ok")
