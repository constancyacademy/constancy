# V310.229a (tâche 3 de l'Expert jeu, piste 1 · entrée en jeu avant 10 s) : sur les plateformes, l'Esplanade (avec sa plage et Venice) et la fête foraine de la jetée se construisent APRÈS l'entrée en jeu, par la file des zones différées (une zone par arrêt, plus tôt si le joueur s'en approche à moins de 700 m)
# · tirage identique : l'Esplanade garde son propre générateur, copie de l'état actuel, et le générateur principal avance du même nombre de tirages (NE) qu'avant · constancy.fr ne change pas (tout se construit derrière le voile du toucher)
import sys, re
NE = int(sys.argv[2]) if len(sys.argv) > 2 else 0
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "V310.229a" not in s and NE > 0
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('buildEsplanade(r); await bwSlice(); buildAirports(r, 1);',
    'if (DEFER.on && PORTAL && !CREATOR) { const rE = mulberry(r.st()); for (let i = 0; i < %d; i++) r(); DEFER.q.push(["esplanade", () => buildEsplanade(rE)]); } else buildEsplanade(r); /* V310.229a */ await bwSlice(); buildAirports(r, 1);' % NE)
rep('buildFair(); await bwSlice();',
    'if (DEFER.on && PORTAL && !CREATOR) { PIER.z = bC(5) + 28; PIER.x0 = -HALF - 14; PIER.x1 = -HALF - 120; PIER.x2 = -HALF - 215; DEFER.q.push(["foire", buildFair]); } else buildFair(); /* V310.229a */ await bwSlice();')
rep('residence: () => { const R = REG[4]; return [R.cx - R.rx, R.cx + R.rx, R.cz - R.rz, R.cz + R.rz]; } };',
    'residence: () => { const R = REG[4]; return [R.cx - R.rx, R.cx + R.rx, R.cz - R.rz, R.cz + R.rz]; }, esplanade: () => [AP_OLD.x0 - 130, AP_OLD.x1 + 80, AP_OLD.zg - 6, AP_OLD.z1 + 30], foire: () => [PIER.x2 - 30, PIER.x0 + 40, PIER.z - 60, PIER.z + 60] }; /* V310.229a */')
s, n = re.subn(r'GAME_V = "310\.228"', 'GAME_V = "310.229"', s); assert n >= 1
open(p, "w", encoding="utf-8").write(s); print("229a ok, NE =", NE)
