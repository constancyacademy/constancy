# glitch.py dossiers... : images isolées anormales (méthode du • Testeur) et blocs noirs, sur les images Ultra d'une prise
import cv2, numpy as np, sys, glob
for d in sys.argv[1:]:
    F = sorted(glob.glob(d + '/u*.jpg')); A = [cv2.imread(f, cv2.IMREAD_REDUCED_COLOR_4).astype(np.int16) for f in F]; o = []; k = []
    for i in range(1, len(A) - 1):
        a, b, c = A[i-1], A[i], A[i+1]
        s = np.minimum(np.abs(b - a).sum(2), np.abs(b - c).sum(2)) - np.abs(a - c).sum(2)
        s = cv2.blur(np.clip(s, 0, 765).astype(np.float32), (24, 24)); _, m, _, p = cv2.minMaxLoc(s); o.append((round(m), F[i][-8:-4], (p[0]*4, p[1]*4)))
        n = lambda q: (q.max(2) < 7).astype(np.float32)
        t = cv2.blur(np.clip(n(b) - np.maximum(n(a), n(c)), 0, 1), (16, 16)); _, m, _, p = cv2.minMaxLoc(t); k.append((round(m, 2), F[i][-8:-4], (p[0]*4, p[1]*4)))
    print(d, len(F), 'isolées', sorted(o, reverse=True)[:7]); print('   noirs', sorted(k, reverse=True)[:5])
