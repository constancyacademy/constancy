#!/usr/bin/env python3
# • Graphiste · Pièces photo [Découpe les 3 planches de référence ChatGPT en 18 pièces : décor rebouché + premier plan détouré, une seule texture]
# python3 tools/graphiste_pieces/planche.py [aperçu.jpg]   →   assets/lr2/pieces.webp (ordinateur, cases de 256) et assets/lr2/pieces_tel.webp (téléphone, cases de 192)
# Grille de 6 × 6 : les 3 rangées du haut sont les décors, les 3 du bas les premiers plans avec leur transparence, dans le même ordre.
# Toutes les pièces sont recadrées sur le même mur du fond (R) et sur la même clarté : le shader n'a aucun réglage par pièce à lire.
# Ordre : 0 à 5 lieux de travail, 6 à 11 pièces communes, 12 à 17 logements. Une façade de bureaux prend 0 à 11, une façade de logements 6 à 17.
import os, sys, numpy as np, cv2
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, '../../assets/lr2'); N = 640
R = (0.16, 0.25, 0.68, 0.53)   # mur du fond commun : gauche, bas, largeur, hauteur (y vers le haut), repris par LR2P_ROOM
box = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
disc = lambda x, y, r: [(int(x + r * np.cos(t)), int(y + r * np.sin(t))) for t in np.linspace(0, 6.28, 25)]
# planche, case, mur du fond (gauche, haut, droite, bas en points, y vers le bas), premiers plans à détourer, contours exacts (suspensions)
W = lambda x, y, w, h: (x * 640, (1 - y - h) * 640, (x + w) * 640, (1 - y) * 640)
P = [
 ('réunion', 1, 1, W(0.106, 0.289, 0.789, 0.474), [[(30,380),(125,365),(205,340),(230,362),(415,362),(445,342),(510,360),(620,380),(610,500),(615,635),(20,635)]], []),
 ('plateau', 2, 0, (148, 195, 515, 438), [[(0,325),(190,325),(262,365),(272,482),(240,522),(205,612),(75,640),(0,640)], [(640,325),(485,325),(412,365),(402,482),(425,522),(460,612),(590,640),(640,640)]], []),
 ('hall', 2, 1, (55, 141, 582, 472), [box(78,402,560,558)], [[(58,325),(70,285),(125,250),(180,255),(238,312),(215,355),(178,365),(172,408),(122,408),(115,365),(80,350)], [(449,356),(455,335),(484,325),(512,335),(519,356),(497,358),(497,410),(474,410),(474,358)], box(288,371,363,406), [(212,212),(230,198),(320,192),(412,198),(432,212),(432,234),(410,244),(320,248),(232,244),(212,234)], box(296,40,300,196), box(342,40,346,196), box(292,22,352,42)]),
 ('architecte', 2, 2, (62, 129, 574, 523), [box(172,362,468,592), box(172,264,284,410)], [[(290,476),(367,476),(367,492),(352,494),(376,616),(364,616),(345,500),(333,500),(333,628),(322,628),(322,500),(312,500),(292,616),(279,616),(303,494),(290,492)]]),
 ('direction', 2, 3, (70, 109, 580, 474), [box(88,392,566,580), box(276,297,384,400)], [[(126,280),(205,280),(213,337),(172,338),(172,398),(187,412),(145,412),(160,398),(160,338),(117,337)], [(448,370),(455,345),(490,336),(528,350),(526,378),(505,385),(510,412),(470,412),(470,380)]]),
 ('pause', 2, 4, (69, 96, 568, 490), [box(56,383,524,604), box(100,420,500,610)], [[(266,352),(292,337),(322,345),(322,368),(316,395),(280,395),(278,370)], disc(181,135,31), disc(321,135,31), disc(465,135,31), box(179,4,183,106), box(319,4,323,106), box(463,4,467,106)]),
 ('bureau', 1, 0, W(0.188, 0.242, 0.651, 0.533), [[(0,300),(120,295),(120,385),(185,390),(200,360),(200,560),(110,560),(70,615),(0,615)], [(288,355),(375,355),(385,500),(285,500)], [(490,365),(530,370),(560,300),(640,295),(640,612),(600,612),(560,565),(495,560)]], []),
 ('sport', 2, 5, (82, 124, 555, 453), [], [[(52,246),(72,243),(95,295),(125,298),(208,304),(208,318),(145,322),(112,425),(312,428),(314,474),(40,486),(36,470),(60,440),(95,318),(50,262)], [(461,418),(478,416),(580,456),(578,480),(540,486),(542,538),(608,540),(606,560),(482,560),(484,540),(524,538),(508,470),(518,486),(444,500),(442,488),(480,478),(488,458),(462,432)]]),
 ('salon', 1, 2, W(0.177, 0.312, 0.714, 0.488), [[(0,340),(120,340),(180,345),(240,380),(235,470),(140,620),(0,635)], [(320,385),(395,385),(402,436),(438,436),(450,560),(270,560),(280,436),(318,436)], [(530,400),(640,380),(640,575),(530,560)]], []),
 ('salle à manger', 1, 5, W(0.091, 0.25, 0.831, 0.641), [[(25,370),(130,365),(230,340),(270,285),(385,285),(400,320),(520,370),(630,370),(630,630),(25,630)]], [[(325,0),(330,0),(330,104),(325,104)], [(232,106),(328,101),(424,106),(424,182),(328,190),(232,182)]]),
 ('bibliothèque', 3, 2, (134, 139, 508, 480), [], [[(366,352),(390,346),(470,348),(494,358),(500,380),(494,408),(500,440),(500,540),(440,556),(366,548),(362,486),(318,474),(290,474),(284,428),(300,412),(358,410)], [(212,482),(290,474),(360,482),(364,550),(356,566),(340,568),(310,584),(222,570),(210,545)]]),
 ('loft', 3, 5, (65, 106, 586, 495), [[(196,330),(240,225),(312,205),(400,250),(426,350),(405,498),(330,498),(210,430)], box(428,376,522,540)], [box(312,14,318,212)]),
 ('cuisine', 1, 3, W(0.262, 0.234, 0.632, 0.571), [[(118,340),(532,340),(532,600),(118,600)]], [[(248,30),(253,30),(253,152),(248,152)], [(236,22),(265,22),(262,36),(240,36)], [(242,152),(259,152),(263,175),(280,192),(288,212),(284,217),(219,217),(215,212),(222,192),(239,175)], [(395,30),(400,30),(400,152),(395,152)], [(383,22),(411,22),(408,36),(387,36)], [(388,152),(405,152),(409,175),(426,192),(433,212),(430,217),(365,217),(361,212),(369,192),(385,175)]]),
 ('chambre', 1, 4, W(0.078, 0.266, 0.847, 0.625), [[(155,290),(490,290),(500,375),(615,540),(600,585),(60,605),(30,560),(100,400),(155,380)]], []),
 ('cheminée', 3, 0, (111, 119, 571, 486), [[(0,355),(170,355),(232,390),(232,520),(150,640),(0,640)], box(276,434,538,612)], []),
 ('enfant', 3, 1, (95, 117, 538, 491), [], []),
 ('musique', 3, 3, (61, 92, 580, 523), [box(504,400,618,572)], [box(224,448,430,476), box(229,476,425,496), box(229,496,241,586), box(413,496,425,586), box(553,288,576,410)]),
 ('cuisine blanche', 3, 4, (40, 101, 591, 515), [box(68,390,240,632), box(150,372,492,614), box(398,390,566,632)], [[(260,216),(266,190),(290,160),(310,152),(312,138),(330,138),(332,152),(354,160),(376,190),(382,216),(370,223),(320,226),(272,223)], box(319,8,323,140)]),
]
src = {k: cv2.imread(os.path.join(H, 'reference%d.png' % k)) for k in (1, 2, 3)}
def bouche(im, m):  # décor caché : interpolé en ligne entre les bords visibles
    o = im.astype(np.float32); xs = np.arange(im.shape[1])
    for y in range(im.shape[0]):
        k = m[y] == 0
        if k.any() and not k.all():
            for c in range(3): o[y, ~k, c] = np.interp(xs[~k], xs[k], cv2.blur(o[y:y + 1, :, c], (5, 1))[0][k])
    b = cv2.GaussianBlur(o, (0, 0), 2.6); n = np.random.default_rng(3).normal(0, 1.6, o.shape[:2])[..., None]
    w = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 2)[..., None]
    return np.clip(o * (1 - w) + (b + n) * w, 0, 255)
