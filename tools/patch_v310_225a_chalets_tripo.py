# V310.225a (Réserve 3 de l'Expert jeu · Tripo t08) : 2 chalets de Noël Tripo (chocolat chaud, pain d'épices) au bord du parc du sapin, face au sapin, solides · même chargement que les bonshommes (moins de 250 m)
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "noel_chalet_choco" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
rep('const SNW_DEF = [["noel_bonhomme_haut", 0.55, 1.9], ["noel_bonhomme_bonnet", 2.65, 1.75], ["noel_bonhomme_oreilles", 4.6, 1.7]];',
    'const SNW_DEF = [["noel_bonhomme_haut", 0.55, 1.9], ["noel_bonhomme_bonnet", 2.65, 1.75], ["noel_bonhomme_oreilles", 4.6, 1.7], ["noel_chalet_choco", 1.6, 3.3, 17, 1], ["noel_chalet_epices", 3.65, 3.3, 17, 1]]; /* V310.225a : [modèle, angle, hauteur, distance au sapin, face au sapin] */')
rep('SNW_DEF.forEach(([k, a, h]) => {', 'SNW_DEF.forEach(([k, a, h, R0, face]) => { const R = R0 || 13;')
rep('x = XM.X + Math.cos(a + da) * 13; z = XM.Z + Math.sin(a + da) * 13; if (!snowFree || snowFree(x, z)) break; }',
    'x = XM.X + Math.cos(a + da) * R; z = XM.Z + Math.sin(a + da) * R; if (!snowFree || snowFree(x, z, face ? 3.2 : 2.2)) break; }')
rep('g.rotation.y = Math.atan2(x - XM.X, z - XM.Z);', 'g.rotation.y = face ? Math.atan2(XM.X - x, XM.Z - z) : Math.atan2(x - XM.X, z - XM.Z);')
rep('const r = clamp(0.42 * Math.max(bb.max.x - bb.min.x, bb.max.z - bb.min.z) * sc, 0.6, 0.95);', 'const r = clamp(0.42 * Math.max(bb.max.x - bb.min.x, bb.max.z - bb.min.z) * sc, 0.6, face ? 1.8 : 0.95);')
rep('function snowFree(x, z) {', 'function snowFree(x, z, mg = 2.2) {')
rep('if (Math.hypot(e[0] - x, e[1] - z) < e[2] + 2.2) return false;', 'if (Math.hypot(e[0] - x, e[1] - z) < e[2] + mg) return false;')
rep('if (Math.abs(V.x - x) < 2.2 && Math.abs(V.z - z) < 2.2)', 'if (Math.abs(V.x - x) < (face ? 3 : 2.2) && Math.abs(V.z - z) < (face ? 3 : 2.2))')
s, n = re.subn(r'GAME_V = "310\.224"', 'GAME_V = "310.225"', s); assert n >= 1
open(p, "w", encoding="utf-8").write(s); print("225a ok")
