# saut.py dossier [n] : façades comparées image par image (images de e83.js, sans guirlandes ni pluie). Cherche une zone du haut de l'image dont la lumière change d'un coup
# Un éclair d'une seule image est trouvé par isole.py
import sys, glob, numpy as np
from PIL import Image
F = sorted(glob.glob(sys.argv[1] + '/*.jpg')); A = [np.asarray(Image.open(f).convert('L'), float)[:576] for f in F]
M = np.array([a[:576 // 24 * 24, :528].reshape(24, 24, 22, 24).mean((1, 3)) for a in A]); D = np.abs(np.diff(M, axis=0)); R = []
for i in range(len(D)):
    v = np.median(D[[j for j in range(max(0, i - 4), min(len(D), i + 5)) if j != i]], 0); s = D[i] - 2 * v; R.append((round(float(np.clip(s, 0, None).sum()), 1), int((s > 2).sum()), round(float(s.max()), 1), i))
print('total', round(sum(r[0] for r in R), 1), '| pire image : somme, zones, pire écart, numéro'); R.sort(reverse=True)
for r in R[:int(sys.argv[2]) if len(sys.argv) > 2 else 5]: print(r)
