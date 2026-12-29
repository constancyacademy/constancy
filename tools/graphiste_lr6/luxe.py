# • Graphiste · LR7 · « Varente » (robes), « Livoro » (sacs), « Alterra » (montres) et « Velox » (baskets) en vraies pièces : même méthode que cafe.py et boutiques.py
# usage : python luxe.py <varente|livoro|alterra|velox> <vue|env|gens|tout> [échantillons], depuis un dossier qui contient p/ (personnages), e/ (découpes de decoupe2.py) et r/ (rendus)
import os, sys; QUI = sys.argv[1]; sys.argv = [sys.argv[0]] + sys.argv[2:]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'base.py'), encoding='utf-8').read())
X0, X1 = -0.8, 2.4   # la vitre va de 0 à 1,6 m : la pièce est plus large que sa vitrine
V, L, A, X = [QUI == k for k in ('varente', 'livoro', 'alterra', 'velox')]; random.seed(11 + V + 2 * L + 3 * A)
M['taupe'] = mat('taupe', (.42, .31, .23), .85, tex='noise', scale=2.5, col2=(.50, .38, .28)); M['lin'] = mat('lin', (.60, .47, .34), .9, tex='noise', scale=2.5, col2=(.68, .54, .40)); M['nuit'] = mat('nuit', (.035, .085, .075), .6, tex='noise', scale=2, col2=(.05, .115, .10))
M['noyer'] = mat('noyer', (.19, .09, .04), .4, tex='wave', scale=4, col2=(.26, .13, .06)); M['velours'] = mat('velours', (.33, .05, .07), .95); M['marbre'] = mat('marbre', (.86, .83, .79), .18, tex='noise', scale=4.5, col2=(.70, .66, .61)); M['clair'] = mat('clair', (.60, .47, .35), .9)
M['parquet'] = mat('parquet', (.30, .16, .07), .3, tex='brick', scale=2.8, col2=(.38, .21, .10)); M['dalle'] = mat('dalle', (.74, .68, .61), .16, tex='noise', scale=1.6, col2=(.55, .49, .43)); M['daim'] = mat('daim', (.62, .48, .34), 1); M['sombre'] = mat('sombre', (.06, .05, .05), .5)
_img = img
def img(n, *a, **k): return _img('../e/' + n, *a, **k)
MUR = 'taupe' if V else 'lin' if L else 'nuit' if A else 'taupe'
cur[0] = 'fond'; box(X0, D, 0, X1 - X0, .1, H, MUR, 0)
cur[0] = 'gauche'; box(X0 - .1, -.6, 0, .1, D + .6, H, MUR, 0); box(X0, -.5, 0, .02, D + .5, .12, 'noyer')
cur[0] = 'droite'; box(X1, -.6, 0, .1, D + .6, H, MUR, 0); box(X1 - .02, -.5, 0, .02, D + .5, .12, 'noyer')
cur[0] = 'sol'; box(X0, -.6, -.1, X1 - X0, D + .6, .1, 'dalle' if V or L else 'parquet', 0)
cur[0] = 'plafond'; box(X0, -.6, H, X1 - X0, D + .6, .1, 'clair', 0); spots([(x, y) for x in (-.2, .8, 1.8) for y in (.6, 1.8, 3.0, 4.1)])
def etag(xw, s, z, p=.28, y0=.5, y1=4.2, m='marbre'): box(xw if s > 0 else xw - p, y0, z, p, y1 - y0, .04, m, .005); box(xw if s > 0 else xw - .02, y0, z - .06, .02, y1 - y0, .02, 'led', 0)
def sac(x, y, z, c, t=1.0):
    nm = 's%.2f%.2f' % c[:2]
    if nm not in M: M[nm] = mat(nm, c, .4)
    w = random.uniform(.22, .30) * t; h = w * .68; box(x - w / 2, y - .07, z, w, .14, h, nm, .03); tube([(x - w * .24, y, z + h * .95), (x - w * .2, y, z + h * 1.5), (x + w * .2, y, z + h * 1.5), (x + w * .24, y, z + h * .95)], .010, nm); box(x - .02, y - .078, z + h * .55, .04, .01, .04, 'brass', 0)
