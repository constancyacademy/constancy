#!/usr/bin/env python3
# Cuisson de la texture d'un modèle brut (Tripo) vers un maillage allégé, avec de nouvelles UV (xatlas).
# usage : bake.py brut.glb leger.glb sortie.glb --tex 512 [--samples 1500000] [--ss 2] [--pad 3] [--ao 0]
import sys, argparse, io, json
import numpy as np
from PIL import Image
import trimesh, xatlas
from scipy.spatial import cKDTree
from scipy import ndimage

ap = argparse.ArgumentParser()
ap.add_argument('raw'); ap.add_argument('low'); ap.add_argument('out')
ap.add_argument('--tex', type=int, default=512); ap.add_argument('--samples', type=int, default=1500000)
ap.add_argument('--ss', type=int, default=2); ap.add_argument('--pad', type=int, default=3)
ap.add_argument('--relief', type=float, default=0.0); ap.add_argument('--rscale', type=float, default=0.004)
ap.add_argument('--msmooth', type=float, default=0.0)  # 0..1 : reflets calculés sur une normale lissée (ballons, coupes) au lieu de la normale fine (facettes, paillettes)
ap.add_argument('--metal', type=float, default=1.0)  # 0 = pas de reflets cuits sur les parties métalliques
ap.add_argument('--mconst', type=float, default=-1.0)  # ≥ 0 : métal uniforme de cette valeur sur tout l'objet (ballons, feuille métallisée), au lieu du masque de Tripo, souvent en taches
ap.add_argument('--rconst', type=float, default=-1.0)  # ≥ 0 : rugosité uniforme
ap.add_argument('--proj', type=float, default=0.0)  # > 0 : projection le long de la normale, jusqu'à cette part de la diagonale (maillage reconstruit plus simple que le brut : tôle ondulée sur un cylindre)
a = ap.parse_args()
rng = np.random.default_rng(7)

def load_meshes(path, keep=False):  # keep : garde les normales du fichier (copy() les perd, trimesh les recalcule alors pondérées par l'angle, ce qui penche les grandes faces plates vers leur chanfrein)
    sc = trimesh.load(path, process=False)
    if isinstance(sc, trimesh.Trimesh): return [sc]
    out = []
    for node in sc.graph.nodes_geometry:
        T, gname = sc.graph[node]; g = sc.geometry[gname]; m = g.copy(include_cache=keep and 'vertex_normals' in g._cache); m.apply_transform(T); out.append(m)
    return out

def glb_attr(path, name):  # lit un attribut du 1er primitif d'un GLB (tangentes : trimesh ne les garde pas)
    import struct
    f = open(path, 'rb').read(); jl = struct.unpack('<I', f[12:16])[0]; j = json.loads(f[20:20 + jl]); bo = 20 + jl + 8
    if len(j.get('meshes', [])) != 1 or len(j['meshes'][0]['primitives']) != 1: return None
    ai = j['meshes'][0]['primitives'][0]['attributes'].get(name)
    if ai is None: return None
    acc = j['accessors'][ai]; bv = j['bufferViews'][acc['bufferView']]
    if 'extensions' in bv: return None
    off = bo + bv.get('byteOffset', 0) + acc.get('byteOffset', 0)
    nc = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[acc['type']]; dt = np.dtype({5126: np.float32, 5123: np.uint16, 5121: np.uint8, 5122: np.int16, 5120: np.int8}[acc['componentType']])
    st = bv.get('byteStride') or nc * dt.itemsize
    return np.frombuffer(f, np.uint8, st * acc['count'], off).reshape(acc['count'], st)[:, :nc * dt.itemsize].copy().view(dt).reshape(acc['count'], nc).astype(np.float32)

