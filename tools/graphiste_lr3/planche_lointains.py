# • Graphiste · LR3 : assemble la planche des passants lointains (assets/lr3/lointains.webp, 1024 × 1024, 16 lignes de 64 px, 32 cases de 32 px par ligne)
#   lignes 0 à 10  : marche, un personnage par ligne (ordre de LR3.list), 8 directions × 4 images
#   lignes 11 à 13 : pose debout, 8 directions par personnage (case n° personnage × 8 + direction, rangées par 32)
#   lignes 14 et 15 : course de la joggeuse (pf6) puis de l'homme au sweat gris (pm4), 8 directions × 4 images
# usage : python3 planche_lointains.py marche.png debout.png course.png sortie.webp [qualité]
#   marche.png  = node atlas3.js marche.png 4 32 64 Walk_Loop 8 <les 11 modèles dans l'ordre de LR3.list>
#   debout.png  = node atlas3.js debout.png 1 32 64 Idle_Loop 8 <les 11 modèles>
#   course.png  = node atlas3.js course.png 4 32 64 Jog_Fwd_Loop 8 pf6.glb pm4.glb
import sys
import numpy as np
from scipy import ndimage
from PIL import Image
walk, idle, jog, out = sys.argv[1:5]; q = int(sys.argv[5]) if len(sys.argv) > 5 else 78
w = Image.open(walk).convert('RGBA'); i = Image.open(idle).convert('RGBA'); j = Image.open(jog).convert('RGBA')
n = w.height // 64; assert w.width == 1024 and n <= 11 and i.size == (256, n * 64) and j.size == (1024, 128), (w.size, i.size, j.size)
A = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0)); A.paste(w, (0, 0))
for r in range(n):
    for s in range(8):
        k = r * 8 + s; A.paste(i.crop((s * 32, r * 64, s * 32 + 32, r * 64 + 64)), ((k % 32) * 32, (11 + k // 32) * 64))
A.paste(j, (0, 14 * 64))
a = np.asarray(A).copy(); ok = a[..., 3] > 110
idx = ndimage.distance_transform_edt(~ok, return_distances=False, return_indices=True)
a[..., :3] = a[..., :3][idx[0], idx[1]]   # chaque pixel transparent prend la couleur du pixel opaque le plus proche : aucun liseré sombre, et une image qui se compresse bien
a[..., 3] = np.where(ok, 255, 0)          # transparence franche (le jeu coupe à 0,5) : la couche de transparence pèse 4 fois moins
Image.fromarray(a, 'RGBA').save(out, 'WEBP', quality=q, method=6, exact=True)
print(out, Image.open(out).size)