CUIR = [(.05, .04, .04), (.36, .13, .05), (.76, .62, .45), (.10, .13, .20), (.45, .08, .06), (.20, .22, .14)]
def comptoir(x0, x1, y, h=1.0): box(x0, y, 0, x1 - x0, .5, h - .05, 'noyer'); [box(x0 + i * .06, y - .015, .08, .025, .02, h - .16, 'brass' if i % 6 == 0 else 'noyer', 0) for i in range(int((x1 - x0) / .06))]; box(x0 - .03, y - .05, h - .05, x1 - x0 + .06, .6, .05, 'marbre'); box(x0, y - .03, .04, x1 - x0, .012, .025, 'led', 0)
if V:
    cur[0] = 'fond'   # cabines : rideaux de velours, tringle, niches éclairées
    box(X0, D - .06, 2.35, X1 - X0, .06, .05, 'brass')
    for a, b in ((-.75, .15), (1.45, 2.35)):
        n = 15
        for i in range(n): cyl(a + (i + .5) * (b - a) / n, D - .06, 0, .036, 2.36, 'velours', v=14)
    box(.3, D - .012, 0, 1.0, .012, 2.25, 'steel', 0); tube([(.3, D - .03, 0), (.3, D - .03, 1.2), (.3, D - .03, 2.25), (.8, D - .03, 2.25), (1.3, D - .03, 2.25), (1.3, D - .03, 1.2), (1.3, D - .03, 0)], .02, 'led')
    SOIE = [(.80, .72, .60), (.05, .20, .13), (.06, .06, .08), (.55, .10, .12), (.72, .55, .38), (.12, .16, .32), (.82, .78, .72)]
    for g, xw, s in (('gauche', X0, 1), ('droite', X1, -1)):
        cur[0] = g
        for y0, y1 in ((.7, 2.2), (2.55, 4.1)):
            tube([(xw + s * .25, y0, 1.80), (xw + s * .25, (y0 + y1) / 2, 1.80), (xw + s * .25, y1, 1.80)], .013, 'brass'); vetements(y0, y1, 1.80, lambda u, e, z, l, nm: box(xw + s * .25 - .2, u, z, .4, e, l, nm, .02), SOIE)
            box(xw + (0 if s > 0 else -.3), y0 - .05, 2.15, .3, y1 - y0 + .1, .03, 'noyer'); box(xw + (0 if s > 0 else -.02), y0 - .05, 2.11, .02, y1 - y0 + .1, .02, 'led', 0)
    cur[0] = 'avant'; box(.12, .35, 0, 1.44, .7, .24, 'marbre'); img('marbreV', .235, .84, .345, .003, .95); img('robe1', 1.68, .60, .72, .235, .92); img('robe2', 1.68, 1.09, .66, .235, 1.0)
    cur[0] = 'vase'; vx, vy = .19, .42
    k, z0 = .84, .24; cyl(vx, vy, z0, .10 * k, .04 * k, 'sombre'); cyl(vx, vy, z0 + .04 * k, .095 * k, .30 * k, 'sombre', r2=.155 * k); cyl(vx, vy, z0 + .34 * k, .155 * k, .20 * k, 'sombre', r2=.10 * k); cyl(vx, vy, z0 + .54 * k, .10 * k, .10 * k, 'sombre', r2=.115 * k); M['hort'] = mat('hort', (.88, .85, .74), .9); M['tige'] = mat('tige', (.09, .22, .05), .7)
    for dx, dy, dz in ((-.13, 0, .74), (0, -.08, .72), (.14, -.02, .73), (-.08, .05, .90), (.08, .04, .90), (0, -.02, .97), (.17, .06, .86)):
        x, y, z = vx + dx * k, vy + dy * k, z0 + dz * k
        for _ in range(120): u = random.uniform(-1, 1); t = random.uniform(0, 6.28); r = .088 * k; c = math.sqrt(1 - u * u); sph(x + r * c * math.cos(t), y + r * c * math.sin(t), z + r * u, .015, 'hort', .8)
        sph(x, y, z, .082 * k, 'hort'); sph(vx + dx * k * .8, y, z - .10 * k, .06 * k, 'tige', .5)
    cur[0] = 'lustre'; lx, ly = .88, 2.0
    for r, z in ((.40, 2.42), (.32, 2.24)):
        tube([(lx + r * math.cos(a), ly + r * math.sin(a), z) for a in [i * math.pi / 14 for i in range(28)]], .014, 'led', True); tube([(lx + r * math.cos(a), ly + r * math.sin(a), z + .025) for a in [i * math.pi / 14 for i in range(28)]], .014, 'brass', True)
        for i in range(44): a = i * math.pi / 22; cyl(lx + r * math.cos(a), ly + r * math.sin(a), z - .13, .008, .12, 'cup', v=8)
    for a in (0, 2.1, 4.2): cyl(lx + .3 * math.cos(a), ly + .3 * math.sin(a), 2.42, .005, H - 2.42, 'black')
    P1, P2, PX, PY = 'p/c1_d.glb', 'p/c4_d.glb', 1.0, 3.1