def bilin(img, uv):  # img H×W×C en flottant, uv trimesh (v vers le haut)
    H, W = img.shape[:2]; u = (uv[:, 0] % 1.0) * W - 0.5; v = ((1.0 - uv[:, 1]) % 1.0) * H - 0.5
    x0 = np.floor(u).astype(int); y0 = np.floor(v).astype(int); fx = (u - x0)[:, None]; fy = (v - y0)[:, None]
    g = lambda xx, yy: img[yy % H, xx % W]
    return (g(x0, y0) * (1 - fx) + g(x0 + 1, y0) * fx) * (1 - fy) + (g(x0, y0 + 1) * (1 - fx) + g(x0 + 1, y0 + 1) * fx) * fy

_rs = np.random.default_rng(3); _az = _rs.random(30) * 6.2832; _el = 0.08 + _rs.random(30) * 1.1
SPOTS = np.stack([np.sin(_az) * np.cos(_el), np.sin(_el), np.cos(_az) * np.cos(_el)], 1).astype(np.float32); SPOT_I = (1.5 + 2.5 * _rs.random(30)).astype(np.float32)
def env(d, rough):  # petit studio de fête, sans bord dur : sol sombre, bande claire à l'horizon, ciel, 3 boîtes à lumière, 30 petits projecteurs. d unitaire (y en haut), rough 0..1
    y = d[:, 1]; r = rough
    g = 0.62 + 0.38 * y + 0.35 * np.exp(-(y / (0.35 + 0.4 * r)) ** 2)
    t = np.clip(y * 0.5 + 0.5, 0, 1)[:, None]
    L = g[:, None] * (np.array([1.0, 0.93, 0.86], np.float32) * (1 - t) + np.array([0.88, 0.94, 1.0], np.float32) * t)
    for a0, e0, I, w in ((0.7, 0.55, 1.5, 0.34), (-2.4, 0.45, 0.9, 0.40), (2.6, 0.95, 0.7, 0.34)):
        ld = np.array([np.sin(a0) * np.cos(e0), np.sin(e0), np.cos(a0) * np.cos(e0)], np.float32); ww = w + 0.6 * r
        L = L + (I * (1 - 0.6 * r) * np.exp(-(1 - d @ ld) / (ww * ww * 0.5)))[:, None]
    c = d @ SPOTS.T; ww = (0.075 + 0.5 * r)[:, None]
    L = L + ((SPOT_I[None, :] * np.exp(-(1 - c) / (ww * ww * 0.5))).sum(1) * (1 - r) ** 2)[:, None]
    return L

