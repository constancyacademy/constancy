# • Graphiste · BRAS1 : bras de la clim. python3 bras.py brut.glb dossier_sortie (bpy 5.3). Allège le brut Tripo, recuit couleur, ombres de contact et relief, oriente (bout de l'index à l'origine, index vers -Z, dos de la main vers +Y, avant-bras vers +Z), allonge la manche.
import bpy, sys, os, math
import numpy as np
from mathutils import Matrix, Vector
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
TRIS_H, TRIS_S, TEX = 5200, 1300, 1024
XC, XS, LONG, ECH = 0.07, 0.40, 0.72, 0.31   # poignet, début de la partie allongée, longueur ajoutée (unités du brut), mètres par unité
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
hi = [o for o in bpy.data.objects if o.type == 'MESH'][0]; hi.name = 'haut'
bpy.context.view_layer.objects.active = hi; hi.select_set(True); bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
lo = hi.copy(); lo.data = hi.data.copy(); lo.name = 'bras'; bpy.context.scene.collection.objects.link(lo)
def seul(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
seul(lo); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-5); bpy.ops.object.mode_set(mode='OBJECT')
lo.data.uv_layers.remove(lo.data.uv_layers[0])
for a in ('sharp_edge', 'custom_normal'):
    if a in lo.data.attributes: lo.data.attributes.remove(lo.data.attributes[a])
def compte():
    me = lo.data; c = np.array([me.vertices[p.vertices[0]].co.x for p in me.polygons]); return int((c < XC).sum()), int((c >= XC).sum())
def allege(main, but):
    g = lo.vertex_groups.new(name='g'); g.add([v.index for v in lo.data.vertices if (v.co.x < XC) == main], 1.0, 'REPLACE')
    a = compte(); n = a[0] if main else a[1]; tot = sum(a); m = lo.modifiers.new('d', 'DECIMATE'); m.vertex_group = 'g'; m.vertex_group_factor = 1000; m.ratio = max(0.01, (tot - max(0, n - but)) / tot)
    seul(lo); bpy.ops.object.modifier_apply(modifier='d'); lo.vertex_groups.clear(); print('triangles', a, '->', compte())
# fond de la manche : retiré, il est toujours hors de l'image
import bmesh
allege(False, TRIS_S); allege(True, TRIS_H)
bm = bmesh.new(); bm.from_mesh(lo.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.x > 0.85 and f.calc_center_median().x > 0.46], context='FACES'); bm.to_mesh(lo.data); bm.free()
seul(lo); bpy.ops.object.shade_smooth()
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.004); 
bpy.ops.object.mode_set(mode='OBJECT')
# la manche prend deux fois moins de place dans la texture que la peau
uv = lo.data.uv_layers.active.data; me = lo.data
import collections
adj = collections.defaultdict(list)
for p in me.polygons:
    for li in p.loop_indices: adj[(me.loops[li].vertex_index, round(uv[li].uv.x, 5), round(uv[li].uv.y, 5))].append(p.index)
par = list(range(len(me.polygons)))
def f(i):
    while par[i] != i: par[i] = par[par[i]]; i = par[i]
    return i
for l in adj.values():
    for q in l[1:]: par[f(q)] = f(l[0])
isl = collections.defaultdict(list)
for p in me.polygons: isl[f(p.index)].append(p.index)
for ps in isl.values():
    x = np.mean([me.polygons[i].center.x for i in ps]); k = 0.5 if x > XC + 0.02 else 1.0
    for i in ps:
        for li in me.polygons[i].loop_indices: uv[li].uv *= k
