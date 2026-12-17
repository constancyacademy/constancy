# V310.288 · lot conduite (Thomas 17.12 : niveau GTA IV) : suspension vivante sur les voitures en modèle 3D (citadine, coupé, SUV, sportives…)
# Avant : seule une petite inclinaison fixe en virage (3°), pas de plongée au freinage ni d'assise à l'accélération (les voitures procédurales l'avaient déjà)
# Maintenant : ressort amorti sur le roulis et le tangage · jusqu'à 5° de roulis en virage rapide, plonge au freinage, s'assoit à l'accélération, léger rebond au relâchement
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)
rep('''parts.body.rotation.z = -c.s * clamp(sp / def.max, 0, 1) * 0.055 + (offRoad ? Math.sin(performance.now() / 55) * 0.006 * clamp(sp / 10, 0, 1) : 0); }''',
    '''parts.body.rotation.z = -c.s * clamp(sp / def.max, 0, 1) * 0.055 + (offRoad ? Math.sin(performance.now() / 55) * 0.006 * clamp(sp / 10, 0, 1) : 0); }
    else if (!G.fpv) { /* V310.288 : suspension à ressort (roulis, plongée, assise) sur les voitures en modèle 3D */ const S = c.susp || (c.susp = { r: 0, rv: 0, p: 0, pv: 0 }), d1 = Math.min(dt, 0.05), tr = -c.s * clamp(sp / def.max * 1.35, 0, 1) * 0.085, tp = clamp(-c.acc * 0.0019, -0.042, 0.05);
      S.rv += ((tr - S.r) * 80 - S.rv * 10) * d1; S.r += S.rv * d1; S.pv += ((tp - S.p) * 95 - S.pv * 11) * d1; S.p += S.pv * d1; S.r = clamp(S.r, -0.11, 0.11); S.p = clamp(S.p, -0.06, 0.07);
      carMesh.rotation.z = S.r + (offRoad ? Math.sin(performance.now() / 55) * 0.006 * clamp(sp / 10, 0, 1) : 0); carMesh.rotation.x = pitch + S.p; }''')
open(dst, "w", encoding="utf-8").write(s)
print("ok conduite")
