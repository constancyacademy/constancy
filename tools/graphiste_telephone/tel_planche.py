#!/usr/bin/env python3
# • Graphiste · rendu sur téléphone : planche « avant | complet | allégé » dans 4 quartiers, de jour et de nuit (images de w11/tel/, prises par tel.py)
from PIL import Image, ImageDraw, ImageFont
import numpy as np, os, sys
D = '/home/user/t/w11/tel/'; OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/tel_planche.jpg'
def font(sz, bold=False):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
SP = [('centre', 'Centre'), ('maisons', 'Quartier des maisons'), ('est', 'Est'), ('sud', 'Sud')]; MO = [('jour', 'de jour'), ('nuit', 'de nuit')]
COL = [('A', 'Avant · Téléphone qui peine : La couleur disparaît'), ('B', 'Rendu complet'), ('C', 'Rendu allégé pour téléphone')]
im0 = Image.open(D + 'centre_jour_A.jpg'); cw = 600; chh = int(cw * im0.size[1] / im0.size[0]); M = 12; LH = 24; H0 = 92
W = M + 3 * (cw + M); H = H0 + len(SP) * len(MO) * (chh + LH + 6) + 40
B = Image.new('RGB', (W, H), (16, 16, 20)); d = ImageDraw.Draw(B)
d.text((M, 12), 'Rendu sur téléphone · Même image figée dans 3 états', font=font(28, True), fill=(255, 255, 255))
d.text((M, 50), 'Colonne 1 : Ce que Thomas a vu le 23.12 (la qualité automatique retirait toute la couleur) · Colonne 2 : Le rendu complet · Colonne 3 : Le rendu allégé, qui reste à tous les crans', font=font(15), fill=(200, 200, 210))
for c, (k, lab) in enumerate(COL): d.text((M + c * (cw + M), H0 - 22), lab, font=font(15, True), fill=(255, 255, 255))
y = H0; res = []
for sp, sl in SP:
    for mo, ml in MO:
        ims = {k: Image.open('%s%s_%s_%s.jpg' % (D, sp, mo, k)).convert('RGB') for k, _ in COL}
        a = {k: np.asarray(v, dtype=np.float32) for k, v in ims.items()}; eAB = np.abs(a['A'] - a['B']).mean(); eBC = np.abs(a['B'] - a['C']).mean(); res.append((sp, mo, eAB, eBC))
        d.text((M, y + 2), '%s, %s · Écart moyen avec le rendu complet : %.0f niveaux sur 255 avant, %.0f avec le rendu allégé' % (sl, ml, eAB, eBC), font=font(14), fill=(200, 200, 210))
        for c, (k, _) in enumerate(COL): B.paste(ims[k].resize((cw, chh), Image.LANCZOS), (M + c * (cw + M), y + LH))
        y += chh + LH + 6
d.text((M, H - 30), 'Captures au cloud, V310.322 en cours avec les scripts du rendu sur téléphone et de l\'appoint du halo. Rien n\'est en ligne.', font=font(14), fill=(200, 200, 210))
B.save(OUT, quality=88); print(B.size, OUT)
for r in res: print('%-8s %-5s avant %.1f · allégé %.1f' % r)
