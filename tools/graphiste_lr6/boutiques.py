# • Graphiste · LR6 · « Luma Atelier » (vêtements) et « Sole Gallery » (baskets) en vraies pièces : même méthode que le café (cafe.py)
# usage : python boutiques.py <luma|sole> <vue|env|gens|tout> [échantillons], depuis un dossier qui contient p/ (personnages), d/ (découpes de decoupe.py) et r/ (rendus)
import os, sys; QUI = sys.argv[1]; sys.argv = [sys.argv[0]] + sys.argv[2:]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'base.py'), encoding='utf-8').read())
M['creme'] = mat('creme', (.62, .46, .32), .9, tex='noise', scale=2.5, col2=(.70, .54, .39)); M['chene'] = mat('chene', (.50, .30, .15), .4, tex='brick', scale=2.6, col2=(.60, .38, .20)); M['beton'] = mat('beton', (.42, .34, .27), .35, tex='noise', scale=2, col2=(.55, .45, .35)); M['tapis'] = mat('tapis', (.66, .50, .36), 1)
M['boucle'] = mat('boucle', (.80, .70, .58), 1, tex='noise', scale=60, col2=(.62, .52, .41)); M['clair'] = mat('clair', (.68, .53, .38), .9); M['miroir'] = mat('miroir', (.55, .47, .40), .08, metal=1)
def img(n, h, x, y, z, lum=.9, ax='y', sens=1):   # découpe de la peinture, plan debout de hauteur h posé en z (ax : axe de la normale)
    I = bpy.data.images.load(os.path.abspath('d/' + n + '.png')); w = h * I.size[0] / I.size[1]; bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (w, h, 1); o.rotation_euler = (R(90), 0, 0 if ax == 'y' else R(-90) * sens); o.location = (x, y, z + h / 2)
    m = bpy.data.materials.new(n); m.use_nodes = True; T = m.node_tree; b = T.nodes['Principled BSDF']; t = T.nodes.new('ShaderNodeTexImage'); t.image = I; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Specular IOR Level'].default_value = 0; T.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = lum; T.links.new(t.outputs[1], b.inputs['Alpha']); o.data.materials.append(m); G.setdefault(cur[0], []).append(o); return o
R = math.radians
LUMA = QUI == 'luma'
cur[0] = 'fond'; box(X0, D, 0, X1 - X0, .1, H, 'creme', 0)
cur[0] = 'gauche'; box(X0 - .1, -.6, 0, .1, D + .6, H, 'creme', 0); box(X0, -.5, 0, .02, D + .5, .12, 'clair')
cur[0] = 'droite'; box(X1, -.6, 0, .1, D + .6, H, 'creme', 0); box(X1 - .02, -.5, 0, .02, D + .5, .12, 'clair')
cur[0] = 'sol'; box(X0, -.6, -.1, X1 - X0, D + .6, .1, 'chene' if LUMA else 'beton', 0)
cur[0] = 'plafond'; box(X0, -.6, H, X1 - X0, D + .6, .1, 'clair', 0)
def spots(L):
    for x, y in L: cyl(x, y, H - .02, .055, .02, 'black'); cyl(x, y, H - .03, .038, .012, 'bulb')
def vetements(a0, a1, z, f, coul):   # penderie : une barre et des vêtements vus par la tranche · f(u, v) place un point (u le long de la barre)
    u = a0 + .04
    while u < a1 - .04:
        c = random.choice(coul); nm = 'v%.2f%.2f%.2f' % c
        if nm not in M: M[nm] = mat(nm, c, .9, tex='noise', scale=14, col2=tuple(q * .72 for q in c))
        e = random.uniform(.035, .06); l = random.uniform(.75, 1.25); f(u, e, z - .06 - l, l, nm); u += e + random.uniform(.004, .02)
