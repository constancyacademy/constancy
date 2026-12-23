# python3 cap_dir.py [NOM] · captures de cap.js en mode DIRECT=1 : c1, cT (12 s sans rien), c2 (après le parcours), c3 (après la préchauffe seule), c4
import sys, numpy as np
from PIL import Image
nom = sys.argv[1] if len(sys.argv) > 1 else 'cap'
L = {n: np.asarray(Image.open(f'/home/user/t/{nom}_{n}.png').convert('RGB')).astype(np.int16) for n in ('c1', 'cT', 'c2', 'c3', 'c4')}
def d(x, y, t):
    D = np.abs(L[x] - L[y]).max(axis=2); ys, xs = np.nonzero(D > 0)
    print(f'{t} : pixels différents {int((D > 0).sum())} ({100 * (D > 0).mean():.3f} %) · plus de 2 niveaux {int((D > 2).sum())} · plus de 8 niveaux {int((D > 8).sum())} · écart max {int(D.max())}' + (f' · zone x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()}' if len(ys) else ''))
d('c1', 'cT', 'témoin, 12 s sans rien (c1 cT)'); d('cT', 'c2', 'parcours de la scène seul (cT c2)'); d('c2', 'c3', 'préchauffe seule (c2 c3)'); d('c3', 'c4', 'deux captures de suite (c3 c4)')
