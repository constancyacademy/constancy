# plaque.py : zone de la plaque crème (dessous de la voiture noire garée, vu dans le miroir de la route), projetée avec la vraie caméra du plan de dos
import json, numpy as np
from PIL import Image, ImageDraw, ImageFilter
G = json.loads(open('gar.out').read().split('\n0.')[0]); V = np.array(G['cam']).reshape(4, 4).T; P = np.array(G['pr']).reshape(4, 4).T
Z = {r['n']: r['z'] for r in (json.loads(l) for l in open('v4def/f2/log.txt') if l[0] == '{')}
ns = sorted(Z); C = np.polyfit(ns, [Z[n] for n in ns], 5); zc = lambda n: float(np.polyval(C, n)); D0 = G['car'][1]
def pt(n, x, y, z):
    p = P @ V @ np.array([x, y, z - (zc(n) - D0), 1.0]); return (p[0] / p[3] / 2 + .5) * 1080, (.5 - p[1] / p[3] / 2) * 1920, p[3]
def hull(L):
    L = sorted(set(L)); f = lambda S: [h := []] and [(([h.pop() for _ in iter(lambda: len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0, False)]), h.append(p)) for p in S] and h
    a, b = f(L), f(L[::-1]); return a[:-1] + b[:-1]
def quad(n, y0, y1, X=(-7.9, -6.0), ZZ=(-190.35, -185.65)):
    Q = []
    for y in (y0, y1):
        for x in X:
            for z in ZZ:
                z = max(z, G['pos'][2] + (zc(n) - D0) + .8); u, v, w = pt(n, x, y, z); Q.append((round(u, 1), round(v, 1)))
    return hull(Q)
if __name__ == '__main__':
    im = Image.new('RGB', (2000, 1200)); B = (600, 1000, 1080, 1480)
    print(max(abs(zc(n) - Z[n]) for n in ns))
    for i, n in enumerate((106, 110, 114, 118, 121, 124, 126, 128, 130, 132)):
        a = Image.open(f'v4def/f2/u{n:04d}.jpg').convert('RGB'); d = ImageDraw.Draw(a); d.polygon(quad(n, -.2, -.55), outline=(0, 255, 0)); im.paste(a.crop(B).resize((400, 400)), (400 * (i % 5), 410 * (i // 5)))
    im.save('o/z.jpg')
