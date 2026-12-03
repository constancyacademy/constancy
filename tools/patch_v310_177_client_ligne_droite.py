# V310.177 · expert jeu (3/12 17h30) : sur les 30 premières arrivées CrazyGames de V310.171, 13 des 20 joueurs en jeu ROULENT (« En jeu · a bougé ») mais n'arrivent jamais à 30 m du client, 0 reste « près du client » sans livrer, 2 seulement ne touchent jamais les commandes.
# Le 1er client était un carrefour à 60-90 m dans un cône de 110° devant la voiture : souvent en biais, il fallait tourner. Et le rapprochement du client n'arrivait qu'à 60 s, alors que la médiane de jeu est 1 min.
# Correctif (plateformes seulement) : 1) Le 1er client est d'abord cherché DANS L'AXE de la voiture (écart latéral 6 m au plus, 50-110 m) : Le joueur n'a qu'à avancer tout droit. Sinon l'ancien tirage.
# 2) Le client se rapproche (devant, dans l'axe si possible) dès 25 s sans progrès au lieu de 60 s. Stat r3-client-axe.
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('function j1Front(c, dMin, dMax) {', 'function j1Front(c, dMin, dMax, lat) { /* V310.177 (expert) : lat = écart latéral maximal (dans l\'axe de la voiture) */')
rep('if ((dx * fx + dz * fz) / d < 0.57) continue;', 'if ((dx * fx + dz * fz) / d < 0.57) continue; if (lat && Math.abs(dx * fz - dz * fx) > lat) continue;')
rep('const pres = PORTAL && !CREATOR && (j1Front(c, 60, 90) || j1Front(c, 50, 120));',
    'const axe = PORTAL && !CREATOR && !G.onFoot && (j1Front(c, 50, 110, 6) || j1Front(c, 40, 140, 6)); if (axe) stat("r3-client-axe"); const pres = axe || (PORTAL && !CREATOR && (j1Front(c, 60, 90) || j1Front(c, 50, 120))); /* V310.177 (expert) : d\'abord tout droit devant */')
rep('if (el > 60 && dd > M.d0 * 0.6) why = 60;', 'if (el > (PORTAL && !CREATOR ? 25 : 60) && dd > M.d0 * 0.6) why = 60; /* V310.177 (expert) : 25 s sur les plateformes */')
rep('if (!(j1Front(c, 35, 100) || j1Front(c, 35, 160))) {', 'if (!(j1Front(c, 35, 100, 6) || j1Front(c, 35, 100) || j1Front(c, 35, 160))) {')
s, k = re.subn(r'const GAME_V = "310\.\d+";', 'const GAME_V = "310.177";', s); assert k == 1, 'GAME_V'
open(p, "w", encoding="utf-8").write(s); print("OK client dans l'axe", p)