COUL = [(.80, .42, .36), (.86, .66, .52), (.88, .80, .68), (.55, .22, .22), (.76, .52, .38), (.30, .33, .24), (.85, .74, .60), (.62, .40, .30)]
if LUMA:
    cur[0] = 'fond'; ax, ar = 1.43, .55
    box(ax - ar, D - .012, 0, 2 * ar, .012, 1.75, 'miroir', 0); o = cyl(ax, D - .008, 1.74, ar, .012, 'miroir', v=64); o.rotation_euler = (R(90), 0, 0); o.location = (ax, D - .008, 1.75)
    tube([(ax - ar, D - .03, 0), (ax - ar, D - .03, 1.0), (ax - ar, D - .03, 1.75)] + [(ax - ar * math.cos(a * math.pi / 10), D - .03, 1.75 + ar * math.sin(a * math.pi / 10)) for a in range(1, 10)] + [(ax + ar, D - .03, 1.75), (ax + ar, D - .03, 1.0), (ax + ar, D - .03, 0)], .026, 'led')
    for sx in (-.28, 2.3):   # niches du fond : sacs et boîtes éclairés
        for k in range(4): z = .55 + k * .5; box(sx, D - .24, z, .8, .24, .03, 'oak'); box(sx + .02, D - .03, z - .05, .76, .02, .02, 'led', 0)
        for k in range(4):
            for q in range(3):
                z = .58 + k * .5; c = random.choice(COUL); nm = 's%.2f%.2f' % c[:2]
                if nm not in M: M[nm] = mat(nm, c, .5)
                x = sx + .08 + q * .25; box(x, D - .2, z, .17, .12, random.uniform(.12, .17), nm, .02); tube([(x + .04, D - .14, z + .13), (x + .05, D - .14, z + .24), (x + .12, D - .14, z + .24), (x + .13, D - .14, z + .13)], .008, 'brass')
    for g, xw, s in (('gauche', X0, 1), ('droite', X1, -1)):
        cur[0] = g
        for y0, y1 in ((.9, 2.35), (2.7, 4.2)):
            tube([(xw + s * .25, y0, 1.72), (xw + s * .25, (y0 + y1) / 2, 1.72), (xw + s * .25, y1, 1.72)], .013, 'brass')
            for y in (y0, y1): tube([(xw, y, 1.72), (xw + s * .12, y, 1.72), (xw + s * .25, y, 1.72)], .012, 'brass')
            vetements(y0, y1, 1.72, lambda u, e, z, l, nm: box(xw + s * .25 - .2, u, z, .4, e, l, nm, .02), COUL); box(xw + (0 if s > 0 else -.3), y0 - .05, 2.12, .3, y1 - y0 + .1, .03, 'oak'); box(xw + (0 if s > 0 else -.02), y0 - .05, 2.08, .02, y1 - y0 + .1, .02, 'led', 0)
    cur[0] = 'socles'; box(-.15, .30, 0, 1.45, .75, .09, 'marble'); box(1.78, .30, 0, .98, .75, .09, 'marble'); cur[0] = 'vitrineL'; img('mannequin1', 1.86, .30, .68, .085); box(.62, .42, .09, .42, .36, .36, 'marble'); gl('p/plante_d.glb', -.02, .42, .09, .72, R(10))
    sph(.83, .6, .56, .15, 'rattan', .78); tube([(.72, .6, .64), (.75, .6, .82), (.83, .6, .87), (.91, .6, .82), (.94, .6, .64)], .02, 'rattan')
    cur[0] = 'vitrineR'; img('mannequin2', 1.90, 2.27, .68, .085)
    cur[0] = 'table'; tx, ty = 1.35, 2.35; cyl(tx, ty, 0, .30, .78, 'oak', v=40); 
    for i in range(24): a = i * math.pi / 12; cyl(tx + .30 * math.cos(a), ty + .30 * math.sin(a), 0, .034, .78, 'oak', v=10)
    cyl(tx, ty, .78, .44, .045, 'marble', v=48); cyl(tx + .05, ty, .825, .07, .2, 'cup', r2=.045); M['fleur'] = mat('fleur', (.85, .06, .32), .7); M['fleur2'] = mat('fleur2', (.95, .25, .5), .7)
    for i in range(70): a = random.uniform(0, 6.28); r = random.uniform(0, .24); h = random.uniform(0, 1); x, y, z = tx + .05 + r * math.cos(a), ty + r * math.sin(a), 1.08 + h * .32 * (1 - r * 2) ; sph(x, y, z, random.uniform(.025, .045), random.choice(['fleur', 'fleur', 'fleur2', 'green']), .8)
    box(tx - .34, ty - .12, .825, .16, .1, .1, 'cush', .01); box(tx - .3, ty - .1, .925, .09, .07, .05, 'brass', .01)
    cur[0] = 'lustre'; cyl(tx, ty, 2.75, .006, .45, 'black')
    for k, (r, z) in enumerate(((.30, 2.45), (.22, 2.28))): M['abat'] = M.get('abat') or mat('abat', (1, .70, .42), .8, emit=.85); cyl(tx, ty, z, r, .16, 'abat', v=48); [tube([(tx + (r + .003) * math.cos(a), ty + (r + .003) * math.sin(a), q) for a in [j * math.pi / 12 for j in range(24)]], .008, 'brass', True) for q in (z, z + .16)]
    cur[0] = 'plafond'; spots([(x, y) for x in (.2, 1.43, 2.6) for y in (.7, 1.9, 3.1, 4.1)])
    cur[0] = 'sol'; box(.45, 1.3, 0, 1.9, 2.1, .012, 'tapis', 0)
    P1, P2, PX, PY = 'p/c3_d.glb', 'p/c6_d.glb', 1.85, 3.35
