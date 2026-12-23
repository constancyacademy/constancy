# • Graphiste · LR1 : textures de relief des bandes de vitrines (profondeur des objets, masque des objets, masque de la vitre) et décor reconstruit derrière les objets
# Modèle : chaque boutique est une pièce en boîte vue par une caméra de référence à z0 devant la vitre (perspective de la peinture). Profondeurs en hauteurs de bande.
import numpy as np, cv2, json, sys
from PIL import Image
A = '/home/user/constancy/assets/'; OUT = '/home/user/t/w10/tex/'
Z0 = 1.6; ZMAX = 1.6
NEAR = 0.38
K = 3; F = [0.05 + 0.13 * k for k in range(K)]   # mêmes valeurs que dans le shader (tools/graphiste_lr1.js)
CFG = {
 'shopfront1': { 'dF': 4.14, 'gy': (146, 501), 'cy': 280, 'yf': 500, 'yc': 118,
   'shops': [ { 'x': (7, 303), 's': (0, 334), 'D': 1.30, 'dB': 0.07 }, { 'x': (365, 664), 's': (334, 694.5), 'D': 1.30, 'dB': 0.08 }, { 'x': (725, 1017), 's': (694.5, 1024), 'D': 1.20, 'dB': 0.05 } ] },
 'shopfront2': { 'dF': 2.56, 'gy': (142, 481), 'cy': 290, 'yf': 480, 'yc': 120,
   'shops': [ { 'x': (49, 234), 's': (41, 242), 'D': 0.75, 'dB': 1.80 }, { 'x': (302, 483), 's': (294, 491), 'D': 0.45, 'dB': 1.55 }, { 'x': (550, 731), 's': (542, 739), 'D': 0.40, 'dB': 2.05 }, { 'x': (798, 975), 's': (790, 983), 'D': 0.45, 'dB': 2.02 } ] } }
