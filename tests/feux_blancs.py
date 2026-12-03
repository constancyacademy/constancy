# part de pixels presque blancs (R, G, B > 235) dans la moitié haute de chaque capture (le ciel)
import sys
from PIL import Image
for f in sys.argv[1:]:
    im = Image.open(f).convert('RGB'); w, h = im.size; px = im.crop((0, 0, w, h // 2)).getdata(); n = sum(1 for r, g, b in px if r > 235 and g > 235 and b > 235)
    print(f.split('/')[-1], round(100 * n / (w * h // 2), 2), '%')