if L:
    cur[0] = 'fond'
    for k in range(4):
        z = .62 + k * .55; box(-.6, D - .3, z, 2.8, .3, .04, 'marbre'); box(-.58, D - .03, z - .06, 2.76, .02, .02, 'led', 0)
        for q in range(6): sac(-.35 + q * .46, D - .16, z + .04, CUIR[(q * 5 + k * 2) % 6])
    for g, xw, s in (('gauche', X0, 1), ('droite', X1, -1)):
        cur[0] = g
        for k in range(3):
            z = .75 + k * .58; etag(xw, s, z)
            for q in range(7): n = (q * 2 + k * 3 + (s > 0)) % 5; o = ('sac1', 'sac2', 'sac3', 'sac5', 'sac4')[n]; img(o, (.28, .30, .30, .26, .28)[n], xw + s * .16, .8 + q * .5, z + .04, .85, 'x', -s)
    cur[0] = 'avant'; box(.11, .45, 0, 1.39, .5, .565, 'marbre'); img('marbreL', .55, .805, .445, .005, .9); box(.40, .55, 1.70, 1.06, .32, .045, 'marbre'); box(.05, .5, 1.135, 1.06, .38, .045, 'marbre'); box(1.0, .5, .915, .52, .38, .045, 'marbre')
    for x, z0, z1 in ((.44, .565, 1.74), (1.40, .565, 1.74)): cyl(x, .86, z0, .012, z1 - z0 + .55, 'brass')
    for x, w, z in ((.42, 1.02, 1.68), (.07, 1.0, 1.115), (1.02, .48, .895)): box(x, .80, z, w, .03, .018, 'led', 0)
    def anse(x, z, r, h, m='black', y=.66): tube([(x - r, y, z), (x - r * .92, y, z + h * .6), (x - r * .4, y, z + h), (x + r * .4, y, z + h), (x + r * .92, y, z + h * .6), (x + r, y, z)], .010, m)
    M['cuir2'] = mat('cuir2', (.20, .07, .03), .4)
    img('sac1', .48, .96, .70, 1.735, .95); img('sac2', .445, .62, .68, 1.17, .95); anse(.625, 1.40, .095, .20, 'cuir2'); img('sac3', .42, 1.17, .72, 1.17, .92); img('sac4', .375, 1.28, .62, .95, 1.0); anse(1.28, 1.13, .075, .17, y=.60); img('sac5', .485, .47, .62, .555, 1.05); anse(.47, .86, .10, .17, y=.60)
    for i, c in enumerate(((.08, .14, .26), (.03, .03, .05), (.16, .06, .04))): nm = 'pf%d' % i; M[nm] = mat(nm, c, .4); box(.78 + i * .235, .55, .565, .16, .05, .13, nm, .01); box(.85 + i * .235, .542, .63, .025, .008, .02, 'brass', 0)
    cyl(.22, .66, 1.18, .125, .24, 'brass'); gl('p/plante_d.glb', .22, .66, 1.49, .62, R(10))
    cur[0] = 'comptoir'; comptoir(-.35, 1.45, 3.0); box(-.1, 3.1, 1.0, .5, .02, .32, 'black'); box(-.08, 3.09, 1.02, .46, .01, .28, 'daim', 0); sac(.85, 3.2, 1.0, CUIR[1], 1.1); cyl(1.25, 3.2, 1.0, .05, .16, 'cup', r2=.035); [sph(1.25 + random.uniform(-.1, .1), 3.2 + random.uniform(-.08, .08), 1.22 + random.uniform(0, .14), .035, 'green' if i % 3 else 'cup') for i in range(26)]
    P1 = None
