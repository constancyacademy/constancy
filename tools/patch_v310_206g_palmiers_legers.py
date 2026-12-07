# V310.206g (porte conduite de 206 : médiane des images en roulant +17 à +33 % contre 205) : la mise à jour des palmiers 3D (206e)
# ne recalcule plus rien si la caméra a bougé de moins de 4 m (ou toutes les 0,6 s au plus), et ne renvoie les matrices au GPU
# que si l'ensemble des palmiers proches a changé · téléphone : 56 palmiers 3D jusqu'à 110 m (au lieu de 70 / 120).
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
rep('PALMX.N = (typeof PHONE !== "undefined" && PHONE) ? 70 : 140; PALMX.R = (typeof PHONE !== "undefined" && PHONE) ? 120 : 170;',
    'PALMX.N = (typeof PHONE !== "undefined" && PHONE) ? 56 : 140; PALMX.R = (typeof PHONE !== "undefined" && PHONE) ? 110 : 170;')
rep("PALMX.t += dt; if (PALMX.t < 0.15) return; PALMX.t = 0;\n  const cx = camera.position.x, cy = camera.position.y, cz = camera.position.z,",
    "PALMX.t += dt; if (PALMX.t < 0.15) return;\n  const cx = camera.position.x, cy = camera.position.y, cz = camera.position.z; if (PALMX.lx !== undefined && PALMX.t < 0.6 && (cx - PALMX.lx) ** 2 + (cy - PALMX.ly) ** 2 + (cz - PALMX.lz) ** 2 < 16) return; PALMX.t = 0; PALMX.lx = cx; PALMX.ly = cy; PALMX.lz = cz; /* V310.206g */\n  const")
rep("best.sort((u, v) => u[0] - v[0]); const pick = best.slice(0, PALMX.N).map(u => u[1]);\n  const set = new Set(pick);",
    "best.sort((u, v) => u[0] - v[0]); const pick = best.slice(0, PALMX.N).map(u => u[1]);\n  const set = new Set(pick); if (set.size === was.size && pick.every(k => was.has(k)) && PALMX.nearIdx.length === pick.length) return; /* V310.206g : rien n'a changé, rien à renvoyer au GPU */")
open(p, "w", encoding="utf-8").write(s); print("206g OK")
