# asma.py : plan de dos de la V5 = V4, avec la plaque crème remplacée (images 101 à 138, rendu na2)
import os, shutil, sys
from multiprocessing import Pool
from plaque import *
def go(n):
    s = f'na2/u{n:04d}.jpg'; o = f'f2/u{n:04d}.jpg'; shutil.copy2(f'v4def/f2/s{n:04d}.jpg', f'f2/s{n:04d}.jpg')
    if not os.path.exists(s) or not 103 <= n <= 137: shutil.copy2(f'v4def/f2/u{n:04d}.jpg', o); return 0
    A = Image.open(f'v4def/f2/u{n:04d}.jpg').convert('RGB'); B = Image.open(s).convert('RGB'); a, b = np.asarray(A, np.float32), np.asarray(B, np.float32)
    m = Image.new('L', A.size); ImageDraw.Draw(m).polygon(quad(n, -.3, -.75, X=(-8.05, -5.75), ZZ=(-190.45, -187.2)), fill=255); g = np.asarray(m) > 0
    L = (a - b) @ np.array([.3, .59, .11], np.float32); d = Image.fromarray(((L > 9) & g).astype(np.uint8) * 255).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.MinFilter(5))
    w = np.asarray(d.filter(ImageFilter.GaussianBlur(2.2)), np.float32) / 255; w = np.where(g, w, 0)
    gg = np.asarray(m.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255; w = w * np.clip(gg * 2 - 1, 0, 1)
    w[:1300, :765] *= np.clip((np.arange(765) - 761.5) / 2, 0, 1)
    r = a + (b - a) * w[..., None]; Image.fromarray(np.clip(r + .5, 0, 255).astype(np.uint8)).save(o, format='PNG', compress_level=1); return int((w > .02).sum())
if __name__ == '__main__':
    shutil.rmtree('f2', True); os.makedirs('f2')
    with Pool(2) as P: R = P.map(go, sorted(Z)); print([(n, r) for n, r in zip(sorted(Z), R) if r])
