# 16 dessins au trait des missions (jauge du colis LM1, trophées LM4, police LV2, radios LV3), même style que les timbres du colis
# usage : python gen.py dossier_de_sortie
import math, os, sys
OUT = sys.argv[1]
H = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke-linecap="round" stroke-linejoin="round">'
CREME, ROUGE, ORANGE, OR, VERT, VIOLET, ROSE, ARGENT, CYAN, BLEU = '#f6f3ee', '#ff2d55', '#ff9f1a', '#ffc83d', '#3fd16b', '#c77dff', '#ff6fb5', '#cfd6e4', '#34e0ff', '#3d8bff'
def n(v):
    s = ('%.2f' % v).rstrip('0').rstrip('.')
    if s.startswith('0.'): s = s[1:]
    if s.startswith('-0.'): s = '-' + s[2:]
    return s or '0'
def P(d, c, w, o=None): return '<path d="%s" stroke="%s" stroke-width="%s"%s/>' % (d, c, n(w), '' if o is None else ' opacity="%s"' % n(o))
def C(x, y, r, c, w, o=None): return '<circle cx="%s" cy="%s" r="%s" stroke="%s" stroke-width="%s"%s/>' % (n(x), n(y), n(r), c, n(w), '' if o is None else ' opacity="%s"' % n(o))
def poly(pts): return 'M' + ' '.join('%s %s' % (n(x), n(y)) for x, y in pts) + 'Z'
def etoile(cx, cy, R, r, k, a0=-90):
    return poly([(cx + (R if i % 2 == 0 else r) * math.cos(math.radians(a0 + i * 180 / k)), cy + (R if i % 2 == 0 else r) * math.sin(math.radians(a0 + i * 180 / k))) for i in range(2 * k)])
def rot(p, a, c=(16, 16)):
    a = math.radians(a); x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))
D = {}
BOUCLIER = 'M16 3.8 25.6 7.4v7.8c0 6-3.9 10.3-9.6 12.6-5.7-2.3-9.6-6.6-9.6-12.6V7.4Z'

# a. jauge du colis
D['• Jauge · Fragile [Trait]'] = P('M9.5 4.5h13c0 6.5-2.4 12-6.5 12s-6.5-5.5-6.5-12ZM16 16.5v11M11.2 27.5h9.6', CREME, 1.7, .9) + P('M17.8 4.5 15 8.2l3.1 2-2.3 3.6', ROUGE, 1.7)
D['• Jauge · Chaud [Trait]'] = P('M16 28c-4.4 0-7.5-3.1-7.5-7.3 0-5.6 6-7.9 6-16.2 3.6 2.3 5.5 5.4 5.9 9.1 1-.7 1.6-1.7 1.8-3 1.6 2.4 2.8 5.3 2.8 8.4 0 5.3-3.7 9-9 9Z', ORANGE, 1.8) + P('M16 24.4c-1.9 0-3.3-1.3-3.3-3.1 0-2.1 1.9-3.1 2.9-5.5 1.9 1.8 3.7 3.4 3.7 5.5 0 1.8-1.4 3.1-3.3 3.1Z', OR, 1.6)
bras = []
for a in range(0, 360, 60):
    p0, p1 = rot((16, 16), a), rot((16, 4.6), a); A, B, Cc = rot((13.3, 6.4), a), rot((16, 8.9), a), rot((18.7, 6.4), a)
    bras.append('M%s %s %s %sM%s %s %s %s %s %s' % (n(p0[0]), n(p0[1]), n(p1[0]), n(p1[1]), n(A[0]), n(A[1]), n(B[0]), n(B[1]), n(Cc[0]), n(Cc[1])))
D['• Jauge · Froid [Trait]'] = P(''.join(bras), CYAN, 1.7)
D['• Jauge · Qui tangue [Trait]'] = '<g transform="rotate(-12 16 17.5)" stroke="%s" stroke-width="1.8"><rect x="8.6" y="10.6" width="14.8" height="4.2" rx="1"/><path d="M10 14.8v8.4c0 .8.5 1.3 1.3 1.3h9.4c.8 0 1.3-.5 1.3-1.3v-8.4M14 18.6h4"/></g>' % VIOLET + P('M4.8 13.5c-1.5 3-1.5 6.4 0 9.4M27.2 9.5c1.5 3 1.5 6.4 0 9.4', CREME, 1.7, .9)

