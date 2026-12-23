# Réunit des maillages GLB (positions, normales, faces) en un seul, normales gardées · usage : joint.py sortie.glb a.glb b.glb ...
import sys, numpy as np, trimesh
V = []; N = []; F = []; n0 = 0
for p in sys.argv[2:]:
    sc = trimesh.load(p, process=False); gs = [sc] if isinstance(sc, trimesh.Trimesh) else list(sc.geometry.values())
    for g in gs:
        v = np.asarray(g.vertices); V.append(v); N.append(np.asarray(g.vertex_normals)); F.append(np.asarray(g.faces) + n0); n0 += len(v)
m = trimesh.Trimesh(vertices=np.vstack(V), faces=np.vstack(F), vertex_normals=np.vstack(N), process=False); m.export(sys.argv[1]); print(len(m.faces), len(m.vertices))
