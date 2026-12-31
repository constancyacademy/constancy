# compare.py : V3 et V4 image par image, sur la voiture seule. Rend les images les plus différentes de chaque plan, puis une planche
from PIL import Image, ImageChops, ImageStat
from multiprocessing import Pool
Z = {'f2': (290, 1000, 790, 1330), 'fb2': (60, 880, 980, 1240), 'fc2': (60, 820, 1070, 1210)}
def f(a):
    d, i, t = a; A, B = [Image.open(f'{r}{d}/{t}{i:04d}.jpg').convert('RGB').crop(Z[d]).resize((160, 80), Image.BOX) for r in ('v3prises/', '')]
    return round(sum(ImageStat.Stat(ImageChops.difference(A, B)).mean) / 3, 2), i, t, d
P = Pool(4); L = [r for d, n in (('f2', 212), ('fb2', 166), ('fc2', 152)) for r in P.map(f, [(d, i, t) for t in 'su' for i in range(1, n + 1)])]
im = Image.new('RGB', (2000, 1000)); k = 0
for d in Z:
    for t in 'su':
        R = sorted((r for r in L if r[2] == t and r[3] == d), reverse=True); print(d, t, 'médiane', R[len(R) // 2][0], 'pires', R[:5])
        if t == 'u':
            for r in (R[0], next(q for q in R if abs(q[1] - R[0][1]) > 20)):
                for j, w in enumerate(('v3prises/', '')): im.paste(Image.open(f'{w}{d}/u{r[1]:04d}.jpg').crop(Z[d]).resize((640, 240)), (650 * (k % 3), 250 * (2 * (k // 3) + j)))
                k += 1
im.save('o/z.jpg')
