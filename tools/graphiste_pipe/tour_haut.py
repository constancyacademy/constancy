# Objet lisse posé sur un socle touffu (œuf dans un nid) : le haut est refait au tour sur son propre axe, même penché, le reste du brut est écrit à part pour être allégé seul.
# Sans cela, la simplification donne presque tous les triangles aux brindilles et l'œuf finit en caillou à facettes.
# usage : tour_haut.py brut.glb tour.glb reste.glb --haut 0.44 [--seg 24] [--tol 0.004]
import sys, json, argparse, numpy as np, trimesh
ap = argparse.ArgumentParser(); ap.add_argument('raw'); ap.add_argument('tour'); ap.add_argument('reste'); ap.add_argument('--haut', type=float, default=0.44); ap.add_argument('--seg', type=int, default=24); ap.add_argument('--tol', type=float, default=0.004); ap.add_argument('--bout', type=int, default=1)  # 1 : bout rond caché dans le socle (œuf dans son nid) · 0 : coupe plate (cuve posée sur un châssis)
a = ap.parse_args()
sc = trimesh.load(a.raw, process=False); ms = []
geos = [(np.eye(4), sc)] if isinstance(sc, trimesh.Trimesh) else [(sc.graph[n][0], sc.geometry[sc.graph[n][1]]) for n in sc.graph.nodes_geometry]
for T, g in geos:  # géométrie et normales du fichier seulement (les textures 2K ne servent pas ici)
    m = trimesh.Trimesh(vertices=np.asarray(g.vertices), faces=np.asarray(g.faces), vertex_normals=np.asarray(g.vertex_normals), process=False); m.apply_transform(T); ms.append(m)
RV = np.vstack([np.asarray(m.vertices) for m in ms]); RN = np.vstack([np.asarray(m.vertex_normals) for m in ms]); n0 = 0; RF = []
for m in ms: RF.append(np.asarray(m.faces) + n0); n0 += len(m.vertices)
RF = np.vstack(RF); raw = trimesh.Trimesh(vertices=RV, faces=RF, process=False)
np.random.seed(7); P, _ = trimesh.sample.sample_surface(raw, 400000); P = np.asarray(P, np.float64)
y0, y1 = P[:, 1].min(), P[:, 1].max(); H = y1 - y0; yc = y0 + a.haut * H; E = P[P[:, 1] > yc]
def fit(Q):
    A = np.c_[Q[:, 0], Q[:, 2], np.ones(len(Q))]; b = -(Q[:, 0] ** 2 + Q[:, 2] ** 2); s = np.linalg.lstsq(A, b, rcond=None)[0]; return -s[0] / 2, -s[1] / 2
# axe : droite qui passe par le centre de chaque tranche
ys, cs = [], []
for i in range(16):
    lo, hi = yc + (y1 - yc) * i / 16, yc + (y1 - yc) * (i + 1) / 16; q = E[(E[:, 1] >= lo) & (E[:, 1] < hi)]
    if len(q) > 200 and i < 14: ys.append((lo + hi) / 2); cs.append(fit(q))
ys = np.array(ys); cs = np.array(cs); kx = np.polyfit(ys, cs[:, 0], 1); kz = np.polyfit(ys, cs[:, 1], 1)
d = np.array([kx[0], 1.0, kz[0]]); d /= np.linalg.norm(d); o = np.array([np.polyval(kx, yc), yc, np.polyval(kz, yc)])
def base(d): u = np.cross(d, [1.0, 0, 0]); u /= np.linalg.norm(u); return u, np.cross(d, u)
u, v = base(d)
for it in range(8):  # les centres des tranches horizontales d'un œuf penché ne sont pas sur son axe : on recoupe perpendiculairement à l'axe trouvé et on recommence
    w = E - o; tt = w @ d; ca = w @ u; cb = w @ v; lo, hi = np.percentile(tt, 30), np.percentile(tt, 92); T_, A_, B_ = [], [], []
    for i in range(12):
        m_ = (tt >= lo + (hi - lo) * i / 12) & (tt < lo + (hi - lo) * (i + 1) / 12)
        if m_.sum() < 200: continue
        A = np.c_[ca[m_], cb[m_], np.ones(m_.sum())]; sol = np.linalg.lstsq(A, -(ca[m_] ** 2 + cb[m_] ** 2), rcond=None)[0]; T_.append(lo + (hi - lo) * (i + 0.5) / 12); A_.append(-sol[0] / 2); B_.append(-sol[1] / 2)
    ka = np.polyfit(T_, A_, 1); kb = np.polyfit(T_, B_, 1); o = o + ka[1] * u + kb[1] * v; d = d + ka[0] * u + kb[0] * v; d /= np.linalg.norm(d); u, v = base(d)
def tr(Q): w = Q - o; t = w @ d; return t, np.linalg.norm(w - t[:, None] * d, axis=1)
t, r = tr(E); tlo, thi = np.percentile(t, 0.5), t.max(); nb = 70; prof = []
for i in range(nb):
    lo, hi = tlo + (thi - tlo) * i / nb, tlo + (thi - tlo) * (i + 1) / nb; q = r[(t >= lo) & (t < hi)]
    if len(q) > 30: prof.append(((lo + hi) / 2, float(np.median(q))))