if A:
    cur[0] = 'fond'; box(X0, D - .03, 0, X1 - X0, .03, 1.0, 'noyer'); box(X0, D - .04, 1.0, X1 - X0, .04, .03, 'brass')
    for i in range(9): box(X0 + i * .4 - .006, D - .012, 1.03, .012, .012, H - 1.03, 'brass', 0)
    cx0, cz0 = .1, 1.95; o = cyl(cx0, D, cz0, .52, .03, 'marbre', v=64); o.rotation_euler = (R(90), 0, 0); o.location = (cx0, D - .02, cz0); tube([(cx0 + .54 * math.cos(a), D - .05, cz0 + .54 * math.sin(a)) for a in [i * math.pi / 16 for i in range(32)]], .025, 'brass', True); tube([(cx0 + .60 * math.cos(a), D - .012, cz0 + .60 * math.sin(a)) for a in [i * math.pi / 16 for i in range(32)]], .012, 'led', True)
    for i in range(12): a = i * math.pi / 6; r1 = .38 if i % 3 else .34; tube([(cx0 + r * math.cos(a), D - .05, cz0 + r * math.sin(a)) for r in (r1, (r1 + .47) / 2, .47)], .010, 'black')
    for a, r in ((60, .36), (150, .24)): tube([(cx0 + k * r * math.cos(R(a)), D - .06, cz0 + k * r * math.sin(R(a))) for k in (-.15, .5, 1)], .013, 'black')
    for g, xw, s in (('gauche', X0, 1), ('droite', X1, -1)):
        cur[0] = g; box(xw - (0 if s > 0 else .03), -.5, 0, .03, D + .5, 1.0, 'noyer')
        for q in range(4):
            y = .7 + q * .95; box(xw - (0 if s > 0 else .014), y, 1.25, .014, .62, .95, 'daim', 0); tube([(xw + s * .02, y, 1.25), (xw + s * .02, y, 1.7), (xw + s * .02, y, 2.2), (xw + s * .02, y + .31, 2.2), (xw + s * .02, y + .62, 2.2), (xw + s * .02, y + .62, 1.7), (xw + s * .02, y + .62, 1.25), (xw + s * .02, y + .31, 1.25)], .014, 'led', True)
            for k in range(2): box(xw - (0 if s > 0 else .16), y + .03, 1.38 + k * .42, .16, .56, .015, 'brass', 0); [img('montre%d' % ((q + k + j) % 4), .24, xw + s * .1, y + .12 + j * .19, 1.40 + k * .42, 1.0, 'x', -s) for j in range(3)]
    cur[0] = 'avant'; box(.07, .35, 0, 1.51, .42, .62, 'marbre'); img('marbreA', .61, .825, .345, .003, .9); box(.05, .33, .62, 1.55, .46, .02, 'brass', 0)
    for x, n in ((.31, 0), (.69, 1), (1.04, 2), (1.35, 3)): box(x - .13, .42, .64, .26, .22, .07, 'marbre'); box(x - .055, .48, .71, .11, .1, .13, 'sombre'); img('montre%d' % n, .27, x, .47, .82, 1.0)
    for x in (.06, .82, 1.585): box(x - .004, .34, .64, .008, .008, .68, 'glass', 0)
    box(.056, .335, 1.315, 1.53, .43, .010, 'glass', 0); box(.056, .335, 1.31, 1.53, .008, .016, 'steel', 0); box(.056, .335, .64, 1.53, .004, .67, 'glass', 0).data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .12
    cur[0] = 'panneau'; box(.53, .95, 0, .66, .10, 2.22, 'black'); img('panneau', 1.04, .86, .945, 1.16, .95); box(.555, .94, .02, .61, .005, 1.14, 'marbre', 0)
    cur[0] = 'comptoir'; comptoir(.2, 1.9, 3.1, .86); img('montre2', .22, .6, 3.2, .86); img('montre0', .22, .85, 3.2, .86); box(1.3, 3.2, .86, .38, .28, .05, 'velours', .02); cyl(1.75, 3.3, .86, .05, .02, 'brass'); cyl(1.75, 3.3, .88, .008, .3, 'brass'); sph(1.75, 3.3, 1.22, .09, 'bulb', .7)
    P1, P2, PX, PY = 'p/c5_d.glb', 'p/c2_d.glb', .75, 2.3