seul(lo); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=0.004, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
print('ilots', len(isl))
# cuisson
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.world = sc.world or bpy.data.worlds.new('w')
mat = bpy.data.materials.new('bras'); mat.use_nodes = True; lo.data.materials.clear(); lo.data.materials.append(mat); nt = mat.node_tree; n = nt.nodes.new('ShaderNodeTexImage'); nt.nodes.active = n
def cuit(nom, typ, ech, couleur, **k):
    im = bpy.data.images.new(nom, TEX, TEX, alpha=False); im.colorspace_settings.name = 'sRGB' if couleur else 'Non-Color'; n.image = im; sc.cycles.samples = ech
    bpy.ops.object.select_all(action='DESELECT'); hi.select_set(True); lo.select_set(True); bpy.context.view_layer.objects.active = lo
    bpy.ops.object.bake(type=typ, use_selected_to_active=True, cage_extrusion=0.012, max_ray_distance=0.04, margin=8, **k)
    im.filepath_raw = os.path.join(out, nom + '.png'); im.file_format = 'PNG'; im.save(); return im
cuit('couleur', 'DIFFUSE', 4, True, pass_filter={'COLOR'}); cuit('relief', 'NORMAL', 4, False); cuit('ombre', 'AO', 48, False)
from PIL import Image
c = np.asarray(Image.open(out + '/couleur.png').convert('RGB')).astype(np.float32); a = np.asarray(Image.open(out + '/ombre.png').convert('L')).astype(np.float32)[..., None] / 255
g = c @ np.array([0.299, 0.587, 0.114], np.float32); c = g[..., None] + (c - g[..., None]) * 0.8   # le rendu du jeu sature déjà de 18 %
k = np.clip((95 - g[..., None]) / 30, 0, 1); c = c * (1 - k) + g[..., None] * np.array([0.98, 1.0, 1.05], np.float32) * k   # manche : noir neutre, sans taches brunes
Image.fromarray(np.clip(c * (0.45 + 0.55 * a), 0, 255).astype(np.uint8)).save(out + '/tex.jpg', quality=86); Image.open(out + '/relief.png').convert('RGB').resize((512, 512), Image.LANCZOS).save(out + '/rel.jpg', quality=88)
# allongement de la manche, sur son axe
ax = Vector((1.0, 0.30, 0.03)).normalized()
for v in lo.data.vertices:
    if v.co.x > XS: v.co += ax * (min(1.0, (v.co.x - XS) / (0.5 - XS)) * LONG)
# orientation
V = np.array([v.co for v in lo.data.vertices]); T = V[V[:, 0].argmin()]; tip = Vector(V[V[:, 0] < V[:, 0].min() + 0.012].mean(0)); tip.x = float(T[0])
E_ = Vector((0.5, 0.14, 0.235)); Z = (E_ - tip).normalized(); Y = Vector((0, 1, 0)); Y = (Y - Z * Y.dot(Z)).normalized(); X = Y.cross(Z)
R = Matrix((X, Y, Z)).to_4x4()                       # repère du jeu (Y en haut)
G = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # jeu -> Blender, défait par l'export glTF
lo.data.transform(G @ Matrix.Scale(ECH, 4) @ R @ Matrix.Translation(-tip)); lo.data.update()
for m in list(nt.nodes): nt.nodes.remove(m)
b = nt.nodes.new('ShaderNodeBsdfPrincipled'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0], o.inputs[0]); b.inputs['Roughness'].default_value = 0.6
t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(out + '/tex.jpg'); nt.links.new(t.outputs[0], b.inputs['Base Color'])
r = nt.nodes.new('ShaderNodeTexImage'); r.image = bpy.data.images.load(out + '/rel.jpg'); r.image.colorspace_settings.name = 'Non-Color'; nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(r.outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], b.inputs['Normal'])
seul(lo); bpy.ops.export_scene.gltf(filepath=out + '/bras_plein.glb', use_selection=True, export_format='GLB', export_image_format='AUTO', export_tangents=False)
P = np.array([v.co for v in lo.data.vertices]); print('Blender bornes', P.min(0), P.max(0), 'tris', sum(len(p.vertices) - 2 for p in lo.data.polygons), 'octets', os.path.getsize(out + '/bras_plein.glb'))
