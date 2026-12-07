# V310.203 · LES GROS MORCEAUX ATTENDENT QUE LE JOUEUR S'ARRÊTE (porte « conduite fluide », profil CPU du 7/12 : 3 tâches de 2,5 à 2,9 s pendant la 1re minute au volant)
# · zones différées (campagne, parc des dinosaures, Mont…) : chacune se construit d'un bloc (buildCountryside 2,9 s, buildJungle 2,5 s sur téléphone ×4)
#   → plus pendant la 1re minute au volant : sur un écran (carte, menu, boutique), ou quand le joueur s'approche à moins de 700 m de la zone, ou au bout de 2 min 30
# · portrait de Thomas des grands écrans (thomasPortrait : rendu + lecture de pixels, 2,5 s) : même règle (il était seulement retardé de 8 s depuis V310.200)
# Même ville, mêmes tirages : seul le moment change.
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('/* V310.195 : après les terres */ const it = pick();',
    '/* V310.195 : après les terres */ if (G.started && G.mode === "play" && !zoneNearMe() && performance.now() - (DEFER.mv0 || (DEFER.mv0 = performance.now())) < 150000) { setTimeout(step, 500); return; } /* V310.203 : une zone (2 à 3 s d\'un bloc sur téléphone) ne se construit plus pendant la 1re minute au volant : sur un écran (G.mode hors jeu), ou quand le joueur s\'en approche à moins de 700 m, ou au bout de 2 min 30 */ const it = pick();')
a = 'const ZONE_BB = { parc: () => [JG.cx - JG.rx, JG.cx + JG.rx, JG.cz - JG.rz, JG.cz + JG.rz], mont: () => [MT.x - MT.R, MT.x + MT.R, MT.z - MT.R, MT.z + MT.R] };'
rep(a, a[:-3] + ', campagne: () => [CS.cx - CS.rx * 1.15, CS.cx + CS.rx * 1.15, CS.cz - CS.rz * 1.15, CS.cz + CS.rz * 1.15] }; /* V310.203 : campagne */\nfunction zoneNearMe() { try { const q = DEFER.q[0]; if (!q || !ZONE_BB[q[0]]) return false; const c = G.onFoot ? G.me : G.car; return zoneDist(q[0], c.x, c.z) < 700; } catch (e) { return false; } }')
rep('if (n - BIGS.thT < 8000) return null; }',
    'if (n - BIGS.thT < 8000 || (n - BIGS.thT < 120000 && typeof bwMoving === "function" && bwMoving())) return null; } /* V310.203 : portrait fait à l\'arrêt (2,5 s sur téléphone) */')
open(P, 'w', encoding='utf-8').write(s); print('V310.203f appliqué')