def decor(im, wall, C):  # chaque point de la case : quelle face de la pièce, à quelle profondeur, puis où la lire dans la photo
    S = C * 2; v, u = (np.mgrid[0:S, 0:S] + 0.5) / S; v = 1 - v; x0, y0, w, h = R; x1, y1 = x0 + w, y0 + h
    wz = np.minimum(1, np.minimum(np.minimum(u / x0, (1 - u) / (1 - x1)), np.minimum(v / y0, (1 - v) / (1 - y1))))
    hx = (u - wz * x0) / (1 - wz + wz * w); hy = (v - wz * y0) / (1 - wz + wz * h)
    a, t, c, b = [k / N for k in wall]; X = (1 - wz) * hx + wz * (a + hx * (c - a)); Y = (1 - wz) * hy + wz * ((1 - b) + hy * (b - t))
    return cv2.resize(cv2.remap(im.astype(np.float32), (X * N - 0.5).astype(np.float32), ((1 - Y) * N - 0.5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), (C, C), interpolation=cv2.INTER_AREA)
def plan(im, wall, C):  # premier plan : le plan à mi-profondeur remplit toute la case
    a, t, c, b = [k / N for k in wall]; g, d, o, u = a / 2 * N, (1 + c) / 2 * N, t / 2 * N, (1 + b) / 2 * N
    M = cv2.getAffineTransform(np.float32([[g, o], [d, o], [g, u]]), np.float32([[0, 0], [C * 2, 0], [0, C * 2]]))
    return cv2.resize(cv2.warpAffine(im, M, (C * 2, C * 2), flags=cv2.INTER_LINEAR), (C, C), interpolation=cv2.INTER_AREA)
def clair(x, g):  # clarté commune, hautes lumières adoucies
    y = x / 255.0 * g; return np.where(y > 0.75, 0.75 + 0.25 * (1 - np.exp(-(y - 0.75) / 0.25)), y) * 255
rooms = []; prev = []
for name, sh, k, wall, polys, exact in P:
    im = src[sh][(k // 3) * N:(k // 3) * N + N, (k % 3) * N:(k % 3) * N + N].copy()
    if k in (0, 2, 3, 5):   # coins arrondis de l'aperçu
        m = np.zeros((N, N), np.uint8); r = 26; x = 0 if k in (0, 3) else N; y = 0 if k < 3 else N; yy, xx = np.mgrid[0:N, 0:N]; cx = r if x == 0 else N - r; cy = r if y == 0 else N - r
        m[(abs(xx - x) < r) & (abs(yy - y) < r) & ((xx - cx) ** 2 + (yy - cy) ** 2 > (r - 4) ** 2)] = 255; im = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
    big = np.zeros((N, N), np.uint8); sure = big.copy()
    for p in polys:
        one = np.zeros((N, N), np.uint8); cv2.fillPoly(one, [np.array(p)], 1); big |= one
        x, y, w, h = cv2.boundingRect(np.array(p)); e = max(9, int(min(w, h) * 0.32)) | 1; sure |= cv2.erode(one, np.ones((e, e), np.uint8))
    gm = np.where(big > 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8)
    if name not in ('plateau', 'bibliothèque', 'cuisine blanche', 'architecte', 'hall', 'direction', 'musique', 'pause', 'sport'): gm[sure > 0] = cv2.GC_FGD
    if polys: cv2.setRNGSeed(1); cv2.grabCut(im, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    fg = ((gm == 1) | (gm == 3)).astype(np.uint8); fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg); fg = np.isin(lab, [q for q in range(1, n) if st[q, 4] > 250]).astype(np.uint8)
    for p in exact: cv2.fillPoly(fg, [np.array(p)], 1)
    e = 31 if name == 'chambre' else 13; bg = bouche(im, cv2.dilate(fg, np.ones((e, e), np.uint8)))
    ring = cv2.dilate(fg, np.ones((25, 25), np.uint8)) & (1 - cv2.erode(fg, np.ones((3, 3), np.uint8))); f = cv2.inpaint(im, ring, 3, cv2.INPAINT_TELEA)
    rooms.append((name, wall, im, bg, f, cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 0.8)))
    v = im.copy(); v[fg == 0] = (200, 0, 200); prev.append(cv2.resize(np.hstack([v, bg.astype(np.uint8)]), (640, 320), interpolation=cv2.INTER_AREA))
lum = np.array([cv2.cvtColor(r[2], cv2.COLOR_BGR2GRAY).mean() for r in rooms]); G = np.clip(78 / lum, 0.97, 2.1)
print([(r[0], round(float(l)), round(float(g), 2)) for r, l, g in zip(rooms, lum, G)])
os.makedirs(OUT, exist_ok=True)
for fn, C, q in (('pieces.webp', 256, 80), ('pieces_tel.webp', 192, 76)):
    t = np.zeros((6 * C, 6 * C, 4), np.uint8)
    for i, (name, wall, im, bg, f, a) in enumerate(rooms):
        y, x = (i // 6) * C, (i % 6) * C; t[y:y + C, x:x + C, :3] = clair(decor(bg, wall, C), G[i]); t[y:y + C, x:x + C, 3] = 255
        A = np.clip(plan(a, wall, C), 0, 1); F = clair(plan(f, wall, C), G[i]); F[A <= 0.001] = F[A > 0.5].mean(0) if (A > 0.5).any() else 0
        A[[0, -1]] = 0; A[:, [0, -1]] = 0; y += 3 * C; t[y:y + C, x:x + C, :3] = F; t[y:y + C, x:x + C, 3] = (A * 255).round()
    Image.fromarray(cv2.cvtColor(t, cv2.COLOR_BGRA2RGBA)).save(os.path.join(OUT, fn), quality=q, method=6, exact=True); print(fn, t.shape, os.path.getsize(os.path.join(OUT, fn)))
if len(sys.argv) > 1: cv2.imwrite(sys.argv[1], np.vstack([np.hstack(prev[i:i + 3]) for i in range(0, 18, 3)]))
