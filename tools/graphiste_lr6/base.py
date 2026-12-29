# • Graphiste · LR6 · Outils communs aux pièces des vitrines : matières, formes, personnages, lumière, rendu par plans (Blender en module Python, Cycles)
# unités : mètres, x vers la droite, y vers le fond, z vers le haut, vitre en y = 0 · lancé par cafe.py et boutiques.py, jamais seul
import bpy, math, sys, random
from mathutils import Vector
MODE = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 24
X0, X1, D, H = -0.35, 3.22, 4.6, 3.2
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; random.seed(7)
def mat(name, col, rough=.6, emit=0, metal=0, tex=None, scale=8, col2=None, trans=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if trans: b.inputs['Alpha'].default_value = trans
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if tex:
        co = n.new('ShaderNodeTexCoord'); t = n.new({'noise': 'ShaderNodeTexNoise', 'voro': 'ShaderNodeTexVoronoi', 'wave': 'ShaderNodeTexWave', 'check': 'ShaderNodeTexChecker', 'brick': 'ShaderNodeTexBrick'}[tex]); l.new(co.outputs['Object'], t.inputs['Vector']); t.inputs['Scale'].default_value = scale
        if tex in ('check', 'brick'):
            t.inputs['Color1'].default_value = (*col, 1); t.inputs['Color2'].default_value = (*col2, 1)
            if tex == 'brick': t.inputs['Mortar'].default_value = (.55, .45, .36, 1); t.inputs['Mortar Size'].default_value = .012
            l.new(t.outputs[0], b.inputs['Base Color'])
        else:
            r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*col, 1); r.color_ramp.elements[1].color = (*col2, 1)
            if tex == 'voro': r.color_ramp.interpolation = 'CONSTANT'; r.color_ramp.elements[1].position = .22; 
            else: r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .7
            l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs['Base Color'])
    return m
M = dict(plaster=mat('plaster', (.56, .36, .22), .9, tex='noise', scale=3, col2=(.64, .43, .27)), floor=mat('floor', (.52, .23, .12), .35, tex='check', scale=3.2, col2=(.74, .52, .34)),
  ceil=mat('ceil', (.46, .31, .21), .9), wood=mat('wood', (.36, .17, .07), .45, tex='wave', scale=5, col2=(.25, .11, .045)), oak=mat('oak', (.62, .38, .18), .5, tex='wave', scale=3, col2=(.5, .29, .13)),
  terr=mat('terr', (.30, .15, .10), .4, tex='voro', scale=26, col2=(.88, .82, .74)), marble=mat('marble', (.9, .87, .83), .2, tex='noise', scale=6, col2=(.72, .68, .64)), black=mat('black', (.02, .02, .022), .35), brass=mat('brass', (.85, .55, .2), .25, metal=1),
  rattan=mat('rattan', (.72, .45, .2), .7, tex='wave', scale=30, col2=(.45, .25, .1)), cush=mat('cush', (.05, .28, .26), .8), steel=mat('steel', (.7, .7, .72), .2, metal=1), cup=mat('cup', (.95, .93, .9), .3), coffee=mat('coffee', (.09, .035, .015), .3),
  bulb=mat('bulb', (1, .62, .28), emit=22), neon=mat('neon', (1, .12, .38), emit=9), led=mat('led', (1, .66, .34), emit=7), green=mat('green', (.04, .16, .035), .6), crois=mat('crois', (.75, .38, .1), .6), board=mat('board', (.025, .03, .028), .9), chalk=mat('chalk', (.9, .87, .78), .9), glass=mat('glass', (.9, .95, .95), .05, trans=.12), niche=mat('niche', (.62, .24, .17), .9), pot=mat('pot', (.62, .25, .13), .8))
G = {}   # groupes : décor (mur du fond, gauche, droite, sol, plafond), comptoir, table A, table B, lampes, plante
cur = [None]
def add(o, m=None):
    if m: o.data.materials.clear(); o.data.materials.append(M[m])
    G.setdefault(cur[0], []).append(o); return o
def box(x, y, z, w, d, h, m, bev=.008):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x + w / 2, y + d / 2, z + h / 2)); o = bpy.context.object; o.scale = (w, d, h); bpy.ops.object.transform_apply(location=False, scale=True, rotation=False)
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = min(bev, min(w, d, h) * .3); q.segments = 2
    return add(o, m)
def cyl(x, y, z, r, h, m, r2=None, v=28):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z + h / 2)); o = bpy.context.object; bpy.ops.object.shade_smooth_by_angle(); return add(o, m)
def sph(x, y, z, r, m, sz=1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=r, location=(x, y, z)); o = bpy.context.object; o.scale.z = sz; bpy.ops.object.shade_smooth(); return add(o, m)
def tube(pts, r, m, cyc=False):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 3; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = cyc; s.use_endpoint_u = True; s.order_u = 3; o = bpy.data.objects.new('t', c); S.collection.objects.link(o); c.materials.append(M[m]); G.setdefault(cur[0], []).append(o); return o
def imp(f):
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); return [o for o in bpy.data.objects if o not in old]
def gl(f, x, y, z, h, rz=0):
    new = imp(f); r = [o for o in new if o.parent is None][0]; r.rotation_mode = 'XYZ'; r.scale = [q * h for q in r.scale]; r.rotation_euler = (0, 0, rz); r.location = (x, y, z); G.setdefault(cur[0], []).extend(o for o in new if o.type == 'MESH'); return r
