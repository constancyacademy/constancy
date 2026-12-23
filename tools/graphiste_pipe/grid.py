# planche : grille d'images avant / après avec légende. usage : grid.py mesures.tsv modeles.tsv sortie.jpg clé1 clé2 ...
import sys
from PIL import Image, ImageDraw, ImageFont
mes, mod, out, keys = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
M = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(mes, encoding='utf-8')}
N = {l.split('\t')[0]: l.rstrip("\n").split("\t")[8] for l in open(mod, encoding='utf-8')}
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
cols = 2; W, H = 760, 400; rows = (len(keys) + cols - 1) // cols
g = Image.new('RGB', (cols * W, rows * (H + 34)), (20, 20, 24)); d = ImageDraw.Draw(g)
for i, k in enumerate(keys):
    x, y = (i % cols) * W, (i // cols) * (H + 34)
    try: g.paste(Image.open(f'/home/user/t/out/sheets/{k}.jpg'), (x, y + 34))
    except Exception as e: d.text((x + 8, y + 60), 'image manquante', font=f, fill=(255, 90, 90))
    m = M.get(k)
    t = (N.get(k, k) + f" · {int(m[1]):,} → {int(m[2]):,} tri. · ".replace(',', ' ') + f"{int(m[5]) / 1e6:.1f}".replace('.', ',') + f" Mo → {int(m[6]) / 1000:.0f} Ko") if m and m[2] else N.get(k, k)
    d.text((x + 8, y + 6), t, font=f, fill=(240, 240, 240))
g.save(out, quality=86)