prof = np.array(prof)
# calotte : près de la pointe la surface est presque perpendiculaire à l'axe, le profil se relève donc par anneaux de rayon et non par tranches de hauteur
tc = thi - 0.10 * H; cap = t > tc; rm = float(np.percentile(r[cap], 99)); capp = []
for i in range(9, 0, -1):
    lo, hi = rm * i / 10, rm * (i + 1) / 10; q = t[cap & (r >= lo) & (r < hi)]
    if len(q) > 30: capp.append((float(np.median(q)), (lo + hi) / 2))
apex = float(np.median(t[cap & (r < rm / 12)])) if (cap & (r < rm / 12)).sum() > 10 else thi
capp = [c for c in capp if c[0] > tc]; capp.sort()
prof = np.vstack([prof[prof[:, 0] <= (capp[0][0] if capp else tc) - 1e-4], np.array(capp).reshape(-1, 2), [apex, 0.0]])
def dp(pts, tol):
    if len(pts) < 3: return pts
    p0, p1 = pts[0], pts[-1]; e = p1 - p0; L = np.hypot(*e) + 1e-12; dist = np.abs(e[0] * (pts[:, 1] - p0[1]) - e[1] * (pts[:, 0] - p0[0])) / L; k = int(dist.argmax())
    if dist[k] <= tol: return np.array([p0, p1])
    return np.vstack([dp(pts[:k + 1], tol)[:-1], dp(pts[k:], tol)])
line = dp(prof, a.tol * H); r0 = line[0][1]
# partie cachée dans le socle : demi-ellipse qui prolonge le profil sous son anneau le plus large (le bout rond d'un œuf), au lieu d'un cylindre qui dépasserait du nid
iw = int(np.argmax(line[:, 1])); tw, rw = line[iw]; t0 = line[0][0]
aa = (tw - t0) / np.sqrt(max(1 - (r0 / rw) ** 2, 1e-3)) if (t0 < tw - 0.01 * H and r0 < rw * 0.985) else 0.45 * H
aa = float(max(min(aa, 0.8 * (line[-1][0] - tw)), tw - t0 + 0.05 * H))  # le gros bout d'un œuf est plus court que sa pointe
ext = [(tw - aa * c, rw * float(np.sqrt(max(1 - c * c, 0)))) for c in (0.985, 0.9, 0.75, 0.58) if tw - aa * c < t0 - 0.02 * H]
if not a.bout: ext = []; aa = tw - t0
line = np.vstack([np.array(ext).reshape(-1, 2), line]); tbot = tw - aa; next_ = len(ext)
S = a.seg; ang = np.arange(S) * 2 * np.pi / S; V = []; F = []; n = len(line) - 1  # le dernier point est la pointe
for (tt, rr) in line[:-1]: V += [o + tt * d + rr * (np.cos(x) * u + np.sin(x) * v) for x in ang]
for i in range(n - 1):
    for j in range(S):
        a0, a1, b0, b1 = i * S + j, i * S + (j + 1) % S, (i + 1) * S + j, (i + 1) * S + (j + 1) % S; F += [(a0, b0, b1), (a0, b1, a1)]
tip = len(V); V.append(o + line[-1][0] * d); bot = len(V); V.append(o + tbot * d)
for j in range(S): F.append((tip, (n - 1) * S + (j + 1) % S, (n - 1) * S + j)); F.append((bot, j, (j + 1) % S))
V = np.array(V); V[:, 1] = np.maximum(V[:, 1], y0 + 0.05 * H)  # jamais sous le socle
m = trimesh.Trimesh(vertices=V, faces=np.array(F), process=False)
if m.volume < 0: m.invert()
m.export(a.tour)
# reste : le brut sans les faces de l'objet refait
tv, rv = tr(RV.astype(np.float64)); R = np.interp(tv, np.r_[tbot, line[:, 0]], np.r_[0.0, line[:, 1]], left=0, right=0)
egg = ((tv > t0 - 0.01 * H) & (rv < R * 1.04 + 0.003 * H)) | ((tv > tbot) & (tv <= t0 - 0.01 * H) & (rv < R * 0.97)); keep = ~egg[RF].all(1)
fk = RF[keep]; used = np.unique(fk); remap = np.full(len(RV), -1, np.int64); remap[used] = np.arange(len(used))
rest = trimesh.Trimesh(vertices=RV[used], faces=remap[fk], vertex_normals=RN[used], process=False); rest.export(a.reste)
print(json.dumps({'triangles_brut': int(len(raw.faces)), 'erreur': 0, 'tour': len(F), 'reste': int(keep.sum()), 'cache': next_, 'penche': round(float(np.degrees(np.arccos(d[1]))), 1), 'profil': [[round(float(x), 3), round(float(y), 3)] for x, y in line]}, separators=(',', ':')))
