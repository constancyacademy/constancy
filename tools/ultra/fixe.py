# fixe.py plan : moyenne des images centrées sur chaque moyeu, par tiers du plan. Un éclat qui ne tourne pas y reste net (haut : V4, bas : V5)
import sys, numpy as np
from multiprocessing import Pool
from zone import *
d = sys.argv[1]; L = roues(d); N = [n for n in sorted(L) if n > 2]
def f(a):
    p, n = a; I = Image.open(f'{p}{d}/u{n:04d}.jpg').convert('RGB'); o = []
    for x, y, R in moyeux(L[n]): h = R * .5; o.append(np.asarray(I.resize((200, 200), Image.BICUBIC, (x - h, y - h, x + h, y + h)), np.float32))
    return o
if __name__ == '__main__':
    im = Image.new('RGB', (1800, 610)); T = np.array_split(N, 3)
    with Pool(2) as P:
        for j, p in enumerate(('v4def/', '')):
            for i, t in enumerate(T):
                R = P.map(f, [(p, int(n)) for n in t])
                for k in (0, 1): im.paste(Image.fromarray(np.clip(np.mean([r[k] for r in R], 0) * 1.5, 0, 255).astype(np.uint8)).resize((300, 300)), (300 * (i * 2 + k), 305 * j))
    im.save('o/z.jpg')
