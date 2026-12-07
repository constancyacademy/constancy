# V310.203 · LES GROS MORCEAUX ATTENDENT QUE LE JOUEUR S'ARRÊTE (porte « conduite fluide », profil CPU du 7/12 : 3 tâches de 2,5 à 2,9 s pendant la 1re minute au volant)
# · zones différées (campagne, parc des dinosaures, Mont…) : chacune se construit d'un bloc (buildCountryside 2,9 s, buildJungle 2,5 s sur téléphone ×4)
#   → elles attendent que le joueur soit arrêté ou sur un écran (livraison, carte, cartes du tutoriel) · au plus 2 min d'attente, puis comme avant
# · portrait de Thomas des grands écrans (thomasPortrait : rendu + lecture de pixels, 2,5 s) : même règle (il était seulement retardé de 8 s depuis V310.200)
# Même ville, mêmes tirages : seul le moment change.
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('/* V310.195 : après les terres */ const it = pick();',
    '/* V310.195 : après les terres */ if (G.started && G.mode === "play" && typeof bwMoving === "function" && bwMoving() && performance.now() - (DEFER.mv0 || (DEFER.mv0 = performance.now())) < 120000) { setTimeout(step, 400); return; } /* V310.203 : une zone (2 à 3 s d\'un bloc sur téléphone) attend que le joueur s\'arrête, 2 min au plus */ const it = pick();')
rep('if (n - BIGS.thT < 8000) return null; }',
    'if (n - BIGS.thT < 8000 || (n - BIGS.thT < 120000 && typeof bwMoving === "function" && bwMoving())) return null; } /* V310.203 : portrait fait à l\'arrêt (2,5 s sur téléphone) */')
open(P, 'w', encoding='utf-8').write(s); print('V310.203f appliqué')
