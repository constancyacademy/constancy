# • Graphiste · BRAS1 : mains sur le volant. python3 mains.py brut.glb dossier_sortie (bpy 5.3). Retire le morceau de jante du brut Tripo, allège, recuit couleur, ombres de contact et relief, allonge la manche.
# Repère de sortie (mètres, jeu) : origine au centre du boudin de la jante, +Y le long de la jante vers le haut (main droite à 3 heures), +Z vers le conducteur, +X vers l'extérieur. Main gauche : miroir en X, fait dans le jeu.
import bpy, bmesh, sys, os, math, collections
import numpy as np
from mathutils import Matrix, Vector
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
TRIS_H, TRIS_S, TEX = 4600, 1000, 1024
JA, JC = Vector((0.39, -0.80, -0.46)).normalized(), Vector((-0.146, -0.29, 0.108))   # axe et centre du morceau de jante, mesurés sur le brut
AV = Vector((0.34, 0.27, 0.27)).normalized()                                         # avant-bras, de la main vers le coude
ECH, TOUR, LONG = 0.36, 8, 0.75                                                       # mètres par unité, rotation autour de la jante (degrés), longueur ajoutée à la manche
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
hi = [o for o in bpy.data.objects if o.type == 'MESH'][0]
def seul(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
seul(hi); bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
me = hi.data; bs = [n for n in me.materials[0].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]; im = bs.inputs['Base Color'].links[0].from_node.image
w, h = im.size; px = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(px); px = px.reshape(h, w, 4)
V = np.array([v.co for v in me.vertices]); uv = np.array([l.uv for l in me.uv_layers[0].data]); li = np.array([l.vertex_index for l in me.loops]); C = np.zeros((len(V), 3)); C[li] = px[(uv[:, 1] % 1 * h).astype(int) % h, (uv[:, 0] % 1 * w).astype(int) % w, :3]
P = V - np.array(JC); t = P @ np.array(JA); ray = np.linalg.norm(P - t[:, None] * np.array(JA), axis=1)
jante = (C.max(1) < 0.3) & (np.ptp(C, axis=1) < 0.08) & (ray < 0.125) & (abs(t) < 0.2)
manche = (C.max(1) < 0.16) & ~jante; XC = float(np.percentile(V[manche] @ np.array(AV), 4)); print('jante', jante.sum(), 'poignet', XC)
lo = hi.copy(); lo.data = hi.data.copy(); lo.name = 'main'; bpy.context.scene.collection.objects.link(lo)
bm = bmesh.new(); bm.from_mesh(lo.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.verts[i] for i in np.nonzero(jante)[0]], context='VERTS'); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
# miettes de jante
vus, gr = set(), []
for v in bm.verts:
    if v in vus: continue
    pile, g = [v], []; vus.add(v)
    while pile:
        x = pile.pop(); g.append(x)
        for e in x.link_edges:
            y = e.other_vert(x)
            if y not in vus: vus.add(y); pile.append(y)
    gr.append(g)
gr.sort(key=len); print('morceaux', [len(g) for g in gr][-5:]); bmesh.ops.delete(bm, geom=[v for g in gr[:-1] for v in g], context='VERTS')
# les doigts sont creux là où ils touchaient la jante : trous rebouchés, matière 1, couleur de peau posée après la cuisson
avant = set(bm.faces); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary and (e.verts[0].co - JC).length < 0.26], sides=0); neufs = [f for f in bm.faces if f not in avant]
neufs = bmesh.ops.triangulate(bm, faces=neufs)['faces'] if neufs else []; bm.normal_update(); print('trous', len(neufs)); trou = [tuple(f.calc_center_median()) for f in neufs]
for f in neufs: f.material_index = 1
XM = max(v.co.x for v in bm.verts); bm.to_mesh(lo.data); bm.free(); lo.data.materials.append(lo.data.materials[0].copy())
seul(lo); lo.data.uv_layers.remove(lo.data.uv_layers[0])
for a in ('sharp_edge', 'custom_normal'):
    if a in lo.data.attributes: lo.data.attributes.remove(lo.data.attributes[a])
def compte():
    m = lo.data; c = np.array([m.vertices[p.vertices[0]].co.dot(AV) for p in m.polygons]); return int((c < XC).sum()), int((c >= XC).sum())
def allege(main, but):
    g = lo.vertex_groups.new(name='g'); g.add([v.index for v in lo.data.vertices if (v.co.dot(AV) < XC) == main], 1.0, 'REPLACE')
    a = compte(); n = a[0] if main else a[1]; m = lo.modifiers.new('d', 'DECIMATE'); m.vertex_group = 'g'; m.vertex_group_factor = 1000; m.ratio = max(0.01, (sum(a) - max(0, n - but)) / sum(a))
    seul(lo); bpy.ops.object.modifier_apply(modifier='d'); lo.vertex_groups.clear(); print('triangles', a, '->', compte())
allege(False, TRIS_S); allege(True, TRIS_H)
seul(lo); bpy.ops.object.shade_smooth(); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.004); bpy.ops.object.mode_set(mode='OBJECT')
# la manche prend deux fois moins de place dans la texture que la peau
me = lo.data; U = me.uv_layers.active.data; adj = collections.defaultdict(list); par = list(range(len(me.polygons)))
for p in me.polygons:
    for l in p.loop_indices: adj[(me.loops[l].vertex_index, round(U[l].uv.x, 5), round(U[l].uv.y, 5))].append(p.index)
def f(i):
    while par[i] != i: par[i] = par[par[i]]; i = par[i]
    return i
