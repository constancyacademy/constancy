#!/usr/bin/env python3
# • Graphiste · Matières répétables des habitacles [Cuir, tissu, noyer, carbone · 256 px]
# usage : python3 matieres.py DOSSIER_ASSETS [APERCU.jpg]
# Écrit tex_leather.jpg, tex_fabric.jpg, tex_walnut.jpg, tex_carbon.jpg : 256 × 256, répétables sur les 4 bords (tout est calculé en coordonnées périodiques).
# Cuir et tissu : gris clair neutre, à teinter par material.color. Noyer et carbone : dans leur teinte.
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

N = 256
rng = np.random.default_rng(2312)
Y, X = np.mgrid[0:N, 0:N].astype(np.float32)

def bruit(sigma, sy=None):
    """bruit lisse périodique, centré, écart-type 1"""
    a = rng.standard_normal((N, N)).astype(np.float32)
    a = ndi.gaussian_filter(a, (sy if sy is not None else sigma, sigma), mode="wrap")
    return (a - a.mean()) / (a.std() + 1e-9)

def relief(h, k, lx=-0.6, ly=-0.7):
    """éclairage d'une carte de hauteur périodique, lumière venant du haut à gauche"""
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 0.5 * k
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 0.5 * k
    n = 1.0 / np.sqrt(gx * gx + gy * gy + 1.0)
    return (-gx * lx - gy * ly + 1.0) * n          # 1 à plat

def sauve(rgb, path, q):
    Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(path, quality=q, optimize=True, subsampling=0)
    return os.path.getsize(path)

def cuir():
    # grain en cellules (Worley périodique) : F1 donne les bosses, F2 - F1 les plis entre les grains
    P = 1150; px = rng.uniform(0, N, P); py = rng.uniform(0, N, P)
    f1 = np.full((N, N), 1e9, np.float32); f2 = np.full((N, N), 1e9, np.float32)
    for x0, y0 in zip(px, py):
        dx = np.abs(X - x0); dx = np.minimum(dx, N - dx); dy = np.abs(Y - y0); dy = np.minimum(dy, N - dy)
        d = np.sqrt(dx * dx + dy * dy); m = d < f1
        f2 = np.where(m, f1, np.minimum(f2, d)); f1 = np.where(m, d, f1)
    pli = np.clip((f2 - f1) / 2.6, 0, 1)            # 0 dans le pli, 1 sur le grain
    h = ndi.gaussian_filter(pli ** 0.7, 0.8, mode="wrap") + 0.10 * bruit(1.2) + 0.25 * bruit(18)
    L = relief(h, 2.4)
    v = 206 + 46 * (L - 1.0) - 26 * (1 - np.clip(pli * 1.6, 0, 1)) ** 2 + 5 * bruit(26) + 1.5 * bruit(0.7)
    return np.dstack([v, v, v])