# --- modèle brut : nuage de points colorés ---
raws = load_meshes(a.raw)
P_all, N_all, C_all, F_all, M_all = [], [], [], [], []
tot_area = sum(float(m.area) for m in raws)
for m in raws:
    S = max(1000, int(a.samples * float(m.area) / tot_area))
    areas = m.area_faces; fi = rng.choice(len(areas), size=S, p=areas / areas.sum())
    r1, r2 = rng.random(S), rng.random(S); s1 = np.sqrt(r1); b = np.stack([1 - s1, s1 * (1 - r2), s1 * r2], 1)
    tri = m.vertices[m.faces[fi]]; pts = (tri * b[:, :, None]).sum(1)
    nrm = m.face_normals[fi]
    col = np.ones((S, 3), np.float32)
    vis = m.visual
    tex = None
    nf = nrm
    if hasattr(vis, 'uv') and vis.uv is not None and getattr(vis, 'material', None) is not None:
        mat = vis.material; tex = getattr(mat, 'baseColorTexture', None) or getattr(mat, 'image', None)
        fac = getattr(mat, 'baseColorFactor', None)
        uv = (vis.uv[m.faces[fi]] * b[:, :, None]).sum(1)
        if tex is not None: col = bilin(np.asarray(tex.convert('RGB'), np.float32) / 255.0, uv)
        if fac is not None:
            f = np.asarray(fac, np.float32).ravel()[:3]; f = f / 255.0 if f.max() > 1.0 else f; col = col * f
        # normale fine : normale lissée du sommet + carte de normales (si tangentes)
        ntex = getattr(mat, 'normalTexture', None); rmt = getattr(mat, 'metallicRoughnessTexture', None)
        vn = np.asarray(m.vertex_normals, np.float32); nv = (vn[m.faces[fi]] * b[:, :, None]).sum(1); nv /= np.linalg.norm(nv, axis=1, keepdims=True) + 1e-9
        nf = nv
        if ntex is not None:  # repère tangent calculé par face depuis les UV (les tangentes exportées par Tripo sont en partie invalides)
            tri3 = m.vertices[m.faces[fi]]; uv3 = vis.uv[m.faces[fi]]
            e1 = tri3[:, 1] - tri3[:, 0]; e2 = tri3[:, 2] - tri3[:, 0]; d1 = uv3[:, 1] - uv3[:, 0]; d2 = uv3[:, 2] - uv3[:, 0]
            det = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; det = np.where(np.abs(det) < 1e-14, 1e-14, det)
            tf = (e1 * d2[:, 1:2] - e2 * d1[:, 1:2]) / det[:, None]; bf = (e2 * d1[:, 0:1] - e1 * d2[:, 0:1]) / det[:, None]
            t3 = tf - nv * (tf * nv).sum(1, keepdims=True); tn = np.linalg.norm(t3, axis=1, keepdims=True); t3 = t3 / (tn + 1e-20)
            bt = np.cross(nv, t3); bt = bt * np.where((bt * bf).sum(1, keepdims=True) < 0, -1.0, 1.0)
            nt = bilin(np.asarray(ntex.convert('RGB'), np.float32) / 255.0, uv) * 2 - 1
            n2 = t3 * nt[:, :1] + bt * nt[:, 1:2] + nv * nt[:, 2:3]; n2 /= np.linalg.norm(n2, axis=1, keepdims=True) + 1e-9
            good = (tn[:, 0] > 1e-12) & np.isfinite(n2).all(1); nf = np.where(good[:, None], n2, nv).astype(np.float32)
        if rmt is not None and a.metal > 0:  # reflets cuits : les parties métalliques reflètent un petit studio (vue qui tourne autour de l'objet)
            rm = bilin(np.asarray(rmt.convert('RGB'), np.float32) / 255.0, uv)
            mf = getattr(mat, 'metallicFactor', None); rf = getattr(mat, 'roughnessFactor', None)
            met = np.clip(rm[:, 2] * (1.0 if mf is None else float(mf)), 0, 1) * min(1.0, a.metal); rgh = np.clip(rm[:, 1] * (1.0 if rf is None else float(rf)), 0.04, 1)
            if a.mconst >= 0: met = np.full_like(met, a.mconst)
            if a.rconst >= 0: rgh = np.full_like(rgh, max(0.04, a.rconst))
            nr = nf
            if a.msmooth > 0:
                sub = rng.choice(S, size=min(S, 40000), replace=False); _, ii = cKDTree(pts[sub]).query(pts, k=20, workers=-1)
                nn = nv[sub][ii]; okk = ((nn * nv[:, None, :]).sum(2) > 0.2)[:, :, None]; ns = (nn * okk).sum(1); ns /= np.linalg.norm(ns, axis=1, keepdims=True) + 1e-9
                nr = nf * (1 - a.msmooth) + ns * a.msmooth; nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-9
            v = np.stack([nr[:, 0], np.zeros(S, np.float32), nr[:, 2]], 1); vl = np.linalg.norm(v, axis=1, keepdims=True); v = v / (vl + 1e-9)  # spectateur à hauteur d'objet, qui tourne autour
            r = np.where(vl > 1e-3, 2 * (nr * v).sum(1, keepdims=True) * nr - v, nr); r /= np.linalg.norm(r, axis=1, keepdims=True) + 1e-9
            L = env(r, rgh) * max(1.0, a.metal)
            lin = np.clip(col, 0, 1) ** 2.2; lit = lin * L
            lit = np.minimum(lit, 1.0) + np.clip(lit - 1.0, 0, 4).mean(1, keepdims=True) * 0.35  # les éclats tirent vers le blanc
            col = np.clip(lin * (1 - met[:, None]) + lit * met[:, None], 0, 1) ** (1 / 2.2)
            M_all.append(met)
    P_all.append(pts); N_all.append(nrm); C_all.append(col.astype(np.float32)); F_all.append(nf.astype(np.float32))
