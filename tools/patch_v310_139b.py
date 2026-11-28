# V310.139 (suite) · Thomas 16h03 : « il ne faut pas que la voiture ralentisse alors qu'on passe à 2 m à côté de la personne… pas de mur invisible autour de la personne »
# Avant : un cercle de 2,6 m autour du passant (depuis le CENTRE de la voiture), qui arrêtait net la voiture dès que le passant était vaguement devant.
# Maintenant : seule la carrosserie compte (rectangle de la voiture + 30 cm) ; la voiture ne s'arrête que si le passant est vraiment devant le capot.
import os
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('''    if (G.onFoot || !carMesh) return; const dx = G.car.x - x, dz = G.car.z - z, d = Math.hypot(dx, dz);
    if (d < 2.6) { const n = d || 1, fx = Math.sin(G.car.h), fz = Math.cos(G.car.h), toward = (-(dx / n) * fx - (dz / n) * fz) * Math.sign(G.car.v || 1); G.car.x += dx / n * (2.6 - d) * 0.5; G.car.z += dz / n * (2.6 - d) * 0.5; if (toward > 0.35) { if (Math.abs(G.car.v) > 3 && !G.heyT) { G.heyT = 2; help("<b>Passant :</b> « Hé ! Doucement ! »", 2); } G.car.v = 0; } }''',
'''    if (G.onFoot || !carMesh) return; const rx = x - G.car.x, rz = z - G.car.z; if (Math.abs(rx) > 4 || Math.abs(rz) > 4) return; /* V310.139 : la carrosserie seulement, plus de mur invisible */
    const fx = Math.sin(G.car.h), fz = Math.cos(G.car.h), lonA = rx * fx + rz * fz, lat = rx * fz - rz * fx; if (Math.abs(lat) > 1.25 || Math.abs(lonA) > 2.6) return; const lon = lonA * Math.sign(G.car.v || 1);
    const pl = (1.25 - Math.abs(lat)) * 0.5 * Math.sign(lat || 1); G.car.x -= fz * pl; G.car.z += fx * pl; if (lon > 0.6) { if (Math.abs(G.car.v) > 3 && !G.heyT) { G.heyT = 2; help("<b>Passant :</b> « Hé ! Doucement ! »", 2); } G.car.v = 0; }''')
open(p, "w", encoding="utf-8").write(s); print("OK", n, "remplacements")
