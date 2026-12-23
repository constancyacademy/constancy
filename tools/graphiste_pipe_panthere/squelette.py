# • Graphiste · Panthère de compagnie · squelette et poids de peau (Blender en module Python : pip install bpy)
# usage : python -I squelette.py panthere_plat.glb sortie.glb     modèle : longueur 1, pattes au sol, tête vers +z
import bpy, sys, math
from mathutils import Vector
src, out = sys.argv[-2:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
ob = next(o for o in bpy.data.objects if o.type == "MESH")
bpy.context.view_layer.objects.active = ob
ob.select_set(True)
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
me = ob.data
# repère Blender : x, -z, y  ·  on raisonne en x, y (haut), z (avant) du jeu
for v in me.vertices:
    x, y, z = v.co.x, v.co.z, -v.co.y
    x = x + .003 - .17 * (min(.18, max(-.22, z)) + .22)          # corps remis droit
    if abs(x) < .042 and -.15 < z < -.035:                      # ventre lissé entre les cuisses
        y = max(y, .232 + (-.04 - z) * .62)
    v.co = (x, -z, y)
# coutures de texture : poids calculés sur une copie soudée, puis reportés sommet par sommet
cp = ob.copy(); cp.data = me.copy(); bpy.context.collection.objects.link(cp)
bpy.ops.object.select_all(action="DESELECT"); cp.select_set(True); bpy.context.view_layer.objects.active = cp
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.object.mode_set(mode="OBJECT")
P = lambda x, y, z: Vector((x, -z, y))
B = [("hanches", None, (0, .42, -.20), (0, .43, -.07)), ("dos", "hanches", (0, .43, -.07), (0, .43, .10)), ("poitrail", "dos", (0, .43, .10), (0, .45, .24)), ("cou", "poitrail", (0, .45, .24), (-.01, .47, .345)), ("tete", "cou", (-.01, .47, .345), (-.026, .42, .48)),
     ("queue1", "hanches", (0, .43, -.285), (-.045, .27, -.335)), ("queue2", "queue1", (-.045, .27, -.335), (-.07, .14, -.375)), ("queue3", "queue2", (-.07, .14, -.375), (-.119, .09, -.422)), ("queue4", "queue3", (-.119, .09, -.422), (-.168, .18, -.482))]
for s, n in ((1, "G"), (-1, "D")):
    B += [("epaule" + n, "poitrail", (s * .062, .40, .175), (s * .066, .235, .155)), ("avantbras" + n, "epaule" + n, (s * .066, .235, .155), (s * .066, .065, .19)), ("patte" + n, "avantbras" + n, (s * .066, .065, .19), (s * .066, .015, .25)),
          ("cuisse" + n, "hanches", (s * .065, .385, -.215), (s * .074, .25, -.165)), ("jambe" + n, "cuisse" + n, (s * .074, .25, -.165), (s * .078, .135, -.268)), ("jarret" + n, "jambe" + n, (s * .078, .135, -.268), (s * .08, .04, -.23)), ("pied" + n, "jarret" + n, (s * .08, .04, -.23), (s * .08, .015, -.16))]
arm = bpy.data.objects.new("squelette", bpy.data.armatures.new("squelette")); bpy.context.collection.objects.link(arm)
bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="EDIT")
for n, p, a, b in B:
    e = arm.data.edit_bones.new(n); e.head = P(*a); e.tail = P(*b); e.roll = 0
    if p: e.parent = arm.data.edit_bones[p]
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.select_all(action="DESELECT"); cp.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.object.parent_set(type="ARMATURE_AUTO")
from mathutils.kdtree import KDTree
kd = KDTree(len(cp.data.vertices))
for i, v in enumerate(cp.data.vertices): kd.insert(v.co, i)
kd.balance()
nm = {g.index: g.name for g in cp.vertex_groups}; ob.vertex_groups.clear(); G = {n: ob.vertex_groups.new(name=n) for n, *_ in B}; vide = 0
seg = [(n, P(*a), P(*b)) for n, p, a, b in B]
for v in me.vertices:
    w = [(nm[g.group], g.weight) for g in cp.data.vertices[kd.find(v.co)[1]].groups if g.weight > .01]
    if not w:                                                  # sommet oublié par le calcul : os le plus proche
        vide += 1; d = []
        for n, a, b in seg:
            t = max(0, min(1, (v.co - a).dot(b - a) / (b - a).length_squared)); d.append(((v.co - a.lerp(b, t)).length, n))
        w = [(min(d)[1], 1)]
    w = sorted(w, key=lambda q: -q[1])[:4]; s = sum(q[1] for q in w)
    for n, k in w: G[n].add([v.index], k / s, "REPLACE")
bpy.data.objects.remove(cp)
ob.parent = arm; ob.name = "panthere"; m = ob.modifiers.new("a", "ARMATURE"); m.object = arm
for p in me.polygons: p.use_smooth = True
print("sommets", len(me.vertices), "sans poids", vide)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", export_animations=False, export_skins=True, export_yup=True, export_image_format="AUTO")