RP = np.concatenate(P_all); RN = np.concatenate(N_all); RC = np.concatenate(C_all); RNF = np.concatenate(F_all)
RM = np.concatenate(M_all) if len(M_all) == len(P_all) else None
tree = cKDTree(RP)

# --- maillage allégé : nouvelles UV ---
LM = load_meshes(a.low, True); low = trimesh.util.concatenate(LM) if len(LM) > 1 else LM[0]
V = np.asarray(low.vertices, np.float32); F = np.asarray(low.faces, np.uint32); VN = np.asarray(low.vertex_normals, np.float32)
atlas = xatlas.Atlas(); atlas.add_mesh(V, F, VN)
co = xatlas.ChartOptions(); po = xatlas.PackOptions(); po.resolution = a.tex; po.padding = a.pad; po.bilinear = True; po.bruteForce = len(F) < 4000
atlas.generate(co, po)
vmap, idx, uv = atlas[0]
V2 = V[vmap]; N2 = VN[vmap]; T = a.tex
# --- rastérisation des triangles dans l'atlas (sur-échantillonnée) ---
SS = max(1, a.ss); R = T * SS
acc = np.zeros((R, R, 3), np.float32); cov = np.zeros((R, R), bool)
QP = []; QN = []; QI = []
px = uv * R  # coordonnées en pixels (origine en bas à gauche pour v)
for t in idx:
    p0, p1, p2 = px[t[0]], px[t[1]], px[t[2]]
    xmin = int(max(0, np.floor(min(p0[0], p1[0], p2[0]) - 1))); xmax = int(min(R - 1, np.ceil(max(p0[0], p1[0], p2[0]) + 1)))
    ymin = int(max(0, np.floor(min(p0[1], p1[1], p2[1]) - 1))); ymax = int(min(R - 1, np.ceil(max(p0[1], p1[1], p2[1]) + 1)))
    if xmax < xmin or ymax < ymin: continue
    xs = np.arange(xmin, xmax + 1) + 0.5; ys = np.arange(ymin, ymax + 1) + 0.5; X, Y = np.meshgrid(xs, ys)
    d = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
    if abs(d) < 1e-12: continue
    w0 = ((p1[1] - p2[1]) * (X - p2[0]) + (p2[0] - p1[0]) * (Y - p2[1])) / d
    w1 = ((p2[1] - p0[1]) * (X - p2[0]) + (p0[0] - p2[0]) * (Y - p2[1])) / d
    w2 = 1 - w0 - w1
    eps = -0.6 / max(1.0, np.sqrt(abs(d)))  # léger débord : les bords de l'îlot sont couverts
    ins = (w0 >= eps) & (w1 >= eps) & (w2 >= eps)
    if not ins.any(): continue
    yy, xx = np.nonzero(ins); gx = xx + xmin; gy = yy + ymin
    new = ~cov[gy, gx]
    if not new.any(): continue
    gx = gx[new]; gy = gy[new]; b0 = np.clip(w0[yy, xx][new], 0, 1); b1 = np.clip(w1[yy, xx][new], 0, 1); b2 = np.clip(w2[yy, xx][new], 0, 1); s = b0 + b1 + b2; b0 /= s; b1 /= s; b2 /= s
    cov[gy, gx] = True
    QP.append(b0[:, None] * V2[t[0]] + b1[:, None] * V2[t[1]] + b2[:, None] * V2[t[2]])
    QN.append(b0[:, None] * N2[t[0]] + b1[:, None] * N2[t[1]] + b2[:, None] * N2[t[2]])
    QI.append(gy.astype(np.int64) * R + gx)