def run(name):
    c = CFG[name]; img = cv2.imread(A + name + '.jpg'); night = cv2.imread(A + name + '_night.jpg'); H, W = img.shape[:2]
    d = np.load(f'/home/user/t/w10/disp_{name}.npy').astype(np.float32); d = cv2.resize(d, (W, H), interpolation=cv2.INTER_LINEAR)
    lum = img.max(axis=2).astype(np.float32)
    inside = np.zeros((H, W), bool); Z = np.full((H, W), ZMAX, np.float32); Zs = np.full((H, W), ZMAX, np.float32); fg = np.zeros((H, W), bool)
    y0, y1 = c['gy']; q = W / H   # largeur du motif en hauteurs de bande
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for sh in c['shops']:
        x0, x1 = sh['x']; D = sh['D']; r = np.zeros((H, W), bool); r[y0 + 2:y1 - 1, x0 + 2:x1 - 1] = True
        # montants et traverses : colonnes (ou lignes) presque entièrement sombres dans le rectangle de la vitre
        sub = lum[y0:y1, x0:x1] < 62; cols = sub.mean(axis=0) > 0.80; rows = sub.mean(axis=1) > 0.80
        bars = np.zeros((H, W), bool); bars[y0:y1, x0:x1] = cols[None, :] | rows[:, None]
        bars = cv2.dilate(bars.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        ins = r & ~bars; inside |= ins
        # profondeur métrique : disparité affine en 1 / (z0 + Z), calée sur le cadre (Z = 0) et le fond (Z = D)
        s = (c['dF'] - sh['dB']) / (1 / Z0 - 1 / (Z0 + D)); t = c['dF'] - s / Z0
        z = s / np.maximum(d - t, 1e-3) - Z0; z = np.clip(z, 0.0, D)
        # coque de la pièce le long du rayon de référence (caméra en face du centre de la vitre, à hauteur d'œil cy)
        cx = (x0 + x1) / 2; cy = c['cy']; pu = (xx - cx) / H; pv = (cy - yy) / H     # écarts en hauteurs de bande (v vers le haut)
        yf = (cy - c['yf']) / H; yc = (cy - c['yc']) / H; xl = (sh['s'][0] - cx) / H; xr = (sh['s'][1] - cx) / H
        with np.errstate(divide='ignore', invalid='ignore'):
            zf = np.where(pv < -1e-4, Z0 * (yf / pv - 1), 1e9); zc = np.where(pv > 1e-4, Z0 * (yc / pv - 1), 1e9)
            zl = np.where(pu < -1e-4, Z0 * (xl / pu - 1), 1e9); zr = np.where(pu > 1e-4, Z0 * (xr / pu - 1), 1e9)
        zs = np.minimum(np.minimum(np.minimum(zf, zc), np.minimum(zl, zr)), D); zs = np.clip(zs, 0, D)
        f = ins & (z < 0.72 * zs - 0.02) & (z < NEAR * D)   # seuls les objets proches de la vitre deviennent des plaques : étagères, affiches et tables du fond restent peintes sur le fond de la pièce, nettes, sans zone à reboucher
        Z = np.where(ins, z, Z); Zs = np.where(ins, zs, Zs); fg |= f; sh['_c'] = (cx, cy)
    k5 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    fgm = cv2.morphologyEx(fg.astype(np.uint8) * 255, cv2.MORPH_OPEN, k5); fgm = cv2.morphologyEx(fgm, cv2.MORPH_CLOSE, k5)
    fgb = fgm > 127
    # COUCHES : chaque objet devient une plaque plane à l'une des K profondeurs (fractions F de la profondeur de sa pièce).
    # Le shader teste les K plans dans l'ordre, sans marche ni bruit : K lectures au plus, silhouettes nettes.
    L = np.zeros((H, W), np.uint8); one3 = np.ones((3, 3), np.uint8)
    for sh in c['shops']:
        x0, x1 = sh['x']; D = sh['D']; sl = (slice(y0, y1), slice(x0, x1))
        zq = cv2.medianBlur(np.ascontiguousarray((Z[sl] / D).astype(np.float32)), 5); m = fgb[sl]
        gx = cv2.Sobel(zq, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(zq, cv2.CV_32F, 0, 1, ksize=3) / 8
        edge = np.hypot(gx, gy) * 3 > 0.10
        comp = (m & ~edge).astype(np.uint8); n, lab, stats, _ = cv2.connectedComponentsWithStats(comp, connectivity=4)
        wm = m.astype(np.float32); zl = cv2.GaussianBlur(zq * wm, (0, 0), 4) / np.maximum(cv2.GaussianBlur(wm, (0, 0), 4), 1e-3)   # profondeur lissée dans le masque : les couches point par point ont des bords réguliers
        px = np.clip(np.round((zl - F[0]) / (F[1] - F[0])), 0, K - 1).astype(np.uint8) + 1     # couche point par point
        Ls = np.zeros(zq.shape, np.uint8); order = np.argsort(lab, axis=None); labs = lab.ravel()[order]; cuts = np.searchsorted(labs, np.arange(1, n + 1))
        zr = zq.ravel(); pr = px.ravel(); Lr = Ls.ravel()
        for i in range(1, n):
            idx = order[cuts[i - 1]:cuts[i]]
            if idx.size < 12: continue
            v = zr[idx]; lo, hi = np.percentile(v, [5, 95])
            if hi - lo > 1.5 * (F[1] - F[0]) and idx.size > 400: Lr[idx] = pr[idx]
            else: Lr[idx] = int(np.clip(round((float(np.median(v)) - F[0]) / (F[1] - F[0])), 0, K - 1)) + 1
        Lf = np.where(Ls > 0, Ls, 255).astype(np.uint8)
        for _ in range(8): Lf = np.where((Lf == 255) & m, cv2.erode(Lf, one3), Lf)        # bords de coupe : la couche la plus proche de la vitre parmi les voisines
        Lf = np.where((Lf == 255) & m, px, Lf)
        Lf = np.where(m, Lf, 0).astype(np.uint8)
        for ks in (9, 9):                                                                   # vote majoritaire : plus de grain ni d'îlots entre deux couches
            best = np.zeros(Lf.shape, np.float32); out = Lf.copy()
            for k in range(1, K + 1):
                v = cv2.blur((Lf == k).astype(np.float32), (ks, ks)); up = v > best; out = np.where(up, k, out); best = np.maximum(best, v)
            Lf = np.where(m, out, 0).astype(np.uint8)
        Lf = np.where(m & (Lf > 0), Lf, 255).astype(np.uint8)
        near = cv2.erode(Lf, np.ones((5, 5), np.uint8)); gap = m & (near.astype(np.int16) < Lf.astype(np.int16) - 1)   # liseré de 2 points retiré à la couche du fond là où elle touche une couche plus proche d'au moins 2 rangs (entre deux rangs voisins, le filtrage ne peut tomber sur aucune autre couche)
        Lf = np.where(gap, 255, Lf)
        L[sl] = np.where(Lf < 255, Lf, 0)
    obj = L > 0
    Lk = np.where(obj, L, 255).astype(np.uint8)
    for _ in range(10): Lk = np.where(Lk == 255, cv2.erode(Lk, one3), Lk)                   # profondeur prolongée hors des plaques : le filtrage ne tire pas les bords
    rel = np.zeros((H, W, 3), np.uint8)
    rel[..., 2] = np.where(Lk < 255, Lk.astype(np.int32) * 32, 255).astype(np.uint8)        # OpenCV : BGR → R = 32 × numéro de couche (1 à K), 255 = aucune
    rel[..., 1] = cv2.GaussianBlur(obj.astype(np.uint8) * 255, (0, 0), 0.8)
    rel[..., 0] = cv2.GaussianBlur(inside.astype(np.uint8) * 255, (0, 0), 0.6)
    cv2.imwrite(OUT + name + '_relief.png', rel)
    zobj = np.where(obj, (F[0] + (F[1] - F[0]) * (L.astype(np.float32) - 1)) * 1.3, ZMAX)
    # décor derrière les objets : rebouchage par déplacement de morceaux (jour et nuit), seulement utile dans les vitres
    mk = cv2.dilate(fgm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    fond = img.copy(); fondN = night.copy()
    for sh in c['shops']:   # boutique par boutique, dans le seul rectangle de sa vitre : les morceaux recopiés viennent de son propre intérieur
        x0, x1 = sh['x']; sl = (slice(y0, y1), slice(x0, x1))
        m = mk[sl].copy(); m[~inside[sl]] = 255   # les montants (devant la vitre) sont rebouchés aussi : la pièce continue derrière eux
        if m.min() == 255: continue
        for src, dst in ((img, fond), (night, fondN)):
            crop = np.ascontiguousarray(src[sl]); out = crop.copy(); cv2.xphoto.inpaint(crop, cv2.bitwise_not(m), out, cv2.xphoto.INPAINT_SHIFTMAP); dst[sl] = out
    # pas de flou sur les zones rebouchées : les morceaux recopiés restent nets (un flou y laissait des taches visibles de biais)
    # le décor de chaque vitre est prolongé en miroir jusqu'aux murs de sa pièce, et jusqu'en haut et en bas de la bande : tout rayon trouve une image
    for a in (fond, fondN):
        full = np.zeros_like(a)
        for sh in c['shops']:
            x0, x1 = sh['x']; s0, s1 = int(np.floor(sh['s'][0])), int(np.ceil(sh['s'][1])); s0 = max(s0, 0); s1 = min(s1, W)
            crop = a[y0 + 2:y1 - 2, x0 + 3:x1 - 3]
            hole = (crop.max(axis=2) < 10).astype(np.uint8) * 255
            if hole.any(): crop = cv2.inpaint(crop, hole, 4, cv2.INPAINT_TELEA)
            padded = cv2.copyMakeBorder(crop, 0, 0, (x0 + 3) - s0, s1 - (x1 - 3), cv2.BORDER_REFLECT_101); padded = cv2.copyMakeBorder(padded, y0 + 2, H - (y1 - 2), 0, 0, cv2.BORDER_REPLICATE)
            full[:, s0:s1] = padded
        a[:] = full
    st = np.concatenate([cv2.resize(fond, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.resize(fondN, (W // 2, H // 2), interpolation=cv2.INTER_AREA)], 0)
    cv2.imwrite(OUT + name + '_fond.jpg', st, [cv2.IMWRITE_JPEG_QUALITY, 80])
    np.savez_compressed(OUT + name + '.npz', Z=Z, Zs=Zs, fg=fgb, inside=inside, L=L)
    # aperçu : image, vitre, objets, profondeur des objets, décor
    pv = np.concatenate([img, cv2.cvtColor((inside * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)], 1)
    zv = cv2.cvtColor(np.clip(255 - zobj / ZMAX * 255, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR); zv[~obj] //= 3
    pv2 = np.concatenate([zv, fond], 1); cv2.imwrite('/tmp/rel3_' + name + '.jpg', np.concatenate([pv, pv2], 0)[::1, ::1], [cv2.IMWRITE_JPEG_QUALITY, 85])
    print(name, 'vitre', round(float(inside.mean()) * 100, 1), '% · objets', round(float(obj.mean()) * 100, 1), '% · couches', np.bincount(L[obj], minlength=K + 1)[1:].tolist(), flush=True)
for n in (sys.argv[1:] or ['shopfront1', 'shopfront2']): run(n)
