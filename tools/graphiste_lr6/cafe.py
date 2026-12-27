# • Graphiste · LR6 · Le café en vraie pièce : décor modelé, éclairé et rendu par Blender (Cycles), découpé en plans pour le shader des vitrines
# usage : python cafe.py <vue|env|plante|gens|tout> [échantillons], depuis un dossier qui contient p/ (personnages et plante au format de Blender) et r/ (rendus)
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'base.py'), encoding='utf-8').read())
# ---- décor
cur[0] = 'fond'; box(X0, D, 0, X1 - X0, .1, H, 'plaster', 0)
cur[0] = 'gauche'; box(X0 - .1, -.6, 0, .1, D + .6, H, 'plaster', 0)
cur[0] = 'droite'; box(X1, -.6, 0, .1, D + .6, H, 'plaster', 0)
cur[0] = 'sol'; box(X0, -.6, -.1, X1 - X0, D + .6, .1, 'floor', 0)
cur[0] = 'plafond'; box(X0, -.6, H, X1 - X0, D + .6, .1, 'ceil', 0)
for i in range(6): box(X0, .3 + i * .8, H - .13, X1 - X0, .11, .13, 'wood')
# mur du fond : étagères à bouteilles éclairées, ardoise, arche et palmier de néon
cur[0] = 'fond'
box(X0, D - .04, 0, 2.2, .04, 1.0, 'wood')
for k in range(3):
    z = 1.42 + k * .46; box(-.2, D - .26, z, 1.35, .26, .035, 'wood'); box(-.18, D - .03, z - .05, 1.31, .02, .02, 'led', 0)
    x = -.14
    while x < 1.06:
        c = random.choice([(.12, .25, .07), (.45, .16, .03), (.62, .1, .08), (.75, .6, .35), (.05, .11, .06), (.8, .76, .68)]); nm = 'b%.2f%.2f' % c[:2]
        if nm not in M: M[nm] = mat(nm, c, .15)
        r = random.uniform(.03, .042); h = random.uniform(.2, .3)
        if random.random() < .75: cyl(x, D - .13, z + .035, r, h * .62, nm); cyl(x, D - .13, z + .035 + h * .62, r, h * .16, nm, r2=.013); cyl(x, D - .13, z + .035 + h * .78, .013, h * .24, nm)
        else: cyl(x, D - .13, z + .035, .04, .09, 'cup'); cyl(x, D - .13, z + .125, .04, .09, 'cup')
        x += random.uniform(.085, .12)
box(1.28, D - .035, 1.55, .72, .035, 1.05, 'board'); box(1.25, D - .02, 1.52, .78, .02, 1.11, 'oak')
for i in range(7): box(1.36, D - .042, 2.42 - i * .125, random.uniform(.25, .4), .008, .028 if i else .05, 'chalk', 0); box(1.82, D - .042, 2.42 - i * .125, .09, .008, .028, 'chalk', 0) if i else None
ax, ar = 2.62, .42
box(ax - ar, D - .012, 0, 2 * ar, .012, 1.9, 'niche', 0); o = cyl(ax, D - .006, 1.9 - .006, ar, .012, 'niche', v=64); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (ax, D - .008, 1.9)
tube([(ax - ar, D - .03, 0)] + [(ax - ar, D - .03, 1.0), (ax - ar, D - .03, 1.9)] + [(ax - ar * math.cos(a * math.pi / 10), D - .03, 1.9 + ar * math.sin(a * math.pi / 10)) for a in range(1, 10)] + [(ax + ar, D - .03, 1.9), (ax + ar, D - .03, 1.0), (ax + ar, D - .03, 0)], .022, 'led')
tube([(ax - .06, D - .06, 1.25), (ax - .02, D - .06, 1.5), (ax + .03, D - .06, 1.78)], .013, 'neon')
for a in (-160, -130, -95, -60, -25, 5): 
    t = math.radians(a + 90); q = [(ax + .03 + math.sin(t) * s * .3, D - .06, 1.78 + (math.cos(t) * s * .3 - (s * s) * .12) + .06 * s) for s in (0, .35, .7, 1)]; tube(q, .011, 'neon')