if X:
    cur[0] = 'fond'
    for i in range(40): box(X0 + i * .08, D - .035, 0, .045, .035, H, 'noyer', 0)
    for k in range(4):
        z = .65 + k * .52; box(-.55, D - .3, z, 2.7, .27, .035, 'marbre'); box(-.53, D - .06, z - .06, 2.66, .02, .02, 'led', 0)
        for q in range(6): img('velox%d' % ((q + k * 3) % 4), .17, -.3 + q * .44, D - .18, z + .035, .95)
    for g, xw, s in (('gauche', X0, 1), ('droite', X1, -1)):
        cur[0] = g
        for i in range(58): box(xw - (0 if s > 0 else .03), -.4 + i * .086, 0, .03, .05, H, 'noyer', 0)
        for k in range(4):
            z = .62 + k * .5; etag(xw, s, z, .26)
            for q in range(8): img('velox%d' % ((q * 3 + k * 2 + (q > 3)) % 4), .17, xw + s * .15, .75 + q * .46, z + .04, 1.0, 'x', -s)
    cur[0] = 'avant'
    for i in range(18): box(.36 + i * .045, .80, 0, .026, .04, 2.42, 'oak', 0)
    box(.35, .84, 0, .82, .015, 2.42, 'noyer', 0); box(.33, .40, 0, .86, .46, .05, 'marbre')
    for i, z in enumerate((1.82, 1.43, 1.02, .62)): box(.35, .46, z, .82, .36, .05, 'marbre'); box(.37, .77, z - .022, .78, .02, .02, 'led', 0); w = (.53, .54, .56, .53)[i]; img('velox%d' % i, w * (106 / 252, 108 / 256, 128 / 268, 120 / 252)[i], .75, .62, z + .048, .98)
    cur[0] = 'palmier'; cyl(1.42, .55, 0, .21, .62, 'brass', v=40); gl('p/plante_d.glb', 1.42, .55, .40, 1.45, R(30))
    cur[0] = 'comptoir'; box(.1, 2.55, .36, 1.5, .5, .1, 'daim', .04); [box(x, 2.62, 0, .05, .36, .36, 'brass') for x in (.2, 1.45)]; img('velox2', .2, .5, 2.7, .46, 1.0); box(1.0, 2.62, .46, .32, .2, .12, 'marbre', .005)
    P1 = None
if P1:
    cur[0] = 'gens'; perso(P1, PX - .42, PY, R(62), 'stand', 1.72, 0); perso(P2, PX + .42, PY, R(-62), 'stand', 1.80, .5)
    for o in G['gens']: o.visible_glossy = False
k = 1.25 if A else 1.0
aire(.8, 2.2, H - .3, 2.4, 3.6, 58 * k, (1, .78, .55)); aire(.8, 0, 2.7, 2.6, .7, 32 * k, (1, .82, .62), (R(62), 0, 0))
pose(0); W = X1 - X0; cx = (X0 + X1) / 2; q = QUI + '_'
def carte(g, n, x, y, z, w, h, rx, a=0): voir({g}); ortho((x, y - 2, z + 2 * math.tan(R(a))), (R(90 - a), 0, 0), max(w, h)); rend(q + n, rx, round(rx * h / w))
if MODE in ('vue', 'tout'): voir(None); cam.type = 'PERSP'; cam.angle = R(58); co.location = (.8, -2.3, 1.62); co.rotation_euler = (R(89), 0, 0); rend(q + 'vue', 480, 480)
if MODE in ('env', 'tout'):
    for o in G.get('gens', []): o.hide_render = True   # ni ombre ni reflet figé des personnes dans le décor
    carte('fond', 'fond', cx, D - 1, H / 2, W, H, 341); voir({'droite'}); ortho((cx, D / 2, H / 2), (R(90), 0, R(-90)), D); rend(q + 'mur', 341, 237)
    if V or X: voir({'sol'}); ortho((cx, D / 2, 1.5), (0, 0, 0), D); rend(q + 'sol', 178, 256)
    if V: voir({'plafond'}); ortho((cx, D / 2, 1.5), (R(180), 0, 0), D); rend(q + 'plafond', 178, 256); carte('avant', 'avant', .84, .7, .97, 1.52, 1.96, 232, 3); carte('vase', 'vase', .19, .42, .74, .50, 1.07, 84, 3); carte('lustre', 'lustre', .88, 2, 2.62, .9, 1.1, 130, 2)
    if L: carte('avant', 'avant', .79, .7, 1.14, 1.54, 2.28, 225, 3); carte('comptoir', 'comptoir', .55, 3, .66, 1.94, 1.36, 232, 5)
    if A: carte('avant', 'avant', .825, .5, .66, 1.60, 1.40, 234, 4); carte('panneau', 'panneau', .86, .95, 1.11, .68, 2.24, 100, 0); carte('comptoir', 'comptoir', 1.05, 3.1, .66, 1.94, 1.36, 232, 5)
    if X: carte('avant', 'avant', .76, .62, 1.22, .88, 2.46, 142, 2); carte('palmier', 'palmier', 1.45, .55, 1.0, 1.0, 2.06, 144, 2); carte('comptoir', 'comptoir', .85, 2.7, .34, 1.56, .72, 190, 5)
if MODE in ('gens', 'tout') and P1:
    for o in G['gens']: o.hide_render = False
    for f in range(8): pose(f / 8); carte('gens', 'g%d' % f, PX, PY, .9, 1.44, 1.8, 192)
