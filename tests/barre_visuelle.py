# Lit les captures de tests/barre_visuelle.js : largeur remplie de la barre (pixels saturés, rose → cyan) à chaque capture · plus long temps sans que la barre avance d'au moins 1 pixel
import sys, os, json, re
from PIL import Image
d = sys.argv[1]; F = sorted(f for f in os.listdir(d) if f.startswith('f') and f.endswith('.png'))
pts = []
for f in F:
    t = int(re.search(r'_(\d+)\.png', f).group(1)); im = Image.open(os.path.join(d, f)).convert('RGB'); w, h = im.size; y = h // 2; fill = 0
    for x in range(w):
        r, g, b = im.getpixel((x, y))
        if max(r, g, b) > 150 and max(r, g, b) - min(r, g, b) > 50: fill = x
    pts.append((t, fill))
fin = json.load(open(os.path.join(d, 'fin.json')))
best = (0, 0, 0); last_t, last_f = pts[0] if pts else (0, 0)
for t, f in pts[1:]:
    if f > last_f: last_t, last_f = t, f
    elif t - last_t > best[0]: best = (t - last_t, last_t, last_f)
# temps entre captures (si les captures elles-mêmes s'arrêtent, l'écran est figé)
gaps = [b[0] - a[0] for a, b in zip(pts, pts[1:])]
print(json.dumps({'captures': len(pts), 'ecran_parti_s': round(fin['gone'] / 1000, 1), 'barre_immobile_max_s': round(best[0] / 1000, 2), 'a_t_s': round(best[1] / 1000, 1), 'a_px': best[2], 'largeur_px': pts[-1][1] if pts else 0, 'plus_long_trou_entre_captures_s': round(max(gaps) / 1000, 2) if gaps else 0, 'erreurs': fin['errs']}, ensure_ascii=False))
