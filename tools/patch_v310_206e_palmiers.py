# V310.206e (gameplay de Thomas 7/12 16h49 : « des arbres qui apparaissent au fur et à mesure sur l'allée avant la pancarte ») :
# les palmiers de l'avenue passaient de la croix au vrai palmier 3D à 80 m, 36 au plus, toutes les 0,35 s : sur l'avenue bordée de palmiers on les voyait « naître » un par un.
# Maintenant : 140 palmiers 3D sur ordinateur (70 sur téléphone) jusqu'à 170 m (120 m sur téléphone), mis à jour toutes les 0,15 s.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
rep("const PALMX = { on: true, far: null, near: null, nearIdx: [], t: 0, N: 36, nk: [3.4, 2.8, 2.8] };",
    "const PALMX = { on: true, far: null, near: null, nearIdx: [], t: 0, N: 36, nk: [3.4, 2.8, 2.8] }; /* V310.206e */ try { PALMX.N = (typeof PHONE !== \"undefined\" && PHONE) ? 70 : 140; PALMX.R = (typeof PHONE !== \"undefined\" && PHONE) ? 120 : 170; } catch (e) { PALMX.R = 80; }")
rep("PALMX.t += dt; if (PALMX.t < 0.35) return; PALMX.t = 0;", "PALMX.t += dt; if (PALMX.t < 0.15) return; PALMX.t = 0;")
rep("R = was.has(k) ? 95 : 80; if (dd < R * R) best.push([dd, k]); }", "R = was.has(k) ? (PALMX.R || 80) + 15 : (PALMX.R || 80); if (dd < R * R) best.push([dd, k]); }")
open(p, "w", encoding="utf-8").write(s); print("206e OK")
