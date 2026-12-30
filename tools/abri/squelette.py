# • Développeur · Missions · ABRI1 · squelette du chat roux du jeu (assets/m_cat3.json) · Blender en module Python : pip install bpy
# usage : python squelette.py chat_plat.glb sortie.glb   (chat_plat.glb = le modèle du jeu décompressé et allégé par plat.mjs)
# 1. corps remis droit  2. os et poids (chaleur de Blender)  3. pattes remises d'aplomb, tête de face : c'est la pose de repos du fichier livré
import sys, os, json, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
from lire import lire
src, out = sys.argv[-2:]
P, C, I = lire(src)                                    # repère du jeu : x côté, y haut, z avant
P[:, 0] = P[:, 0] + .018 - .18 * np.clip(P[:, 2], -.45, .45)
B = [("hanches", None, (0, .42, -.27), (0, .43, -.12)), ("dos", "hanches", (0, .43, -.12), (0, .42, .06)), ("poitrail", "dos", (0, .42, .06), (0, .41, .19)), ("cou", "poitrail", (0, .41, .19), (.02, .47, .28)), ("tete", "cou", (.02, .47, .28), (.09, .47, .46)),
     ("queue1", "hanches", (0, .46, -.335), (0, .58, -.40)), ("queue2", "queue1", (0, .58, -.40), (0, .68, -.42)), ("queue3", "queue2", (0, .68, -.42), (0, .765, -.39)), ("queue4", "queue3", (0, .765, -.39), (0, .80, -.30)),
     ("epauleG", "poitrail", (.08, .335, .21), (.112, .195, .235)), ("avantbrasG", "epauleG", (.112, .195, .235), (.14, .062, .375)), ("patteG", "avantbrasG", (.14, .062, .375), (.144, .02, .44)),
     ("epauleD", "poitrail", (-.07, .36, .17), (-.09, .21, .115)), ("avantbrasD", "epauleD", (-.09, .21, .115), (-.10, .06, .105)), ("patteD", "avantbrasD", (-.10, .06, .105), (-.105, .02, .165)),
     ("cuisseG", "hanches", (.065, .38, -.27), (.09, .25, -.27)), ("jambeG", "cuisseG", (.09, .25, -.27), (.10, .185, -.43)), ("jarretG", "jambeG", (.10, .185, -.43), (.105, .05, -.445)), ("piedG", "jarretG", (.105, .05, -.445), (.105, .02, -.39)),
     ("cuisseD", "hanches", (-.075, .38, -.25), (-.115, .25, -.20)), ("jambeD", "cuisseD", (-.115, .25, -.20), (-.14, .165, -.30)), ("jarretD", "jambeD", (-.14, .165, -.30), (-.146, .05, -.225)), ("piedD", "jarretD", (-.146, .05, -.225), (-.146, .02, -.17))]
N = [b[0] for b in B]; IX = {n: k for k, n in enumerate(N)}
bpy.ops.wm.read_factory_settings(use_empty=True)
G = lambda p: (p[0], -p[2], p[1])
me = bpy.data.meshes.new("chat"); me.from_pydata([G(p) for p in P], [], [tuple(int(i) for i in t) for t in I]); ob = bpy.data.objects.new("chat", me); bpy.context.collection.objects.link(ob)
arm = bpy.data.objects.new("os", bpy.data.armatures.new("os")); bpy.context.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="EDIT")
for n, p, a, b in B:
    e = arm.data.edit_bones.new(n); e.head = Vector(G(a)); e.tail = Vector(G(b))
    if p: e.parent = arm.data.edit_bones[p]
bpy.ops.object.mode_set(mode="OBJECT"); bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.object.parent_set(type="ARMATURE_AUTO")
W = np.zeros((len(P), len(N))); nm = {g.index: g.name for g in ob.vertex_groups}
for v in me.vertices:
    for g in v.groups: W[v.index, IX[nm[g.group]]] = g.weight
vide = np.where(W.sum(1) < 1e-4)[0]
for i in vide:                                          # moustaches et sommets oubliés : os le plus proche
    d = []
    for n, p, a, b in B:
        a, b = np.array(a), np.array(b); t = np.clip((P[i] - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); d.append(np.linalg.norm(P[i] - a - t * (b - a)))
    W[i, int(np.argmin(d))] = 1
print("sommets", len(P), "sans poids", len(vide))
# la tête reste d'un bloc : son visage ne se plie pas
nez = P[:, 2] > .30
W[nez & (P[:, 1] > .43)] *= 0; W[nez & (P[:, 1] > .43), IX["tete"]] = 1
W /= W.sum(1, keepdims=True)
# voisins, pour lisser un peu les plis
nb = [set() for _ in P]
for a, b, c in I: nb[a] |= {b, c}; nb[b] |= {a, c}; nb[c] |= {a, b}
for _ in range(3): W = np.array([.5 * W[i] + .5 * W[list(nb[i])].mean(0) if nb[i] else W[i] for i in range(len(P))])
# ---- pose d'aplomb
def tourne(u, v):                                       # rotation la plus courte de u vers v
    u, v = u / np.linalg.norm(u), v / np.linalg.norm(v); c = u @ v; k = np.cross(u, v); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)