def tissu():
    # armure toile : fils de 4 px, un fil sur deux passe dessus · chaque fil est un petit cylindre, avec des fibres le long du fil
    p = 8; u = (X % p) / p; w = (Y % p) / p; ix = (X // (p / 2)).astype(int); iy = (Y // (p / 2)).astype(int)
    dessus = (ix + iy) % 2 == 0                      # vrai : fil de chaîne (vertical) visible
    a = ((X % (p / 2)) / (p / 2) - 0.5) * 2; b = ((Y % (p / 2)) / (p / 2) - 0.5) * 2
    rond_v = np.sqrt(np.clip(1 - a * a, 0, 1)) * np.sqrt(np.clip(1 - (b * 0.72) ** 2, 0, 1))
    rond_h = np.sqrt(np.clip(1 - b * b, 0, 1)) * np.sqrt(np.clip(1 - (a * 0.72) ** 2, 0, 1))
    h = np.where(dessus, rond_v, rond_h)
    fib = np.where(dessus, bruit(0.5, 3.0), bruit(3.0, 0.5))
    ir = 0.5 * bruit(0.9, 22) + 0.5 * bruit(22, 0.9) # irrégularité d'un fil à l'autre
    L = relief(h + 0.05 * fib, 1.5)
    v = 196 + 34 * (h - 0.62) + 28 * (L - 1.0) + 5.0 * fib + 5 * ir + 4 * bruit(30)
    return np.dstack([v, v, v])

def noyer():
    # fil du bois le long de Y : cernes = sinus d'une coordonnée déformée par un bruit très étiré, veines fines, pores sombres courts
    w1 = bruit(11, 90); w2 = bruit(4, 60); w3 = bruit(30, 60)
    t = X / N * 5.0 + 0.85 * w1 + 0.22 * w2
    c = 0.5 + 0.5 * np.sin(2 * np.pi * t)
    c = c ** 1.3
    veines = bruit(0.6, 26)                          # traits fins le long du fil
    pores = np.clip(bruit(0.5, 4.5) - 1.3, 0, None)
    v = 0.40 + 0.26 * c + 0.07 * veines + 0.05 * w3 + 0.03 * bruit(12, 4) - 0.22 * np.clip(pores, 0, 1)
    v = np.clip(v, 0, 1)
    a = np.array([44, 25, 15], np.float32); b = np.array([150, 98, 58], np.float32)
    rgb = a + (b - a) * v[..., None]
    rgb[..., 0] += 4 * w3; rgb[..., 1] += 1.5 * w3
    return rgb

def carbone():
    # sergé 2 × 2 : mèches de 8 px, chaque mèche passe sur 2 puis sous 2, décalée d'une mèche par rang · reflet en travers de la mèche, fibres le long
    t = 8; i = (X // t).astype(int); j = (Y // t).astype(int)
    chaine = ((i - j) % 4) < 2                       # vrai : mèche verticale dessus
    a = ((X % t) / t - 0.5) * 2; b = ((Y % t) / t - 0.5) * 2
    # la mèche visible court sur 2 cases : position le long de la mèche, de -1 à 1
    lv = (((Y + ((i % 4) * t)) % (2 * t)) / (2 * t) - 0.5) * 2
    lh = (((X + ((j % 4) * t)) % (2 * t)) / (2 * t) - 0.5) * 2
    arr_v = np.sqrt(np.clip(1 - a * a, 0, 1)); arr_h = np.sqrt(np.clip(1 - b * b, 0, 1))
    bombe_v = np.cos(lv * np.pi * 0.5) ; bombe_h = np.cos(lh * np.pi * 0.5)
    fv = bruit(0.45, 4.0); fh = bruit(4.0, 0.45)
    refl_v = np.exp(-((a + 0.25) ** 2) / 0.10) * (0.55 + 0.45 * bombe_v)
    refl_h = np.exp(-((b + 0.25) ** 2) / 0.10) * (0.55 + 0.45 * bombe_h)
    v = np.where(chaine, 30 + 20 * arr_v + 62 * refl_v + 5 * fv, 22 + 14 * arr_h + 30 * refl_h + 4 * fh)
    v = v + 2.0 * bruit(24)
    return np.dstack([v * 0.97, v * 0.99, v * 1.04])

if __name__ == "__main__":
    dst = sys.argv[1].rstrip("/")
    faits = []
    for nom, f, q in (("tex_leather", cuir, 84), ("tex_fabric", tissu, 80), ("tex_walnut", noyer, 86), ("tex_carbon", carbone, 82)):
        rgb = f(); p = "%s/%s.jpg" % (dst, nom); s = sauve(rgb, p, q); faits.append((nom, p))
        m = np.clip(rgb, 0, 255).reshape(-1, 3).mean(0)
        print(nom, s, "octets · teinte moyenne", [int(x) for x in m])
    if len(sys.argv) > 2:
        from PIL import ImageDraw, ImageFont
        S = Image.new("RGB", (4 * 512 + 5 * 10, 512 + 60), (16, 16, 20)); d = ImageDraw.Draw(S)
        try: fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        except Exception: fnt = ImageFont.load_default()
        for k, ((nom, p), lab) in enumerate(zip(faits, ("Cuir (gris neutre, à teinter)", "Tissu (gris neutre, à teinter)", "Noyer", "Carbone"))):
            im = Image.open(p).convert("RGB"); x = 10 + k * 522
            for a in range(2):
                for b in range(2): S.paste(im, (x + a * 256, 44 + b * 256))
            d.text((x, 12), lab + " · 2 × 2", fill=(255, 255, 255), font=fnt)
        S.save(sys.argv[2], quality=92)