else:
    cur[0] = 'fond'; box(.95, D - .04, 1.12, 1.0, .04, 1.42, 'oak'); img('tableau', 1.30, 1.45, D - .05, 1.18, .95); box(-.2, D - .5, 0, .95, .5, .45, 'terr'); box(2.35, D - .012, 0, .75, .012, 2.2, 'niche', 0); tube([(2.35, D - .03, 0), (2.35, D - .03, 1.2), (2.35, D - .03, 2.2), (2.72, D - .03, 2.2), (3.1, D - .03, 2.2), (3.1, D - .03, 1.2), (3.1, D - .03, 0)], .02, 'led')
    n = 0
    for g, xw, s in (('gauche', X0, 1), ('droite', X1, -1)):
        cur[0] = g
        for k in range(4):
            z = .72 + k * .46; box(xw if s > 0 else xw - .28, .5, z, .28, 3.7, .04, 'boucle', .005); box(xw if s > 0 else xw - .02, .5, z + .33, .02, 3.7, .018, 'led', 0)
            for q in range(8): img('basket%d' % ((n * 3 + q + k * 2) % 7), .21, xw + s * .16, .75 + q * .46, z + .04, 1.0, 'x', -s); n += 1
    cur[0] = 'socle'; box(.42, .85, 0, .52, .5, .82, 'terr', .012); img('basket7', .24, .68, 1.08, .82, 1.0)
    for a, b in ((.44, .87), (.92, .87), (.44, 1.33), (.92, 1.33)): box(a - .006, b - .006, .82, .012, .012, .46, 'glass', 0)
    box(.434, .864, 1.28, .492, .472, .012, 'glass', 0)
    cur[0] = 'pouf'; o = sph(2.15, 1.35, .27, .40, 'boucle', .68); o.scale = (1, .85, .68)
    cur[0] = 'banc'; box(1.0, 2.5, .36, 1.15, .42, .1, 'boucle', .04); [box(x, 2.55, 0, .05, .32, .36, 'black') for x in (1.08, 2.0)]; img('basket1', .2, 1.3, 2.7, .46, 1.0)
    cur[0] = 'plafond'
    for x in (.4, 2.4): box(x, .3, H - .06, .04, 4.0, .04, 'black'); [(cyl(x + .02, y, H - .24, .05, .17, 'black'), cyl(x + .02, y, H - .25, .04, .012, 'bulb')) for y in (.8, 1.8, 2.8, 3.8)]
    P1, P2, PX, PY = 'p/c7_d.glb', 'p/c4_d.glb', 1.3, 3.35
cur[0] = 'gens'; perso(P1, PX - .42, PY, R(62), 'stand', 1.74, 0); perso(P2, PX + .42, PY, R(-62), 'stand', 1.76, .5)
for o in G['gens']: o.visible_glossy = False   # pas de reflet figé d'une personne dans le miroir
aire(1.43, 2.2, H - .3, 2.6, 3.6, 62, (1, .78, .55)); aire(1.43, 0, 2.7, 2.8, .7, 32, (1, .82, .62), (R(62), 0, 0))
pose(0); W = X1 - X0; cx = (X0 + X1) / 2; q = QUI + '_'
def carte(g, n, x, y, z, w, h, rx, a=0): voir({g, 'socles'} if g.startswith('vitrine') else {g}); ortho((x, y - 2, z + 2 * math.tan(R(a))), (R(90 - a), 0, 0), max(w, h)); rend(n, rx, round(rx * h / w))
if MODE in ('vue', 'tout'): voir(None); cam.type = 'PERSP'; cam.angle = R(58); co.location = (1.43, -2.6, 1.62); co.rotation_euler = (R(89), 0, 0); rend(q + 'vue', 600, 450)
if MODE in ('env', 'tout'):
    carte('fond', q + 'fond', cx, D - 1, H / 2, W, H, 448)
    voir({'droite'}); ortho((cx, D / 2, H / 2), (R(90), 0, R(-90)), D); rend(q + 'mur', 448, 312)
    if LUMA:
        voir({'sol', 'socles'}); ortho((cx, D / 2, 1.5), (0, 0, 0), D); rend(q + 'sol', 200, 258); voir({'plafond'}); ortho((cx, D / 2, 1.5), (R(180), 0, 0), D); rend(q + 'plafond', 200, 258)
        carte('vitrineL', q + 'vitrineL', .54, .68, 1.04, 1.54, 2.08, 292, 3); carte('vitrineR', q + 'vitrineR', 2.27, .68, 1.04, 1.04, 2.08, 198, 3); carte('table', q + 'table', 1.35, 2.35, .72, 1.0, 1.5, 180, 6); carte('lustre', q + 'lustre', 1.35, 2.35, 2.72, .7, .96, 132)
    else:
        voir({'sol'}); ortho((cx, D / 2, 1.5), (0, 0, 0), D); rend(q + 'sol', 200, 258)
        carte('socle', q + 'socle', .68, 1.1, .66, .66, 1.36, 150, 5); carte('pouf', q + 'pouf', 2.15, 1.35, .29, .88, .62, 170, 5); carte('banc', q + 'banc', 1.57, 2.7, .34, 1.24, .72, 190, 5)
if MODE in ('gens', 'tout'):
    for f in range(8): pose(f / 8); carte('gens', q + 'g%d' % f, PX, PY, .9, 1.44, 1.8, 192)