QP = np.concatenate(QP); QN = np.concatenate(QN); QI = np.concatenate(QI)
if a.proj != 0:  # projection le long de la normale, sur |proj| × la diagonale. proj > 0 : comme une cage, le point part de dehors et s'arrête à la première surface brute rencontrée (ce qui se voit de l'extérieur : feuillage, échelle posée sur une paroi). proj < 0 : il s'arrête là où la surface brute est la plus proche (crêtes et creux d'une tôle).
    qn0 = QN / (np.linalg.norm(QN, axis=1, keepdims=True) + 1e-9); Tp = float(np.linalg.norm(RP.max(0) - RP.min(0))) * abs(a.proj)
    def march(ts, base):
        best = np.full(len(QP), np.inf); bt = np.zeros(len(QP))
        for t in ts:
            d1, _ = tree.query(QP + qn0 * (base + t)[:, None], k=1, workers=-1); d1 = d1 + np.abs(base + t) * 0.05
            m = d1 < best; best[m] = d1[m]; bt[m] = (base + t)[m]
        return bt
    z0 = np.zeros(len(QP)); t2 = march(np.linspace(-Tp / 10, Tp / 10, 5), march(np.linspace(-Tp, Tp, 11), z0))
    if a.proj > 0:
        sub0 = rng.choice(len(RP), size=min(len(RP), 4000), replace=False); tau = 1.5 * float(np.median(tree.query(RP[sub0], k=2)[0][:, 1]))
        t = np.full(len(QP), Tp); hit = np.zeros(len(QP), bool); act = np.arange(len(QP))
        for it in range(24):
            if not len(act): break
            d1, _ = tree.query(QP[act] + qn0[act] * t[act][:, None], k=1, workers=-1)
            h = d1 < tau; hit[act[h]] = True; act = act[~h]; d1 = d1[~h]
            t[act] -= np.maximum(d1 * 0.9, tau * 0.5); act = act[t[act] > -Tp]
        t2 = np.where(hit, t, t2)
        print(json.dumps({'cage': round(float(hit.mean()), 3), 'tau': round(tau, 5)}), file=sys.stderr)
    QP = (QP + qn0 * t2[:, None]).astype(QP.dtype)
K = 6
dist, ids = tree.query(QP, k=K, workers=-1)
dots = np.einsum('qkc,qc->qk', RN[ids], QN)
ok = dots > 0.15
bad = np.nonzero(~ok.any(1))[0]
if len(bad):  # coque fine (chapeau, carton ouvert) : les 6 plus proches sont sur l'autre face → on cherche plus loin les points du bon côté, au lieu de prendre la couleur de l'intérieur
    d2, i2 = tree.query(QP[bad], k=64, workers=-1); o2 = np.einsum('qkc,qc->qk', RN[i2], QN[bad]) > 0.15
    has = o2.any(1); first = np.argsort(~o2, axis=1, kind='stable')[:, :K]  # les K premiers valides, dans l'ordre de distance
    dd = np.take_along_axis(d2, first, 1); ii = np.take_along_axis(i2, first, 1); oo = np.take_along_axis(o2, first, 1)
    dist[bad[has]] = dd[has]; ids[bad[has]] = ii[has]; ok[bad[has]] = oo[has]
