import sys, glob
from PIL import Image, ImageChops, ImageStat
for d in sys.argv[1:]:
    P = None; L = []
    for f in sorted(glob.glob(d + '/u*.jpg')):
        im = Image.open(f); im.draft('RGB', (270, 480)); im = im.convert('RGB').resize((108, 192))
        if P: L.append(sum(ImageStat.Stat(ImageChops.difference(im, P)).mean) / 3)
        P = im
    s = [(round(v, 2), i + 2, round(v / (sorted(L[max(0, i - 6):i + 7])[len(L[max(0, i - 6):i + 7]) // 2]), 2)) for i, v in enumerate(L)]
    print(d, len(L) + 1, 'pires rapports à la médiane voisine (valeur, image, rapport) :', sorted(s, key=lambda q: -q[2])[:5])
