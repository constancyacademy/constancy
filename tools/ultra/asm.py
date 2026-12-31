# asm.py : V5 = images de la V4, avec seulement les zones en défaut remplacées. python3 asm.py fb2 nb2 | fc2 nc2
import sys, os, shutil
from multiprocessing import Pool
from zone import *
d, n = sys.argv[1:3]; L = roues(d)
def go(k):
    s = f'{n}/u{k:04d}.jpg'
    if not os.path.exists(s): return k
    A = Image.open(f'v4def/{d}/u{k:04d}.jpg').convert('RGB'); B = Image.open(s).convert('RGB')
    for x0, y0, m in masque(L[k]): A.paste(B.crop((x0, y0, x0 + m.width, y0 + m.height)), (x0, y0), m)
    A.save(f'{d}/u{k:04d}.jpg', format='PNG', compress_level=1); shutil.copy2(f'v4def/{d}/s{k:04d}.jpg', f'{d}/s{k:04d}.jpg'); return 0
if __name__ == '__main__':
    os.makedirs(d, exist_ok=True)
    with Pool(2) as P: print('manquantes', [k for k in P.map(go, sorted(L)) if k])
