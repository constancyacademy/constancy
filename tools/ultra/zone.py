# zone.py : zones remplacées dans les images de la V4 (moyeux avant et arrière du côté filmé), calculées sur la position réelle des roues
import json
from PIL import Image, ImageDraw, ImageFilter
def roues(d, base='v4def/'):
    return {r['n']: r['w'] for r in (json.loads(l) for l in open(f'{base}{d}/log.txt') if l[0] == '{')}
def moyeux(w, K=0.045):
    o = []
    for v, c in ((2, 0), (3, 1)):
        R = w[v][3] - w[v][2]; f = R / (w[c][3] - w[c][2])
        o.append((w[v][1] + (w[v][1] - w[c][1]) * K * f, w[v][2] + (w[v][2] - w[c][2]) * K * f, R))
    return o
def masque(w, r1=0.27, r2=0.36, S=4):
    out = []
    for x, y, R in moyeux(w):
        h = int(R * .42) + 2; x0, y0 = int(x) - h, int(y) - h; m = Image.new('L', (2 * h * S, 2 * h * S)); D = ImageDraw.Draw(m); N = 24
        for i in range(N + 1):
            t = i / N; r = R * (r2 + (r1 - r2) * t) * S; cx, cy = (x - x0) * S, (y - y0) * S; D.ellipse((cx - r, cy - r, cx + r, cy + r), fill=round(255 * t * t * (3 - 2 * t)))
        out.append((x0, y0, m.resize((2 * h, 2 * h), Image.BOX)))
    return out