# mur de gauche : lambris, miroir rond, banquette · mur de droite : cadres, applique
cur[0] = 'gauche'; box(X0, -.5, 0, .03, D + .5, 1.05, 'cush'); box(X0, -.5, 1.05, .05, D + .5, .05, 'oak')
for y in (.9, 2.1, 3.2): tube([(X0 + .03, y + .3 * math.cos(a), 1.85 + .3 * math.sin(a)) for a in [i * math.pi / 8 for i in range(16)]], .02, 'brass', True); o = cyl(X0, y, 1.85, .29, .01, 'steel', v=48); o.rotation_euler = (0, math.pi / 2, 0); o.location = (X0 + .012, y, 1.85)
cur[0] = 'droite'; box(X1 - .03, -.5, 0, .03, D + .5, 1.05, 'cush'); box(X1 - .05, -.5, 1.05, .05, D + .5, .05, 'oak')
for i, (y, c) in enumerate([(.7, (.85, .35, .25)), (1.6, (.1, .45, .5)), (2.5, (.9, .6, .2)), (3.4, (.6, .15, .35))]):
    M['a%d' % i] = mat('a%d' % i, c, .6, tex='wave', scale=1.3 + i * .4, col2=(.95, .82, .62)); box(X1 - .035, y - .28, 1.45, .035, .56, .76, 'oak'); box(X1 - .042, y - .24, 1.49, .01, .48, .68, 'a%d' % i, 0)
# ---- comptoir
cur[0] = 'comptoir'; CX0, CX1, CY = X0, 1.95, 3.15
box(CX0, CY, 0, CX1 - CX0, .55, 1.0, 'terr'); box(CX0, CY - .04, 1.0, CX1 - CX0 + .04, .63, .05, 'oak'); box(CX0, CY - .012, .06, CX1 - CX0, .012, .03, 'led', 0)
box(.95, CY + .02, 1.05, .85, .4, .02, 'oak'); box(.95, CY + .02, 1.40, .85, .4, .015, 'brass')
for x in (.95, 1.785): box(x, CY + .02, 1.05, .015, .015, .36, 'brass')
for k in range(2):
    box(.97, CY + .06, 1.075 + k * .16, .81, .32, .01, 'marble')
    for i in range(7): o = sph(1.03 + i * .115, CY + .16, 1.115 + k * .16, .045, ['crois', 'cup', 'crois', 'coffee'][(i + k * 2) % 4 if i % 3 == 0 else 0], .7)
box(-.02, CY + .08, 1.05, .62, .36, .10, 'steel'); box(-.02, CY + .2, 1.15, .62, .24, .30, 'steel'); box(-.05, CY + .1, 1.42, .68, .36, .05, 'black')
for x in (.12, .42): cyl(x, CY + .14, 1.30, .035, .06, 'black'); cyl(x, CY + .14, 1.15, .033, .06, 'cup')
for i in range(5): cyl(.04 + i * .13, CY + .28, 1.47, .035, .06, 'cup')
# ---- tables
def chair(x, y, rz):
    c, s = math.cos(rz), math.sin(rz); R = lambda u, v, z: (x + u * c - v * s, y + u * s + v * c, z)   # dossier vers -v local
    o = cyl(x, y, .43, .215, .05, 'rattan'); 
    for a in (45, 135, 225, 315): t = math.radians(a); p = R(.17 * math.cos(t), .17 * math.sin(t), .43); q = R(.21 * math.cos(t), .21 * math.sin(t), 0); tube([p, tuple((np + nq) / 2 for np, nq in zip(p, q)), q], .012, 'oak')
    for rr, zt in ((.21, .86), (.15, .78)): tube([R(-rr, -.12, .45), R(-rr, -.20, .66), R(-rr * .8, -.23, zt - .04), R(0, -.24, zt), R(rr * .8, -.23, zt - .04), R(rr, -.20, .66), R(rr, -.12, .45)], .014, 'oak')
    for z in (.55, .62, .69, .75): tube([R(-.15, -.2, z), R(0, -.235, z), R(.15, -.2, z)], .007, 'rattan')
def table(x, y):
    cyl(x, y, .72, .33, .03, 'marble', v=48); cyl(x, y, .02, .025, .70, 'black'); cyl(x, y, 0, .2, .02, 'black'); tube([(x + .33 * math.cos(a), y + .33 * math.sin(a), .735) for a in [i * math.pi / 12 for i in range(24)]], .008, 'brass', True)
    for dx, dy in ((-.16, -.06), (.17, .02)): cyl(x + dx, y + dy, .75, .062, .008, 'cup'); cyl(x + dx, y + dy, .757, .03, .055, 'cup', r2=.04); cyl(x + dx, y + dy, .81, .036, .004, 'coffee')
    cyl(x + .02, y + .12, .75, .03, .09, 'bulb'); 
