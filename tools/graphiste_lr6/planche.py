# • Graphiste · LR6 · Range les rendus de cafe.py et boutiques.py dans deux planches, 1024 × 2048 et 1024 × 1440 (coins et tailles repris tels quels dans tools/patch_graphiste_lr6.py)
# usage : python planche.py <dossier des rendus> <dossier de sortie> [dossier des vues de contrôle]
import sys, cv2, numpy as np
from PIL import Image, ImageFilter
R, O = sys.argv[1], sys.argv[2]
def bords(i):   # bouts des poutres du café, noirs dans le rendu : teinte du bois
    q = i.load()
    for a in range(i.width):
        for b in range(24):
            if max(q[a, b][:3]) < 40: q[a, b] = (62, 34, 20, 255)
def pose(A, n, x, y, w, h, plein=False):
    i = Image.open(f'{R}/{n}.png').convert('RGBA').resize((w, h), Image.LANCZOS)
    if plein: i.putalpha(255)
    if n in ('gauche', 'droite'): bords(i)
    if n.endswith('sol') or n.endswith('mur') or n == 'plafond':   # pieds de meubles et talons, noirs dans le rendu du sol : rebouchés
        v = np.array(i.convert('RGB')); m = cv2.dilate((v.max(2) < 26).astype(np.uint8), np.ones((3, 3))); i = Image.fromarray(cv2.inpaint(v, m, 4, cv2.INPAINT_TELEA)).convert('RGBA')
    A.paste(i, (x, y))
C = Image.new('RGBA', (1024, 2048), (0, 0, 0, 0)); B = Image.new('RGBA', (1024, 1440), (0, 0, 0, 0))
pose(C, 'fond', 0, 0, 512, 459, 1); pose(C, 'gauche', 512, 0, 512, 356, 1); pose(C, 'droite', 512, 356, 512, 356, 1)
pose(C, 'sol', 512, 712, 240, 310, 1); pose(C, 'plafond', 752, 712, 144, 186, 1); pose(C, 'lampeA', 896, 712, 128, 216)
pose(C, 'comptoir', 0, 459, 480, 320); pose(C, 'plante', 0, 779, 224, 224)
pose(B, 'luma_fond', 0, 0, 448, 402, 1); pose(B, 'sole_fond', 448, 0, 448, 402, 1); pose(B, 'luma_mur', 0, 402, 448, 312, 1); pose(B, 'sole_mur', 448, 402, 448, 312, 1)
pose(B, 'luma_plafond', 896, 0, 128, 165, 1); pose(B, 'luma_sol', 896, 165, 128, 165, 1); pose(B, 'sole_sol', 896, 330, 128, 165, 1); pose(B, 'luma_table', 896, 495, 120, 180)
pose(B, 'luma_vitrineL', 0, 1034, 292, 394); pose(B, 'luma_vitrineR', 292, 1034, 197, 394); pose(B, 'sole_socle', 489, 1034, 150, 309); pose(B, 'sole_pouf', 639, 1034, 170, 120); pose(B, 'sole_banc', 809, 1034, 190, 110); pose(B, 'luma_lustre', 639, 1154, 132, 181)
for f in range(8):
    pose(C, f'A{f}', f % 4 * 256, 1024 + f // 4 * 192, 256, 192); pose(C, f'B{f}', f % 4 * 256, 1408 + f // 4 * 192, 256, 192); pose(C, f'K{f}', f * 128, 1792, 128, 160)
    pose(B, f'luma_g{f}', f * 128, 714, 128, 160); pose(B, f'sole_g{f}', f * 128, 874, 128, 160)
def ecrire(A, nom, tel):
    # couleur étendue sous les bords transparents : pas de liseré noir dans les images réduites
    rgb = Image.new('RGB', A.size, (70, 45, 30)); al = A.getchannel('A')
    for r in (12, 5, 2):
        b = A.convert('RGBa').filter(ImageFilter.GaussianBlur(r)).convert('RGBA'); rgb.paste(b.convert('RGB'), (0, 0), b.getchannel('A').point(lambda v: min(255, v * 8)))
    rgb.paste(A.convert('RGB'), (0, 0), al.point(lambda v: 255 if v > 200 else v)); F = rgb.convert('RGBA'); F.putalpha(al)
    F.save(f'{O}/{nom}.webp', quality=82, alpha_quality=90, method=6, exact=True); F.resize(tel, Image.LANCZOS).save(f'{O}/{nom}_tel.webp', quality=78, alpha_quality=85, method=6, exact=True)
    if len(sys.argv) > 3: Image.alpha_composite(Image.new('RGBA', F.size, (90, 110, 130, 255)), F).convert('RGB').save(f'{sys.argv[3]}/{nom}.jpg', quality=85)
ecrire(C, 'cafe', (640, 1280)); ecrire(B, 'boutiques', (640, 900))
