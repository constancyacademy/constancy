# zero.py : V5 contre V4, chaque image des trois plans. Hors des zones remplacées, l'écart doit être nul. Dans les zones, rend la part de l'image touchée
import numpy as np, os, sys, filecmp
from multiprocessing import Pool
from zone import *
from plaque import quad
def f(a):
    d, n, w = a; p, q = f'v4def/{d}/u{n:04d}.jpg', f'{d}/u{n:04d}.jpg'
    if not os.path.exists(q): return d, n, 'manquante', 0, 0
    std = filecmp.cmp(f'v4def/{d}/s{n:04d}.jpg', f'{d}/s{n:04d}.jpg', False)
    A, B = [np.asarray(Image.open(x).convert('RGB'), np.int16) for x in (p, q)]; D = np.abs(A - B).max(2); z = np.zeros(D.shape, bool)
    if d == 'f2':
        if 103 <= n <= 137: m = Image.new('L', (1080, 1920)); ImageDraw.Draw(m).polygon(quad(n, -.3, -.75, X=(-8.05, -5.75), ZZ=(-190.45, -187.2)), fill=255); z |= np.asarray(m) > 0
    else:
        for x, y, m in masque(w): z[y:y + m.height, x:x + m.width] |= np.asarray(m) > 0
    return d, n, 'ok' if std else 'STANDARD DIFFERENT', int(D[~z].max()), int((D > 6).sum())
if __name__ == '__main__':
    T = [(d, n, w) for d in (sys.argv[1:] or ('f2', 'fb2', 'fc2')) for n, w in sorted(roues(d).items())]
    with Pool(2) as P: R = P.map(f, T, 4)
    for d in dict.fromkeys(r[0] for r in R):
        r = [x for x in R if x[0] == d]; o = [x for x in r if x[2] == 'ok']; print(d, len(r), 'images, comparées', len(o), '· manquantes', sum(x[2] == 'manquante' for x in r), '· Standard différent', sum(x[2][0] == 'S' for x in r), '· écart hors zone', max([x[3] for x in o], default='-'), '· images touchées', sum(x[4] > 0 for x in o), '· points changés au plus', max([x[4] for x in o], default='-'))
