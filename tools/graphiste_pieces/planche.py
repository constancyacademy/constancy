#!/usr/bin/env python3
# • Graphiste · Pièces photo [Découpe la planche de référence ChatGPT en 6 pièces : décor rebouché + premier plan détouré, une seule texture]
# python3 tools/graphiste_pieces/planche.py   →   assets/lr2/pieces.webp (haut : décors, bas : premiers plans avec leur transparence)
import os, sys, numpy as np, cv2
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, '../../assets/lr2'); C = 320
src = cv2.imread(os.path.join(H, 'reference.png'))
# premiers plans, points dans la case de 640 (y vers le bas) : bureau, réunion, salon, cuisine, chambre, salle à manger
P = [
 [[(0,300),(120,295),(120,385),(185,390),(200,360),(200,560),(110,560),(70,615),(0,615)], [(288,355),(375,355),(385,500),(285,500)], [(490,365),(530,370),(560,300),(640,295),(640,612),(600,612),(560,565),(495,560)]],
 [[(30,380),(125,365),(205,340),(230,362),(415,362),(445,342),(510,360),(620,380),(610,500),(615,635),(20,635)]],
 [[(0,340),(120,340),(180,345),(240,380),(235,470),(140,620),(0,635)], [(320,385),(395,385),(402,436),(438,436),(450,560),(270,560),(280,436),(318,436)], [(530,400),(640,380),(640,575),(530,560)]],
 [[(118,340),(532,340),(532,600),(118,600)], ],
 [[(155,290),(490,290),(500,375),(615,540),(600,585),(60,605),(30,560),(100,400),(155,380)]],
 [[(25,370),(130,365),(230,340),(270,285),(385,285),(400,320),(520,370),(630,370),(630,630),(25,630)]],
]
# suspensions : contour exact (case, points)
X = {3: [[(248,30),(253,30),(253,152),(248,152)], [(236,22),(265,22),(262,36),(240,36)], [(242,152),(259,152),(263,175),(280,192),(288,212),(284,217),(219,217),(215,212),(222,192),(239,175)], [(395,30),(400,30),(400,152),(395,152)], [(383,22),(411,22),(408,36),(387,36)], [(388,152),(405,152),(409,175),(426,192),(433,212),(430,217),(365,217),(361,212),(369,192),(385,175)]],
     5: [[(325,0),(330,0),(330,104),(325,104)], [(232,106),(328,101),(424,106),(424,182),(328,190),(232,182)]]}
def bouche(im, m):  # décor caché : interpolé en ligne entre les bords visibles
    o = im.astype(np.float32); xs = np.arange(im.shape[1])
    for y in range(im.shape[0]):
        k = m[y] == 0
        if k.any() and not k.all():
            for c in range(3): o[y, ~k, c] = np.interp(xs[~k], xs[k], cv2.blur(o[y:y + 1, :, c], (5, 1))[0][k])
    b = cv2.GaussianBlur(o, (0, 0), 1.6); n = np.random.default_rng(3).normal(0, 1.6, o.shape[:2])[..., None]
    w = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 1.2)[..., None]
    return np.clip(o * (1 - w) + (b + n) * w, 0, 255).astype(np.uint8)
def cell(i): return src[(i // 3) * 640:(i // 3) * 640 + 640, (i % 3) * 640:(i % 3) * 640 + 640].copy()
top = np.zeros((2 * C, 3 * C, 4), np.uint8); bot = top.copy(); prev = []
for i in range(6):
    im = cell(i)
    # coins arrondis de l'aperçu : recopier le bord
    if i in (0, 2, 3, 5):
        m = np.zeros((640, 640), np.uint8); r = 26; x = 0 if i in (0, 3) else 640; y = 0 if i < 3 else 640
        yy, xx = np.mgrid[0:640, 0:640]; cx = r if x == 0 else 640 - r; cy = r if y == 0 else 640 - r
        m[((abs(xx - x) < r) & (abs(yy - y) < r) & ((xx - cx) ** 2 + (yy - cy) ** 2 > (r - 4) ** 2))] = 255
        im = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
    big = np.zeros((640, 640), np.uint8)
    for p in P[i]: cv2.fillPoly(big, [np.array(p)], 1)
    gm = np.where(big > 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8)
    gm[cv2.erode(big, np.ones((61, 61), np.uint8)) > 0] = cv2.GC_FGD
    cv2.grabCut(im, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    fg = ((gm == 1) | (gm == 3)).astype(np.uint8); fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg); fg = np.isin(lab, [k for k in range(1, n) if st[k, 4] > 250]).astype(np.uint8)
    for p in X.get(i, []): cv2.fillPoly(fg, [np.array(p)], 1)
    e = 31 if i == 4 else 13; hole = cv2.dilate(fg, np.ones((e, e), np.uint8))
    small = cv2.resize(im, (320, 320), interpolation=cv2.INTER_AREA); hs = cv2.resize(hole, (320, 320), interpolation=cv2.INTER_NEAREST)
    bg = bouche(small, hs)
    if C != 320: bg = cv2.resize(bg, (C, C))
    a = cv2.resize(cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 0.8), (C, C), interpolation=cv2.INTER_AREA)
    f = cv2.resize(cv2.inpaint(im, cv2.dilate(1 - cv2.erode(fg, np.ones((3, 3), np.uint8)), np.ones((1, 1), np.uint8)) * (cv2.dilate(fg, np.ones((25, 25), np.uint8))), 3, cv2.INPAINT_TELEA), (C, C), interpolation=cv2.INTER_AREA)
    y, x = (i // 3) * C, (i % 3) * C
    top[y:y + C, x:x + C, :3] = bg; top[y:y + C, x:x + C, 3] = 255
    f[a <= 0.001] = f[a > 0.5].mean(0) if (a > 0.5).any() else 0
    bot[y:y + C, x:x + C, :3] = f; bot[y:y + C, x:x + C, 3] = (a * 255).round()
    v = im.copy(); v[fg == 0] = (200, 0, 200); prev.append(np.hstack([v, cv2.resize(bg, (640, 640))]))
os.makedirs(OUT, exist_ok=True)
t = np.vstack([top, bot]); rgba = cv2.cvtColor(t, cv2.COLOR_BGRA2RGBA)
Image.fromarray(rgba).save(os.path.join(OUT, 'pieces.webp'), quality=82, method=6, exact=True)
print(rgba.shape, os.path.getsize(os.path.join(OUT, 'pieces.webp')))
if len(sys.argv) > 1: cv2.imwrite(sys.argv[1], cv2.resize(np.vstack([np.hstack(prev[:3]), np.hstack(prev[3:])]), (1920, 640), interpolation=cv2.INTER_AREA))
