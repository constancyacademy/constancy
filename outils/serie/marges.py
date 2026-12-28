# Marges des formats verticaux (règle de Thomas du 28.12.2026) : aucun texte sous les boutons, le nom du compte ou la légende
# python3 marges.py <vidéo ou image> <sortie.jpg> [secondes…] : planche avec les zones interdites en rouge, à joindre au • Marketeur
import sys, subprocess, io
from PIL import Image, ImageDraw
W, H = 1080, 1920
G, D, HT, BAS = 192, W - 192, 288, H - 672   # gauche, droite, haut, bas : repère du • Gardien

def couper(texte, police, large=D - G - 16):
    """Coupe les lignes trop longues entre deux mots."""
    out = []
    for ligne in texte.split('\n'):
        mots, cur = ligne.split(' '), ''
        for m in mots:
            essai = (cur + ' ' + m).strip()
            if cur and police.getlength(essai) > large: out.append(cur); cur = m
            else: cur = essai
        out.append(cur)
    return out

def verifier(calque, nom=''):
    """Refuse un calque de texte (RGBA) qui déborde. Le flou de l'ombre n'est pas compté."""
    b = calque.getchannel('A').point(lambda v: 255 if v > 200 else 0).getbbox()
    if b and (b[0] < G or b[2] > D or b[1] < HT or b[3] > BAS):
        raise SystemExit(f'MARGES : « {nom} » déborde, boîte {b}, permis {(G, HT, D, BAS)}')

if __name__ == '__main__':
    src, sortie, temps = sys.argv[1], sys.argv[2], sys.argv[3:] or ['1']
    ims = []
    for t in temps:
        if src.endswith(('.png', '.jpg')): im = Image.open(src)
        else: im = Image.open(io.BytesIO(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', t, '-i', src, '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True, check=True).stdout))
        im = im.convert('RGBA').resize((W, H)); z = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(z)
        for r in ((0, 0, W, HT), (0, BAS, W, H), (0, HT, G, BAS), (D, HT, W, BAS)): d.rectangle(r, fill=(255, 40, 40, 90))
        ims.append(Image.alpha_composite(im, z).convert('RGB').resize((360, 640)))
        if src.endswith(('.png', '.jpg')): break
    p = Image.new('RGB', (370 * len(ims), 640))
    for i, im in enumerate(ims): p.paste(im, (370 * i, 0))
    p.save(sortie, quality=88)
