#!/usr/bin/env python3
# • Graphiste · LR3 passants réalistes [Planche avant et après, sur la même image figée]
# usage : python3 planche.py DOSSIER_DES_CAPTURES SORTIE.jpg   (captures faites par lr3fige.py : <nom>_avant.jpg et <nom>_apres.jpg)
import sys
from PIL import Image, ImageDraw, ImageFont

src, out = sys.argv[1].rstrip("/"), sys.argv[2]
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F = ImageFont.truetype(B, 24); f = ImageFont.truetype(R, 14); fb = ImageFont.truetype(B, 15); fn = ImageFont.truetype(R, 16)
pairs = [("enfant_main", "Enfant tenu par la main"), ("enfant_trottoir", "Le même trottoir, de plus loin"),
         ("bebe_bebe", "Un bébé porté contre soi"), ("bebe_trottoir", "Le même trottoir, de plus loin"),
         ("nuit_verre", "De nuit, un bébé porté contre soi")]
w, h, pad, gap = 620, 348, 8, 8
W = pad * 2 + 4 * w + 3 * gap; top = 78; rowh = h + 32
rows = (len(pairs) + 1) // 2
S = Image.new("RGB", (W, top + rows * rowh + 10), (16, 16, 20)); d = ImageDraw.Draw(S)
d.text((pad, 8), "Passants réalistes [LR3] · Même image figée, avant et après", fill=(255, 255, 255), font=F)
d.text((pad, 44), "À gauche de chaque paire : Les passants du jeu. À droite : Les mêmes, habillés des personnages 3D (gestes, vêtements d'hiver, enfants à leur taille).", fill=(200, 200, 208), font=f)
for k, (name, lab) in enumerate(pairs):
    x = pad + (k % 2) * 2 * (w + gap); y = top + (k // 2) * rowh
    d.text((x, y), lab, fill=(255, 255, 255), font=fb)
    for j, s in enumerate(("avant", "apres")):
        im = Image.open("%s/%s_%s.jpg" % (src, name, s)).convert("RGB").resize((w, h), Image.LANCZOS)
        S.paste(im, (x + j * (w + gap), y + 22))
if len(pairs) % 2:
    x = pad + 2 * (w + gap); y = top + (rows - 1) * rowh + 30
    for i, t in enumerate(["11 personnages 3D : 5 hommes, 3 femmes, 2 personnes âgées, 1 enfant.",
                           "Coupé sur téléphone. Témoin ?lr3=0 sur ordinateur.",
                           "Limite connue : Le bébé est posé devant le parent, ses bras ne le tiennent pas encore.",
                           "Non mesuré sur l'iMac : Pour la première mise à jour, pas pour la V310.322.",
                           "Captures au cloud sur la V310.322 en cours. Rien n'est en ligne."]):
        d.text((x, y + i * 26), t, fill=(200, 200, 208), font=fn)
S.save(out, quality=88); print(S.size)
