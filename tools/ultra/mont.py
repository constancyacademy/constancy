# montage : python3 mont.py sortie.mp4 | python3 mont.py --still N out.jpg
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
F = '/usr/share/fonts/opentype/inter/'
big = ImageFont.truetype(F + 'InterDisplay-Bold.otf', 64); small = ImageFont.truetype(F + 'Inter-Medium.otf', 30)
def ease(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
# position du volet (fraction de la largeur en Ultra, depuis la droite) : clés (seconde, valeur)
A = [(0, 0), (1.2, 0), (2.0, 1), (4.0, 1), (4.6, .5), (6.0, .5), (6.5, 1), (8, 1)]
B = [(0, 0), (0.7, 0), (1.4, 1), (8, 1)]
def val(K, t):
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * ease((t - a) / (b - a)) if b > a else y
    return K[-1][1]
SHOTS = [('f2', 210, A), ('fb2', 164, B), ('fc2', 150, B)]
def pill(txt, font, x, y, anchor, pad=(26, 14), alpha=135):
    L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L); b = d.textbbox((x, y), txt, font=font, anchor=anchor)
    r = (b[0] - pad[0], b[1] - pad[1], b[2] + pad[0], b[3] + pad[1]); d.rounded_rectangle(r, 22, fill=(8, 8, 18, alpha)); d.text((x, y), txt, font=font, fill=(255, 255, 255, 255), anchor=anchor)
    bb = tuple(int(v) for v in (r[0], r[1], r[2] + 2, r[3] + 2)); return L.crop(bb), bb[:2]
STD = pill('Standard', big, 222, 372, 'ls'); ULT = pill('Ultra', big, 858, 372, 'rs')
# les deux premières images de chaque prise, sans flou de mouvement, sont écartées (n + 3)
def note():
    f = ImageFont.truetype(F + 'Inter-SemiBold.otf', 37); L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L); d.rounded_rectangle((216, 408, 864, 534), 24, fill=(8, 8, 18, 150))
    d.text((540, 460), 'Rendu fabriqué image par image,', font=f, fill=(255, 255, 255, 255), anchor='ms'); d.text((540, 513), 'pas encore jouable', font=f, fill=(255, 255, 255, 255), anchor='ms'); return L.crop((216, 408, 865, 535)), (216, 408)
NOTE = note(); MASTER = '--master' in sys.argv
def frame(n):
    for d, c, K in SHOTS:
        if n < c: break
        n -= c
    v = val(K, n / FPS); i = '%04d.jpg' % (n + 3); x = round(W * (1 - v)); im = None
    if x > 0: im = Image.open(f'{d}/s{i}').convert('RGB'); im.paste(STD[0], STD[1], STD[0])
    if x < W:
        u = Image.open(f'{d}/u{i}').convert('RGB'); u.paste(ULT[0], ULT[1], ULT[0])
        if im is None: im = u
        else: im.paste(u.crop((x, 0, W, H)), (x, 0)); ImageDraw.Draw(im).rectangle((x - 3, 0, x + 2, H), fill=(255, 255, 255))
    im.paste(NOTE[0], NOTE[1], NOTE[0]); return im
def tob(n): return frame(n).tobytes()
if __name__ == '__main__':
    if sys.argv[1] == '--still': frame(int(sys.argv[2])).save(sys.argv[3], quality=92); sys.exit()
    from multiprocessing import Pool
    N = sum(s[1] for s in SHOTS)
    o = sys.argv[1]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'hqdn3d=1.5:1.5:3:3,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', sys.argv[2] if len(sys.argv) > 2 else '24', *([] if MASTER else ['-maxrate', '5M', '-bufsize', '7M']), '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-an', o], stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(tob, range(N), 4): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
