# python3 cap_cmp.py [NOM] · a0, a1, a2 : trois captures à une passe d'écart, préchauffe coupée · b1 : deux passes après a2, préchauffe allumée
import sys, numpy as np
from PIL import Image
nom = sys.argv[1] if len(sys.argv) > 1 else 'cap'
L = {n: np.asarray(Image.open(f'/home/user/t/{nom}_{n}.png').convert('RGB')).astype(np.int16) for n in ('a0', 'a1', 'a2', 'b1', 'b2')}
def d(x, y, t):
    D = np.abs(L[x] - L[y]).max(axis=2)
    print(f'{t} : pixels différents {int((D > 0).sum())} ({100 * (D > 0).mean():.2f} %) · plus de 2 niveaux {int((D > 2).sum())} · plus de 8 niveaux {int((D > 8).sum())} · écart max {int(D.max())}')
d('a0', 'a1', 'coupée, une passe (a0 a1)'); d('a1', 'a2', 'coupée, une passe (a1 a2)'); d('a0', 'a2', 'coupée, deux passes (a0 a2)'); d('a2', 'b1', 'deux passes de plus (a2 b1)'); d('b1', 'b2', 'deux captures de suite (b1 b2)')

# python3 cap_cmp.py NOM direct · captures du mode DIRECT=1
