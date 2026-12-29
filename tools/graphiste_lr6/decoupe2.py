# • Graphiste · LR7 · Découpe, dans la peinture d'origine de la bande « Varente, Livoro, Alterra, Velox », les robes, les sacs, les montres et les baskets : ils gardent leur dessin, posés dans de vraies pièces
# usage : python decoupe2.py assets/shopfront2.jpg <dossier de sortie>
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); O = sys.argv[2]; OX = dict(V=40, L=295, A=545, X=790)
def coupe(n, b, x0, y0, x1, y1, tenir=(), ote=(), gc=1, up=6, it=6, clair=0):   # coins relevés sur la vitrine agrandie 4 fois (origine OX[b], 130)
    a, u, c, d = [int(round(v)) for v in (OX[b] + x0 / 4, 130 + y0 / 4, OX[b] + x1 / 4, 130 + y1 / 4)]
    I = cv2.resize(im[u:d, a:c], None, fx=up, fy=up, interpolation=cv2.INTER_LANCZOS4)
    if not gc: cv2.imwrite(f'{O}/{n}.png', I); return
    m = np.full(I.shape[:2], cv2.GC_PR_FGD, np.uint8); e = 3; m[:e] = m[:, :e] = m[:, -e:] = 0; s = up / 4
    for T, v in ((tenir, 1), (ote, 0)):
        for (p, q, r, t) in T: m[int((q - y0) * s):int((t - y0) * s), int((p - x0) * s):int((r - x0) * s)] = v
    cv2.grabCut(I, m, None, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_MASK)
    A = ((m == 1) | (m == 3)).astype(np.uint8) * 255; k, L, st, _ = cv2.connectedComponentsWithStats(A)
    if k > 1: A = (L == 1 + st[1:, 4].argmax()).astype(np.uint8) * 255
    A = cv2.GaussianBlur(cv2.erode(cv2.morphologyEx(A, cv2.MORPH_CLOSE, np.ones((5, 5))), np.ones((3, 3))), (0, 0), 1.6); cv2.imwrite(f'{O}/{n}.png', np.dstack([I, A]))
coupe('robe1', 'V', 170, 484, 450, 1284, tenir=[(305, 500, 350, 545), (270, 570, 390, 700), (265, 740, 370, 900), (260, 900, 360, 1180), (380, 900, 408, 1180), (230, 1150, 310, 1250), (404, 700, 420, 850)], ote=[(170, 484, 240, 900), (420, 484, 450, 840), (440, 900, 450, 1140)])
coupe('robe2', 'V', 412, 484, 664, 1284, tenir=[(530, 500, 565, 545), (490, 600, 610, 760), (480, 760, 610, 1000), (470, 1000, 612, 1240), (614, 600, 628, 800)], ote=[(412, 484, 462, 1000), (640, 484, 664, 1200)])
coupe('sac1', 'L', 318, 350, 626, 580, tenir=[(345, 440, 600, 560)], ote=[(452, 385, 505, 425)])
coupe('sac2', 'L', 184, 628, 440, 842, tenir=[(205, 715, 420, 825)], ote=[(290, 665, 345, 698)])
coupe('sac3', 'L', 468, 636, 660, 838, tenir=[(495, 715, 640, 770), (490, 770, 580, 826)], ote=[(545, 665, 588, 705)])
coupe('sac4', 'L', 528, 768, 716, 950, tenir=[(548, 850, 694, 935)], ote=[(605, 800, 640, 838)])
coupe('sac5', 'L', 122, 900, 370, 1134, tenir=[(145, 995, 345, 1118)], ote=[(215, 930, 275, 980)])
coupe('panneau', 'A', 268, 358, 552, 846, gc=0)
coupe('marbreV', 'L', 84, 1180, 712, 1283, gc=0); coupe('marbreL', 'L', 84, 1140, 712, 1360, gc=0); coupe('marbreA', 'A', 56, 1114, 720, 1366, gc=0)
for i, (a, b) in enumerate([(108, 196), (290, 376), (454, 536), (602, 684)]): coupe('montre%d' % i, 'A', a, 866, b, 992, tenir=[((a + b) // 2 - 22, 890, (a + b) // 2 + 22, 935), ((a + b) // 2 - 12, 945, (a + b) // 2 + 12, 972)])
for i, b in enumerate([(238, 408, 490, 514), (238, 590, 494, 698), (234, 766, 502, 894), (240, 968, 492, 1088)]):
    w = b[2] - b[0]; h = b[3] - b[1]; coupe('velox%d' % i, 'X', *b, tenir=[(b[0] + int(w * .2), b[1] + int(h * .62), b[0] + int(w * .85), b[1] + int(h * .86))])
# aucun emblème ni marque : le dessin du flanc des baskets et le texte du cadran sont fondus dans la matière
for i in range(4):
    f = f'{O}/velox{i}.png'; I = cv2.imread(f, -1); h, w = I.shape[:2]; M = np.zeros((h, w), np.uint8); cv2.ellipse(M, (int(w * .58), int(h * .56)), (int(w * .15), int(h * .15)), -8, 0, 360, 255, -1)
    B = cv2.GaussianBlur(cv2.medianBlur(I[:, :, :3], 71), (0, 0), 9); W = cv2.GaussianBlur(M, (0, 0), 4)[..., None] / 255.; I[:, :, :3] = (I[:, :, :3] * (1 - W) + B * W).astype(np.uint8); cv2.imwrite(f, I)
f = f'{O}/panneau.png'; I = cv2.imread(f); h, w = I.shape[:2]; M = np.zeros((h, w), np.uint8); cv2.ellipse(M, (int(w * .50), int(h * .375)), (int(w * .10), int(h * .045)), 0, 0, 360, 255, -1); cv2.imwrite(f, cv2.inpaint(I, M, 9, cv2.INPAINT_TELEA))