H = {n: np.array(a, float) for n, p, a, b in B}; T = {n: np.array(b, float) for n, p, a, b in B}; PA = {n: p for n, p, *_ in B}
R = {n: np.eye(3) for n in N}; H2 = dict(H); T2 = dict(T)
def pli(a, b, c, but, pole):                            # 2 os vers un but, genou du côté du pôle
    A = H2[a]; l1, l2 = np.linalg.norm(T[a] - H[a]), np.linalg.norm(T[b] - H[b]); D = but - A; d = min(np.linalg.norm(D), .998 * (l1 + l2)); D = D / np.linalg.norm(D); k = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); q = np.array(pole, float); q -= (q @ D) * D; q /= np.linalg.norm(q)
    M = A + l1 * (k * D + np.sqrt(max(0, 1 - k * k)) * q); E = A + D * d
    R[a] = tourne(T[a] - H[a], M - A); H2[b] = T2[a] = M; R[b] = tourne(T[b] - H[b], E - M); H2[c] = T2[b] = E
for s, S in ((1, "G"), (-1, "D")):
    H2["epaule" + S] = np.array([s * .068, .355, .175]); pli("epaule" + S, "avantbras" + S, "patte" + S, np.array([s * .068, .062, .165]), (0, 0, -1)); L = np.linalg.norm(T["patte" + S] - H["patte" + S]); v = np.array([0, -.042, .058]); R["patte" + S] = tourne(T["patte" + S] - H["patte" + S], v); T2["patte" + S] = H2["patte" + S] + v / np.linalg.norm(v) * L
    H2["cuisse" + S] = np.array([s * .068, .37, -.26]); f = np.array([s * .074, .05, -.255]); lj = np.linalg.norm(T["jarret" + S] - H["jarret" + S]); u = np.array([0, .125, -.055]); u = u / np.linalg.norm(u) * lj
    pli("cuisse" + S, "jambe" + S, "jarret" + S, f + u, (0, 0, 1)); R["jarret" + S] = tourne(T["jarret" + S] - H["jarret" + S], f - H2["jarret" + S]); H2["pied" + S] = T2["jarret" + S] = H2["jarret" + S] + R["jarret" + S] @ (T["jarret" + S] - H["jarret" + S])
    L = np.linalg.norm(T["pied" + S] - H["pied" + S]); v = np.array([0, -.03, .055]); R["pied" + S] = tourne(T["pied" + S] - H["pied" + S], v); T2["pied" + S] = H2["pied" + S] + v / np.linalg.norm(v) * L
a = np.radians(-27); Y = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
R["cou"] = tourne(T["cou"] - H["cou"], np.array([0, .06, .092])); H2["tete"] = T2["cou"] = H2["cou"] + R["cou"] @ (T["cou"] - H["cou"]); R["tete"] = Y; T2["tete"] = H2["tete"] + Y @ (T["tete"] - H["tete"])
Q = np.zeros_like(P)
for n in N: Q += W[:, [IX[n]]] * ((P - H[n]) @ R[n].T + H2[n])
sol = np.percentile(Q[Q[:, 1] < .06, 1], 2); Q[:, 1] -= sol
for n in N: H2[n] = H2[n] - [0, sol, 0]; T2[n] = T2[n] - [0, sol, 0]
print("sol", round(sol, 4), {n: H2[n].round(3).tolist() for n in N})
# ---- moustaches : éclats noirs sous le nez retirés
E = np.stack([np.linalg.norm(P[I[:, k]] - P[I[:, (k + 1) % 3]], axis=1) for k in range(3)], 1).max(1); AI = np.linalg.norm(np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]), axis=1) / 2
bas = (P[I].mean(1)[:, 2] > .37) & (P[I].mean(1)[:, 1] < .475); I = I[~(bas & (E * E / (AI + 1e-12) > 14))]
# ---- deux vrais yeux ronds (même dessin, posés sur la tête) : bord sombre, iris ambre vert, grande pupille, reflet · couleur alpha 0 = l'œil brille un peu la nuit
c = C[:, :3].astype(float); c = c / (255 if c.max() > 1.01 else 1); lum = np.ones(len(c))
lin = lambda h: [(int(h[k:k + 2], 16) / 255) ** 2.2 for k in (0, 2, 4)]
for s, o in ((-1, (.098, .5165, .472)), (1, (.186, .5145, .414))):
    o = np.array(o); o[0] += .018 - .18 * o[2]; o = Y @ (o - H["tete"]) + H2["tete"];
    a, b = np.radians(s * 24), np.radians(-4); n = np.array([np.sin(a) * np.cos(b), -np.sin(b), np.cos(a) * np.cos(b)]); u = np.cross([0, 1, 0], n); u /= np.linalg.norm(u); v = np.cross(n, u); print("oeil", o.round(3))
    K = 14; r = .0275; V0 = len(Q); pts, cs, ls, tr = [], [], [], []
    for rr, dz, h in ((1.0, 0, "1a0c05"), (.90, .22, "1a0c05"), (.89, .23, "9fb52a"), (.60, .40, "e8c33a"), (.585, .405, "050505"), (.0, .48, "050505")):
        for q in range(K):
            w0 = q / K * 2 * np.pi; pts.append(o + n * (dz * r - .004) + u * np.cos(w0) * r * rr + v * np.sin(w0) * r * rr * (1 if rr < .7 else .92)); cs.append(lin(h)); ls.append(0)
    for g in range(5):
        for q in range(K): a0, a1, b0, b1 = g * K + q, g * K + (q + 1) % K, (g + 1) * K + q, (g + 1) * K + (q + 1) % K; tr += [(a0, a1, b1)] + ([(a0, b1, b0)] if g < 4 else [])
    m0 = len(pts); ho = o + n * (.50 * r - .004) + (u * -.24 + v * .28) * r
    for q in range(6): w0 = q / 6 * 2 * np.pi; pts.append(ho + (u * np.cos(w0) + v * np.sin(w0)) * r * .17); cs.append((1, 1, 1)); ls.append(0)
    tr += [(m0, m0 + q, m0 + q + 1) for q in range(1, 5)]
    Q = np.concatenate([Q, pts]); c = np.concatenate([c, cs]); lum = np.concatenate([lum, ls]); I = np.concatenate([I, np.array(tr) + V0]); W0 = np.zeros((len(pts), len(N))); W0[:, IX["tete"]] = 1; W = np.concatenate([W, W0])