for l in adj.values():
    for q in l[1:]: par[f(q)] = f(l[0])
isl = collections.defaultdict(list)
for p in me.polygons: isl[f(p.index)].append(p)
for ps in isl.values():
    if np.mean([p.center.dot(AV) for p in ps]) > XC + 0.02:
        for p in ps:
            for l in p.loop_indices: U[l].uv *= 0.5
seul(lo); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=0.004, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.world = sc.world or bpy.data.worlds.new('w')
mat = bpy.data.materials.new('main'); mat.use_nodes = True; lo.data.materials[0] = mat; lo.data.materials[1] = mat; nt = mat.node_tree; n = nt.nodes.new('ShaderNodeTexImage'); nt.nodes.active = n
def cuit(nom, typ, ech, couleur, **k):
    im = bpy.data.images.new(nom, TEX, TEX, alpha=False); im.colorspace_settings.name = 'sRGB' if couleur else 'Non-Color'; n.image = im; sc.cycles.samples = ech
    bpy.ops.object.select_all(action='DESELECT'); hi.select_set(True); lo.select_set(True); bpy.context.view_layer.objects.active = lo
    bpy.ops.object.bake(type=typ, use_selected_to_active=True, cage_extrusion=0.012, max_ray_distance=0.04, margin=8, **k)
    im.filepath_raw = os.path.join(out, nom + '.png'); im.file_format = 'PNG'; im.save()
cuit('couleur', 'DIFFUSE', 4, True, pass_filter={'COLOR'}); cuit('relief', 'NORMAL', 4, False); cuit('ombre', 'AO', 48, False)
c = np.asarray(Image.open(out + '/couleur.png').convert('RGB')).astype(np.float32); a = np.asarray(Image.open(out + '/ombre.png').convert('L')).astype(np.float32)[..., None] / 255
g = c @ np.array([0.299, 0.587, 0.114], np.float32); c = g[..., None] + (c - g[..., None]) * 0.8   # le rendu du jeu sature déjà
k = np.clip((70 - g[..., None]) / 25, 0, 1); c = c * (1 - k) + g[..., None] * np.array([0.98, 1.0, 1.05], np.float32) * k   # manche : noir neutre
Image.fromarray(np.clip(c * (0.45 + 0.55 * a), 0, 255).astype(np.uint8)).save(out + '/tex.jpg', quality=86); Image.open(out + '/relief.png').convert('RGB').resize((512, 512), Image.LANCZOS).save(out + '/rel.jpg', quality=88)
# trous des doigts : un point de peau de la paume
me = lo.data; U = me.uv_layers.active.data; T_ = np.asarray(Image.open(out + '/tex.jpg')).astype(float); pe = []
for p in me.polygons:
    if p.material_index == 0 and p.center.dot(AV) < XC - 0.1 and (p.center - JC).length < 0.2:
        u = sum((U[l].uv for l in p.loop_indices), Vector((0, 0))) / len(p.loop_indices); q = T_[min(TEX - 1, int((1 - u.y) * TEX)), min(TEX - 1, int(u.x * TEX))]
        if q[0] > 90: pe.append((q.sum(), u.copy()))
pe.sort(key=lambda x: x[0]); u = pe[len(pe) // 3][1]; nb = 0
def sombre(p):   # liseré noir laissé par la jante au bord des doigts
    if (p.center - JC).length > 0.24 or p.center.dot(AV) > XC - 0.1: return False
    u = sum((U[l].uv for l in p.loop_indices), Vector((0, 0))) / 3
    return min(T_[min(TEX - 1, int((1 - x.y) * TEX)), min(TEX - 1, int(x.x * TEX))][0] for x in [u] + [U[l].uv for l in p.loop_indices]) < 62
for p in me.polygons:
    if p.material_index == 1 or sombre(p):
        nb += 1
        for l in p.loop_indices: U[l].uv = u
    p.material_index = 0
print('faces rebouchées', nb); me.materials.pop(index=1)
# allongement : le fond plat de la manche recule d'un bloc le long de l'avant-bras
for v in me.vertices:
    if v.co.x > XM - 0.012: v.co += AV * LONG
Z = (AV - JA * AV.dot(JA)).normalized(); X = JA.cross(Z); R = Matrix((X, JA, Z)).to_4x4()
G = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # jeu -> Blender, défait par l'export glTF
lo.data.transform(G @ Matrix.Rotation(math.radians(TOUR), 4, 'Y') @ Matrix.Scale(ECH, 4) @ R @ Matrix.Translation(-JC)); lo.data.update()
for m in list(nt.nodes): nt.nodes.remove(m)
b = nt.nodes.new('ShaderNodeBsdfPrincipled'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0], o.inputs[0]); b.inputs['Roughness'].default_value = 0.6
t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(out + '/tex.jpg'); nt.links.new(t.outputs[0], b.inputs['Base Color'])
r = nt.nodes.new('ShaderNodeTexImage'); r.image = bpy.data.images.load(out + '/rel.jpg'); r.image.colorspace_settings.name = 'Non-Color'; nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(r.outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], b.inputs['Normal'])
seul(lo); bpy.ops.export_scene.gltf(filepath=out + '/mains_plein.glb', use_selection=True, export_format='GLB', export_image_format='AUTO', export_tangents=False)
P = np.array([v.co for v in lo.data.vertices]); print('Blender bornes', P.min(0), P.max(0), 'tris', sum(len(p.vertices) - 2 for p in lo.data.polygons), 'octets', os.path.getsize(out + '/mains_plein.glb'))