PEOPLE = []
def perso(f, x, y, rz, clip, h, ph):
    new = imp(f); a = [o for o in new if o.type == 'ARMATURE'][0]; ms = [o for o in new if o.type == 'MESH' and o.find_armature() is a or (o.type == 'MESH' and o.parent is a)]
    for o in new:
        if o.type == 'MESH' and o not in ms: bpy.data.objects.remove(o)
    def act(nm):
        q = [k for k in bpy.data.actions if k.name.split('.')[0].split('_')[0] == nm and k.users >= 0]; return q[-1]
    A = {k: act(k) for k in ('stand', clip)}
    for t in list(a.animation_data.nla_tracks): a.animation_data.nla_tracks.remove(t)
    def use(k): a.animation_data.action = A[k]; a.animation_data.action_slot = A[k].slots[0]
    def bounds():
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); zs = []
        for o in ms: e = o.evaluated_get(dg); me = e.to_mesh(); zs += [(e.matrix_world @ v.co).z for v in me.vertices]
        return min(zs), max(zs)
    use('stand'); S.frame_set(1); lo, hi = bounds(); k = h / (hi - lo); a.scale = [q * k for q in a.scale]; use(clip); lo2, _ = bounds()
    a.rotation_mode = 'XYZ'; a.rotation_euler = (0, 0, rz); a.location = (x, y, a.location.z - lo2); PEOPLE.append((a, A[clip], ph)); G.setdefault(cur[0], []).extend(ms); return a
R = math.radians
# ---- lumière et rendu
def aire(x, y, z, sx, sy, e, c=(1, .72, .45), rot=(0, 0, 0)):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.energy = e; l.color = c; o = bpy.data.objects.new('l', l); o.location = (x, y, z); o.rotation_euler = rot; S.collection.objects.link(o); o.visible_camera = False; return o
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .4, .42, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .25
S.render.engine = 'CYCLES'; S.cycles.samples = SPP; S.cycles.use_denoising = True; S.cycles.max_bounces = 5; S.cycles.device = 'CPU'; S.render.film_transparent = True; S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'; S.render.image_settings.color_mode = 'RGBA'; S.render.use_persistent_data = True; S.view_settings.exposure = 0
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
def pose(t):
    dgf = {}
    for a, act, ph in PEOPLE:
        f0, f1 = act.frame_range; u = f0 + ((t + ph) % 1.0) * (f1 - f0); dgf[a.name] = u
    # une image par personne : on lit chaque clip à son instant puis on fige les os
    for a, act, ph in PEOPLE:
        a.animation_data_create(); a.animation_data.action = act; a.animation_data.action_slot = act.slots[0]
        u = dgf[a.name]; S.frame_set(int(u), subframe=u - int(u)); P = {b.name: b.matrix_basis.copy() for b in a.pose.bones}; a.animation_data.action = None
        for b in a.pose.bones: b.matrix_basis = P[b.name]
    bpy.context.view_layer.update()
def voir(gs):
    for k, L in G.items():
        for o in L: o.visible_camera = gs is None or k in gs
def rend(f, rx, ry): S.render.resolution_x = rx; S.render.resolution_y = ry; S.render.filepath = os.path.abspath('r/' + f) + '.png'; bpy.ops.render.render(write_still=True)
def ortho(loc, rot, sc): cam.type = 'ORTHO'; cam.ortho_scale = sc; co.location = loc; co.rotation_euler = rot; cam.clip_end = 50; cam.clip_start = .01
# ---- communs aux boutiques : découpes de la peinture, spots, penderies
def img(n, h, x, y, z, lum=.9, ax='y', sens=1):   # découpe de la peinture, plan debout de hauteur h posé en z (ax : axe de la normale)
    I = bpy.data.images.load(os.path.abspath('d/' + n + '.png')); w = h * I.size[0] / I.size[1]; bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (w, h, 1); o.rotation_euler = (R(90), 0, 0 if ax == 'y' else R(-90) * sens); o.location = (x, y, z + h / 2)
    m = bpy.data.materials.new(n); m.use_nodes = True; T = m.node_tree; b = T.nodes['Principled BSDF']; t = T.nodes.new('ShaderNodeTexImage'); t.image = I; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Specular IOR Level'].default_value = 0; T.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = lum; T.links.new(t.outputs[1], b.inputs['Alpha']); o.data.materials.append(m); G.setdefault(cur[0], []).append(o); return o
def spots(L):
    for x, y in L: cyl(x, y, H - .02, .055, .02, 'black'); cyl(x, y, H - .03, .038, .012, 'bulb')
def vetements(a0, a1, z, f, coul):   # penderie : une barre et des vêtements vus par la tranche · f(u, v) place un point (u le long de la barre)
    u = a0 + .04
    while u < a1 - .04:
        c = random.choice(coul); nm = 'v%.2f%.2f%.2f' % c
        if nm not in M: M[nm] = mat(nm, c, .9, tex='noise', scale=14, col2=tuple(q * .72 for q in c))
        e = random.uniform(.035, .06); l = random.uniform(.75, 1.25); f(u, e, z - .06 - l, l, nm); u += e + random.uniform(.004, .02)
COUL = [(.80, .42, .36), (.86, .66, .52), (.88, .80, .68), (.55, .22, .22), (.76, .52, .38), (.30, .33, .24), (.85, .74, .60), (.62, .40, .30)]