AX, AY, BX, BY = .82, 1.0, 2.22, 2.1
cur[0] = 'A'; table(AX, AY); chair(AX - .60, AY + .02, R(-80)); chair(AX + .60, AY + .02, R(80))
perso('p/c1_d.glb', AX - .56, AY + .02, R(72), 'talk', 1.68, 0); perso('p/c5_d.glb', AX + .56, AY + .02, R(-72), 'talk', 1.80, .45)
cur[0] = 'B'; table(BX, BY); chair(BX - .60, BY + .02, R(-80)); chair(BX + .60, BY + .02, R(80))
perso('p/c7_d.glb', BX - .56, BY + .02, R(66), 'talk', 1.80, .7); perso('p/c6_d.glb', BX + .56, BY + .02, R(-68), 'sit', 1.68, .2)
cur[0] = 'barista'; bar = perso('p/c2_d.glb', .72, 4.05, R(0), 'act', 1.80, 0)
# ---- lampes en rotin et plante
def lampe(x, y, z, r):
    cyl(x, y, z + r * .95, .006, H - z - r * .95, 'black'); sph(x, y, z + .02, .055, 'bulb')
    for i in range(9): t = i / 8; rr = r * math.sin(.35 + t * 1.22) ; zz = z + r * .95 * (1 - math.sin(t * math.pi / 2)) ; 
    for i in range(10): t = i / 9 * math.pi / 2; rr = r * math.cos(t * .93) ; zz = z + r * .95 * math.sin(t); tube([(x + rr * math.cos(a), y + rr * math.sin(a), zz) for a in [j * math.pi / 8 for j in range(16)]], .011, 'rattan', True)
    for j in range(20): a = j * math.pi / 10; tube([(x + r * math.cos(t * .93) * math.cos(a), y + r * math.cos(t * .93) * math.sin(a), z + r * .95 * math.sin(t)) for t in (0, .4, .8, 1.2, 1.55)], .006, 'rattan')
cur[0] = 'lampeA'; lampe(AX, AY, 1.98, .34)
cur[0] = 'lampeB'; lampe(BX, BY, 2.12, .28)
cur[0] = 'plante'; gl('p/plante_d.glb', 2.73, 3.75, 0, 1.12, R(8)); 
# ---- lumière
aire(1.4, 2.2, H - .16, 2.6, 3.6, 62); aire(1.4, .0, 2.6, 2.8, .7, 34, (1, .78, .55), (R(62), 0, 0)); aire(.5, 3.9, 2.9, 1.6, .5, 14)
pose(0)
if MODE in ('vue', 'tout'):
    voir(None); cam.type = 'PERSP'; cam.angle = R(58); co.location = (1.43, -2.6, 1.62); co.rotation_euler = (R(89), 0, 0); rend('vue', 720, 540)
if MODE in ('env', 'tout'):
    W = X1 - X0; cx = (X0 + X1) / 2
    voir({'fond'}); ortho((cx, .0, H / 2), (R(90), 0, 0), W); rend('fond', 512, round(512 * H / W))
    voir({'gauche'}); ortho((cx, D / 2, H / 2), (R(90), 0, R(90)), D); rend('gauche', 512, round(512 * H / D))
if MODE in ('env', 'plante', 'tout'):
    W = X1 - X0; cx = (X0 + X1) / 2
    voir({'droite'}); ortho((cx, D / 2, H / 2), (R(90), 0, R(-90)), D); rend('droite', 512, round(512 * H / D))
    voir({'sol'}); ortho((cx, D / 2, 1.5), (0, 0, 0), D); rend('sol', round(400 * W / D), 400)
    voir({'plante'}); ortho((2.73, 1.2, .58), (R(90), 0, 0), 1.2); rend('plante', 224, 224)
if MODE in ('env', 'tout'):
    voir({'plafond'}); ortho((cx, D / 2, 1.5), (R(180), 0, 0), D); rend('plafond', round(400 * W / D), 400)
    voir({'comptoir'}); ortho((.82, CY - 2, .80 + 2 * math.tan(R(5))), (R(85), 0, 0), 2.4); rend('comptoir', 480, 320)
    voir({'lampeA'}); ortho((AX, AY - 2, 2.575), (R(90), 0, 0), 1.25); rend('lampeA', 128, 216)
    voir({'lampeB'}); ortho((BX, BY - 2, 2.575), (R(90), 0, 0), 1.25); rend('lampeB', 128, 216)
if MODE in ('gens', 'tout'):
    F = 8
    for f in range(F):
        pose(f / F)
        voir({'A'}); ortho((AX, AY - 2, .70 + 2 * math.tan(R(9))), (R(81), 0, 0), 2.0); rend('A%d' % f, 512, 384)
        voir({'B'}); ortho((BX, BY - 2, .70 + 2 * math.tan(R(7))), (R(83), 0, 0), 2.0); rend('B%d' % f, 512, 384)
        voir({'barista'}); ortho((.72, 2, 1.32), (R(90), 0, 0), 1.2 if 0 else 1.2); rend('K%d' % f, 256, 320)
