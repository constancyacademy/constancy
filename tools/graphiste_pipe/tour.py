# Maillage de révolution pour un objet rond (silo, citerne, tour) : le profil est relevé sur le brut, le petit relief (tôle ondulée) part dans la texture cuite.
# usage : tour.py brut.glb sortie.glb [--seg 24] [--tol 0.01] [--pct 80]
import sys, argparse, numpy as np, trimesh
ap = argparse.ArgumentParser(); ap.add_argument('raw'); ap.add_argument('out'); ap.add_argument('--seg', type=int, default=24); ap.add_argument('--tol', type=float, default=0.01); ap.add_argument('--pct', type=float, default=80); a = ap.parse_args()
sc = trimesh.load(a.raw, process=False); ms = [sc] if isinstance(sc, trimesh.Trimesh) else []
if not ms:
    for node in sc.graph.nodes_geometry:
        T, g = sc.graph[node]; m = sc.geometry[g].copy(); m.apply_transform(T); ms.append(m)
raw = trimesh.util.concatenate(ms) if len(ms) > 1 else ms[0]
np.random.seed(7); P, _ = trimesh.sample.sample_surface(raw, 400000); P = np.asarray(P, np.float64)
y0, y1 = P[:, 1].min(), P[:, 1].max(); H = y1 - y0
mid = P[(P[:, 1] > y0 + 0.2 * H) & (P[:, 1] < y0 + 0.6 * H)]
def fit(Q):  # cercle par moindres carrés dans le plan xz
    A = np.c_[Q[:, 0], Q[:, 2], np.ones(len(Q))]; b = -(Q[:, 0] ** 2 + Q[:, 2] ** 2); s = np.linalg.lstsq(A, b, rcond=None)[0]; cx, cz = -s[0] / 2, -s[1] / 2; return cx, cz, np.sqrt(max(cx * cx + cz * cz - s[2], 1e-9))
cx, cz, R = fit(mid); res = np.abs(np.hypot(mid[:, 0] - cx, mid[:, 2] - cz) - R); cx, cz, R = fit(mid[res < np.percentile(res, 85)])
r = np.hypot(P[:, 0] - cx, P[:, 2] - cz); nb = 240; bi = np.minimum(((P[:, 1] - y0) / H * nb).astype(int), nb - 1)
prof = []
for i in range(nb):
    q = r[bi == i]
    if len(q) > 20: prof.append((y0 + (i + 0.5) * H / nb, float(np.percentile(q, a.pct))))
prof = np.array(prof); prof[0, 0] = y0; prof[-1, 0] = y1
def dp(pts, tol):  # simplification de la ligne du profil
    if len(pts) < 3: return pts
    p0, p1 = pts[0], pts[-1]; d = p1 - p0; L = np.hypot(*d) + 1e-12; dist = np.abs(d[0] * (pts[:, 1] - p0[1]) - d[1] * (pts[:, 0] - p0[0])) / L; k = int(dist.argmax())
    if dist[k] <= tol: return np.array([p0, p1])
    return np.vstack([dp(pts[:k + 1], tol)[:-1], dp(pts[k:], tol)])
line = dp(prof, a.tol * H)
S = a.seg; ang = np.arange(S) * 2 * np.pi / S; V = []; F = []
for (y, rr) in line: V += [(cx + rr * np.cos(t), y, cz + rr * np.sin(t)) for t in ang]
n = len(line)
for i in range(n - 1):
    for j in range(S):
        a0, a1, b0, b1 = i * S + j, i * S + (j + 1) % S, (i + 1) * S + j, (i + 1) * S + (j + 1) % S; F += [(a0, b0, b1), (a0, b1, a1)]
cb = len(V); V.append((cx, line[0][0], cz)); ct = len(V); V.append((cx, line[-1][0], cz))
for j in range(S): F.append((cb, j, (j + 1) % S)); F.append((ct, (n - 1) * S + (j + 1) % S, (n - 1) * S + j))
m = trimesh.Trimesh(vertices=np.array(V), faces=np.array(F), process=False)
if m.volume < 0: m.invert()
m.export(a.out); import json; print(json.dumps({'triangles_brut': int(len(raw.faces)), 'erreur': 0, 'anneaux': n, 'triangles': len(F), 'centre': [round(float(cx), 4), round(float(cz), 4)], 'rayon': round(float(R), 4), 'profil': [[round(float(y), 3), round(float(rr), 3)] for y, rr in line]}, separators=(',', ':')))
