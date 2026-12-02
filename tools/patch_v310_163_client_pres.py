# V310.163 · tâche 5 de l'expert jeu (file du 2/12 22h40) : le 1er client tout près DÈS LE DÉPART sur les plateformes
# 57 % des arrivées CrazyGames entrent en jeu et ne livrent jamais, 39 sur 62 partent en 1 min ou moins : le client est choisi à 60-90 m devant la voiture
# (sinon 50-120 m, sinon l'ancien 150-250 m), même côté de la rivière, balise visible dès la 1re image · le filet de 60 s (V310.152) reste · constancy.fr ne change pas
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep("""if (!(P.objective === "famille" && LM.mamie && LM.mamie.x != null) && (j1Front(c, 150, 250) || j1Flip(c))) { x = G.j1F[0]; z = G.j1F[1]; d = G.j1F[2]; stat("r3-client-devant"); }""",
    """const pres = PORTAL && !CREATOR && (j1Front(c, 60, 90) || j1Front(c, 50, 120)); /* V310.163 (tâche 5 de l'expert) : sur les plateformes, le 1er client tout près dès le départ */ if (!(P.objective === "famille" && LM.mamie && LM.mamie.x != null) && (pres || j1Front(c, 150, 250) || j1Flip(c))) { x = G.j1F[0]; z = G.j1F[1]; d = G.j1F[2]; stat(pres ? "r3-client-tout-pres" : "r3-client-devant"); }""")
open(p, 'w').write(s); print('OK client tout près', p)
