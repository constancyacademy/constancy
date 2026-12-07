# Versions téléphone des images du jeu (V310.196) : assets/<img> de plus de 512 px → assets/m/<img>, côté le plus long divisé par 2 (512 px au moins)
import os, re
from PIL import Image
os.makedirs('assets/m', exist_ok=True); t0 = t1 = n = 0
for f in sorted(os.listdir('assets')):
    p = os.path.join('assets', f)
    if not os.path.isfile(p) or not re.search(r'\.(jpe?g|webp)$', f, re.I): continue
    im = Image.open(p); w, h = im.size; L = max(w, h)
    if L <= 512: continue
    k = max(512, L // 2) / L; nw, nh = max(1, round(w * k)), max(1, round(h * k))
    q = im.convert('RGBA' if f.lower().endswith('.webp') and im.mode in ('RGBA', 'LA', 'P') else 'RGB').resize((nw, nh), Image.LANCZOS)
    o = os.path.join('assets/m', f)
    if f.lower().endswith('.webp'): q.save(o, 'WEBP', quality=80, method=6)
    else: q.save(o, 'JPEG', quality=82, optimize=True, progressive=True)
    t0 += os.path.getsize(p); t1 += os.path.getsize(o); n += 1
print(n, 'images ·', round(t0 / 1e6, 2), '→', round(t1 / 1e6, 2), 'Mo')
