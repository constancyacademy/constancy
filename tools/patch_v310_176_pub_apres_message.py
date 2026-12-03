# V310.176 (ex-V310.173 de l'expert, renuméroté le 3/12 17h30) · la pub Playgama de la 1re livraison partait 2 s après la livraison, AVANT le message de Thomas, qui commençait sous la pub.
# Après la 1re livraison, la pub attend la fin du message de Thomas et la carte « Make it yours », puis part au 1er écran libre. Garde-fou : 60 s si le message ne se lance pas. Porte pg seulement.
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('const busy = G.mode !== "play" || G.mission || G.inside || CINE.on ||',
    'const busy = G.mode !== "play" || G.mission || G.inside || CINE.on || (P && P.proloM1 && !P.prologue && now - w.t < 60000) || G.lookWait || document.getElementById("lookCard") || /* V310.176 (expert) : jamais avant ni pendant le message de Thomas et la carte du look */')
rep('if (CINE.bravo) stat("prologue-fin"); /* V310.168 */',
    'if (CINE.bravo) stat("prologue-fin"); /* V310.168 */ if (CINE.bravo && PORTAL === "pg" && !CREATOR) pgInter.want = { t: performance.now() }; /* V310.176 (expert) : la pub de la 1re livraison passe après le message */')
s, k = re.subn(r'const GAME_V = "310\.\d+";', 'const GAME_V = "310.176";', s); assert k == 1, 'GAME_V'
open(p, "w", encoding="utf-8").write(s); print("OK pub après le message", p)