ok[~ok.any(1), 0] = True  # vraiment aucun voisin du bon côté : on prend le plus proche
w = ok / (dist * dist + 1e-10)
# seuls les 3 plus proches valides comptent
rank = np.cumsum(ok, 1); w = w * (rank <= 3)
colq = (RC[ids] * w[:, :, None]).sum(1) / w.sum(1)[:, None]
if a.relief > 0:  # relief du modèle brut (creux, bosses, rivets) cuit dans la couleur : éclairage du ciel + creux assombris
    wn = w / w.sum(1)[:, None]
    nh = (RNF[ids] * wn[:, :, None]).sum(1); nh /= np.linalg.norm(nh, axis=1, keepdims=True) + 1e-9
    ql = QN / (np.linalg.norm(QN, axis=1, keepdims=True) + 1e-9)
    ext = RP.max(0) - RP.min(0); scale = float(np.linalg.norm(ext)) * a.rscale
    # surface « lissée » du modèle brut (voisinage large) : le relief est l'écart du point fin à cette surface, indépendant du maillage allégé
    sub = rng.choice(len(RP), size=min(len(RP), 60000), replace=False); SP = RP[sub]; SN = RN[sub]
    dC, iC = cKDTree(SP).query(QP, k=24, workers=-1)
    okC = (np.einsum('qkc,qc->qk', SN[iC], ql) > 0.15).astype(np.float32); okC[okC.sum(1) == 0, :] = 1
    nc = (SN[iC] * okC[:, :, None]).sum(1); nc /= np.linalg.norm(nc, axis=1, keepdims=True) + 1e-9
    cen = (SP[iC] * okC[:, :, None]).sum(1) / okC.sum(1)[:, None]
    pf = (RP[ids] * wn[:, :, None]).sum(1)
    hgt = ((pf - cen) * nc).sum(1) / scale
    slope = nh[:, 1] - nc[:, 1]
    shade = np.clip(1 + a.relief * (0.55 * slope + 0.9 * np.tanh(hgt * 3)), 0.5, 1.4)
    if RM is not None: shade = 1 + (shade - 1) * (1 - 0.7 * (RM[ids] * wn).sum(1))
    colq = colq * shade[:, None]
import os
if os.environ.get("DBG"): print("nan RC", int(np.isnan(RC).sum()), "RNF", int(np.isnan(RNF).sum()), "colq", int(np.isnan(colq).sum()), "colq<0.02", int((colq.max(1) < 0.02).sum()), "of", len(colq), "RC<0.02", int((RC.max(1) < 0.02).sum()), file=sys.stderr)
flat = acc.reshape(-1, 3); flat[QI] = colq
img_hi = acc; cov_hi = cov
# --- réduction du sur-échantillonnage (moyenne des sous-pixels couverts) ---
if SS > 1:
    c4 = cov_hi.reshape(T, SS, T, SS).astype(np.float32); s4 = (img_hi * cov_hi[:, :, None]).reshape(T, SS, T, SS, 3)
    n = c4.sum((1, 3)); img = s4.sum((1, 3)) / np.maximum(n, 1)[:, :, None]; cov = n > 0
else: img = img_hi; cov = cov_hi
# --- débord : chaque texel vide prend la couleur du texel couvert le plus proche ---
if (~cov).any() and cov.any():
    ind = ndimage.distance_transform_edt(~cov, return_distances=False, return_indices=True); img = img[ind[0], ind[1]]
img = np.clip(img, 0, 1)
out_img = Image.fromarray((img[::-1] * 255 + 0.5).astype(np.uint8), 'RGB')  # ligne 0 = haut de l'image (v = 1)
mat = trimesh.visual.material.PBRMaterial(baseColorTexture=out_img, metallicFactor=0.0, roughnessFactor=0.8, name='matiere')
m = trimesh.Trimesh(vertices=V2, faces=idx, vertex_normals=N2, visual=trimesh.visual.TextureVisuals(uv=uv, material=mat), process=False)
m.export(a.out)
print(json.dumps({'points_brut': int(len(RP)), 'triangles': int(len(idx)), 'sommets': int(len(V2)), 'ilots': int(atlas.chart_count), 'atlas': [int(atlas.width), int(atlas.height)], 'couverture': round(float(cov.mean()), 3)}))