# ---- fichier : 4 os par sommet, normales refaites, os sans rotation au repos
J = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, J, 1); w[w < .02] = 0; w /= w.sum(1, keepdims=True); J[w == 0] = 0
ut = np.unique(I); re = np.zeros(len(Q), int); re[ut] = np.arange(len(ut)); I = re[I]; Q, c, lum, J, w = Q[ut], c[ut], lum[ut], J[ut], w[ut]   # points orphelins
F = np.cross(Q[I[:, 1]] - Q[I[:, 0]], Q[I[:, 2]] - Q[I[:, 0]]); NN = np.zeros_like(Q)
for k in range(3): np.add.at(NN, I[:, k], F)
NN /= np.linalg.norm(NN, axis=1, keepdims=True) + 1e-12
bl, views, acs = b"", [], []
def ac(a, t, ct, ty, mm=False, norm=False, cible=None):
    global bl
    a = np.asarray(a, t); r = a.tobytes(); views.append({"buffer": 0, "byteOffset": len(bl), "byteLength": len(r), **({"target": cible} if cible else {})}); bl += r + b"\0" * (-len(r) % 4)
    d = {"bufferView": len(views) - 1, "componentType": ct, "count": len(a), "type": ty}
    if mm: d["min"], d["max"] = a.min(0).tolist(), a.max(0).tolist()
    if norm: d["normalized"] = True
    acs.append(d); return len(acs) - 1
c4 = np.concatenate([np.round(c * 255), lum[:, None] * 255], 1)
at = {"POSITION": ac(Q, "f4", 5126, "VEC3", True, cible=34962), "NORMAL": ac(NN, "f4", 5126, "VEC3", cible=34962), "COLOR_0": ac(c4, "u1", 5121, "VEC4", norm=True, cible=34962), "JOINTS_0": ac(J, "u1", 5121, "VEC4", cible=34962), "WEIGHTS_0": ac(w, "f4", 5126, "VEC4", cible=34962)}
ix = ac(I.reshape(-1), "u2", 5123, "SCALAR", cible=34963)
ib = np.tile(np.eye(4), (len(N), 1, 1))
for k, n in enumerate(N): ib[k][3, :3] = -H2[n]         # colonnes : translation en dernier
im = ac(ib.reshape(len(N), 16), "f4", 5126, "MAT4")
nodes = [{"name": n, "translation": (H2[n] - (H2[PA[n]] if PA[n] else 0)).tolist(), **({"children": [IX[m] for m in N if PA[m] == n]} if any(PA[m] == n for m in N) else {})} for n in N] + [{"name": "chat", "mesh": 0, "skin": 0}]
g = {"asset": {"version": "2.0", "generator": "abri1"}, "scene": 0, "scenes": [{"nodes": [0, len(N)]}], "nodes": nodes, "meshes": [{"primitives": [{"attributes": at, "indices": ix, "material": 0}]}], "materials": [{"pbrMetallicRoughness": {"metallicFactor": 0, "roughnessFactor": 1}}], "skins": [{"joints": list(range(len(N))), "inverseBindMatrices": im, "skeleton": 0}], "accessors": acs, "bufferViews": views, "buffers": [{"byteLength": len(bl)}]}
js = json.dumps(g, separators=(",", ":")).encode(); js += b" " * (-len(js) % 4)
open(out, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(bl)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(bl), 0x004E4942) + bl)
