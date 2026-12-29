# • Graphiste · LR6 · Découpe, dans la peinture d'origine des boutiques, les mannequins, les baskets et le tableau : ils gardent leur dessin, posés dans de vraies pièces
# usage : python decoupe.py assets/shopfront1.jpg <dossier de sortie>
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); O = sys.argv[2]; K = 684 / 1400
def coupe(n, x0, y0, x1, y1, up=4, gc=1, it=6, tenir=(), ote=()):   # coins relevés sur la vue agrandie (1400 px pour 684)
    a, b, c, d = [int(round(v)) for v in (340 + x0 * K, 60 + y0 * K, 340 + x1 * K, 60 + y1 * K)]
    I = cv2.resize(im[b:d, a:c], None, fx=up, fy=up, interpolation=cv2.INTER_LANCZOS4)
    if not gc: cv2.imwrite(f'{O}/{n}.png', I); return
    m = np.full(I.shape[:2], cv2.GC_PR_FGD, np.uint8); e = 3; m[:e] = m[:, :e] = m[:, -e:] = 0; m[-2:] = 0
    s = up * K
    for T, v in ((tenir, 1), (ote, 0)):
        for (p, q, r, t) in T: m[int((q - y0) * s):int((t - y0) * s), int((p - x0) * s):int((r - x0) * s)] = v
    cv2.grabCut(I, m, None, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_MASK)
    A = ((m == 1) | (m == 3)).astype(np.uint8) * 255; k, L, st, _ = cv2.connectedComponentsWithStats(A)
    if k > 1: A = (L == 1 + st[1:, 4].argmax()).astype(np.uint8) * 255
    A = cv2.GaussianBlur(cv2.erode(cv2.morphologyEx(A, cv2.MORPH_CLOSE, np.ones((5, 5))), np.ones((3, 3))), (0, 0), 1.6)
    cv2.imwrite(f'{O}/{n}.png', np.dstack([I, A]))
coupe('mannequin1', 78, 296, 228, 872, tenir=[(135, 312, 172, 365), (125, 400, 190, 620), (125, 620, 185, 850), (105, 400, 120, 560), (196, 420, 212, 580)], ote=[(78, 296, 120, 385), (185, 296, 228, 385), (78, 640, 96, 872), (216, 640, 228, 872)])
coupe('mannequin2', 492, 296, 660, 880, tenir=[(560, 315, 594, 375), (530, 410, 630, 480), (530, 500, 630, 840), (505, 440, 520, 590), (636, 420, 648, 520)], ote=[(492, 296, 545, 370), (610, 296, 660, 370), (492, 640, 515, 880), (644, 600, 660, 880)])
for i, b in enumerate([(1192, 294, 1260, 356), (1192, 384, 1268, 444), (1272, 366, 1358, 426), (1192, 472, 1264, 532), (1270, 468, 1356, 532), (1192, 566, 1266, 624), (1272, 576, 1360, 638), (888, 584, 998, 650)]): coupe('basket%d' % i, *b, up=6)
coupe('tableau', 976, 320, 1108, 522, gc=0)
# aucun emblème de marque sur les baskets : le dessin du flanc est fondu dans la couleur du cuir
for i in range(8):
    f = f'{O}/basket{i}.png'; I = cv2.imread(f, -1); h, w = I.shape[:2]; M = np.zeros((h, w), np.uint8)
    for cx in ((.56,) if i < 7 else (.32, .72)): cv2.ellipse(M, (int(w * cx), int(h * .60)), (int(w * (.30 if i < 7 else .16)), int(h * .17)), -12, 0, 360, 255, -1)
    B = cv2.medianBlur(I[:, :, :3], 61); W = cv2.GaussianBlur(M, (0, 0), 4)[..., None] / 255.; I[:, :, :3] = (I[:, :, :3] * (1 - W) + cv2.GaussianBlur(B, (0, 0), 9) * W).astype(np.uint8); cv2.imwrite(f, I)