# b. trophées de LM4
D['• Trophée · Héros du quartier [Trait]'] = P(BOUCLIER, ROUGE, 1.8) + P('M16 21.6c-2.5 0-4.3-1.7-4.3-4.1 0-3 3.3-4.3 3.4-8.3 2.2 1.4 3.2 3.1 3.4 5 .6-.4.9-.9 1-1.6.9 1.3 1.5 2.9 1.5 4.6 0 2.6-2 4.4-5 4.4Z', OR, 1.6)
D['• Trophée · Griffes [Trait]'] = P('M10.5 5c-.6 7.2-2.2 13.6-5.5 21 5.2-5.9 7.2-13.1 5.5-21ZM17.8 3.6c-.6 8-2.3 15.4-5.8 23.4 5.6-6.6 7.6-14.7 5.8-23.4ZM25 5c-.6 7.2-2.2 13.6-5.5 21 5.2-5.9 7.2-13.1 5.5-21Z', VERT, 1.6)
D['• Trophée · Tornade [Trait]'] = P('M5 6h22M7.6 10.6h17.2M10.8 15.2h12.2M13.6 19.8h8M15.8 24.2h4.4M18.2 28h.9', ARGENT, 1.9) + P('M6.4 19.6v.1M26.2 22.4v.1', ORANGE, 2)
D['• Trophée · Sang-froid [Trait]'] = P('M16 26.5c-6.6-4.6-10-8.2-10-12.4a5.3 5.3 0 0 1 10-2.5 5.3 5.3 0 0 1 10 2.5c0 4.2-3.4 7.8-10 12.4Z', CYAN, 1.8) + P('M9.4 16.8h3l1.6-3.6 2.6 6.6 1.9-4.8 1.1 1.8h3', CREME, 1.6)
D['• Trophée · Fragment de météorite [Trait]'] = P('M8.6 15.6 13 9.8l7.2.4 4.6 5.4-1.4 7.6-7.6 3.6-6.6-4Z', VIOLET, 1.7) + C(14.4, 15.4, 1.9, VIOLET, 1.4) + C(19.6, 20, 1.3, VIOLET, 1.4) + P('M19.4 13.4v.1', VIOLET, 1.9) + P('M5.6 6.2 7.6 8.2M3.6 12h2.6M11.4 3.6v2.6', ORANGE, 1.7)
D['• Trophée · Photo du volcan [Trait]'] = '<rect x="5" y="4" width="22" height="24" rx="1.8" stroke="%s" stroke-width="1.7" opacity=".9"/>' % CREME + P('M8.2 7.2h15.6v13H8.2Z', CREME, 1.2, .6) + P('M10.9 19.3 14.2 13.8h3.6l3.3 5.5', ORANGE, 1.7) + P('M16 11.6V9.8M13.8 11.8l-.9-1.4M18.2 11.8l.9-1.4', ROUGE, 1.6)

# c. police de LV2
D['• Police · Étoile [Trait]'] = P(etoile(16, 16.4, 12, 5.9, 7), BLEU, 1.8) + P('M16 16.4v.1', CREME, 2.6, .9)
D['• Police · Contravention [Trait]'] = P('M8.5 4.5h15V25l-2.5-2-2.5 2-2.5-2-2.5 2-2.5-2-2.5 2Z', CREME, 1.7, .9) + P('M11.6 9h8.8', BLEU, 1.8) + P('M11.6 13h8.8', CREME, 1.4, .6) + P('M11.6 17.6h3.6', ROUGE, 1.7) + C(19.4, 17.6, 1.9, ROUGE, 1.6)
cx, cy, r, gx, gy = 22.2, 14.4, 5, 8.6, 23
dx, dy = cx - gx, cy - gy; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
q0, q1 = (gx + r * ux, gy + r * uy), (cx - r * ux, cy - r * uy)
s0, e0 = (cx + r * math.cos(math.radians(10)), cy + r * math.sin(math.radians(10))), (cx + r * math.cos(math.radians(-80)), cy + r * math.sin(math.radians(-80)))
D['• Trophée · Insaisissable [Trait]'] = C(gx, gy, r, ARGENT, 1.8) + P('M%s %sA%s %s 0 1 1 %s %sM%s %sc1.9-1.5 2.6-3.9 1.9-6.4' % (n(s0[0]), n(s0[1]), n(r), n(r), n(e0[0]), n(e0[1]), n(s0[0]), n(s0[1])), ARGENT, 1.8) + '<path d="M%s %s %s %s" stroke="%s" stroke-width="2.3" stroke-dasharray="0 %s"/>' % (n(q0[0]), n(q0[1]), n(q1[0]), n(q1[1]), ARGENT, n((L - 2 * r) / 3)) + P('M20.6 4.2v2.6M15.6 6.6l1.7 2M25.8 3.6l-1 2.4', ROSE, 1.7)

# d. radios de LV3
D['• Radio · Lo-fi Constancy [Trait]'] = '<rect x="3.5" y="7.5" width="25" height="17" rx="2.2" stroke="%s" stroke-width="1.8"/>' % VIOLET + P('M9.4 24.5l1.7-4h9.8l1.7 4', VIOLET, 1.6) + C(11.2, 14.4, 2.4, CREME, 1.6, .9) + C(20.8, 14.4, 2.4, CREME, 1.6, .9) + P('M13.6 14.4h4.8', CREME, 1.4, .6)
D['• Radio · Drive FM [Trait]'] = C(14, 18, 9.5, CREME, 1.8, .9) + C(14, 18, 2.4, CREME, 1.6, .9) + P('M4.5 18h7.1M16.4 18h7.1M14 20.4v7.1', CREME, 1.6, .9) + P('M22 7a3.4 3.4 0 0 1 3.4 3.4M22 3.4a7 7 0 0 1 7 7', ORANGE, 1.8)
# croissant : arc extérieur (centre 14.5 17, rayon 9.6) coupé par un cercle décalé vers le haut à droite
import cmath
c1, r1, c2, r2 = complex(14.5, 17), 9.6, complex(19.6, 12.6), 8.2
d = abs(c2 - c1); a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(r1 * r1 - a * a); m = c1 + a * (c2 - c1) / d; u = (c2 - c1) / d * 1j
p1, p2 = m + h * u, m - h * u
D['• Radio · Station de nuit [Trait]'] = P('M%s %sA%s %s 0 1 1 %s %sA%s %s 0 0 0 %s %sZ' % (n(p1.real), n(p1.imag), n(r1), n(r1), n(p2.real), n(p2.imag), n(r2), n(r2), n(p1.real), n(p1.imag)), OR, 1.8) + P('M24.6 4.6v5.2M22 7.2h5.2M28 14.6v.1', ROSE, 1.7)

os.makedirs(OUT, exist_ok=True)
for k, v in D.items():
    s = H + v + '</svg>'
    open(os.path.join(OUT, k + '.svg'), 'w').write(s)
    print('%4d  %s' % (len(s.encode()), k))
