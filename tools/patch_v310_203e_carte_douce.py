# V310.203 · CARTE DESSINÉE SANS À-COUP PENDANT LA CONDUITE (porte « conduite fluide » : une tâche de 3,1 s pendant les 45 premières secondes au volant)
# Depuis V310.195, la carte (drawMapBase + drawMapExtras) se dessine après l'entrée en jeu. Ses grandes boucles (campagne, terres, continent, marais,
# jungle) tournaient d'un bloc entre deux pauses (442 ms dans le cloud, plusieurs secondes sur téléphone ×4).
# · chaque boucle extérieure rend la main par bwSlice (même budget que la construction : 4 ms par image quand le joueur roule, 30 ms à l'arrêt)
# · afterStartTick règle ce budget AVANT de dessiner la carte (il ne l'était qu'à partir des terres)
# Même carte, mêmes couleurs, même ordre : seul le découpage change.
import sys, re
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
a0 = s.index('async function drawMapBase() {'); a1 = s.index('\n}\n', s.index('async function drawMapExtras(g) {')) + 3
seg = s[a0:a1]
def close_of(t, i):  # i = index d'une « { » · rend l'index de la « } » qui la ferme (chaînes simples ignorées)
    d = 0; k = i; q = None
    while k < len(t):
        c = t[k]
        if q:
            if c == '\\': k += 2; continue
            if c == q: q = None
        elif c in '"\'`': q = c
        elif c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: return k
        k += 1
    raise SystemExit('accolade')
n = 0
# 1) REG.forEach(R => { … }) → for (const R of REG) { … } (pour pouvoir attendre dedans)
a = 'REG.forEach(R => { const st = 10; for (let x = R.x0;'
i = seg.index(a); b = seg.index('{', i + 10); e = close_of(seg, b); assert seg[e:e + 3] == '});', seg[e:e + 3]
seg = seg[:i] + 'for (const R of REG) ' + seg[b:e + 1] + seg[e + 3:]; n += 1
# 2) boucles doubles « for (let x …) for (let z …) { … } » et « for (let j …) for (let i …) { … } » : une pause possible à chaque colonne
pat = re.compile(r'for \(let (x|j) = [^;]+; [^;]+; [^)]+\) for \(let (z|i) = [^;]+; [^;]+; [^)]+\) \{')
pos = 0
while True:
    m = pat.search(seg, pos)
    if not m: break
    inner = seg.index('for (let ' + m.group(2), m.start() + 5)
    b = m.end() - 1; e = close_of(seg, b)
    head = seg[m.start():inner]
    seg = seg[:m.start()] + head + '{ await bwSlice(); ' + seg[inner:e + 1] + ' }' + seg[e + 1:]
    pos = m.start() + len(head) + 10; n += 1
s = s[:a0] + seg + s[a1:]
a = 'if (RGNL.map) { RGNL.map = false; try {'
assert s.count(a) == 1, 'afterStartTick'
s = s.replace(a, 'if (RGNL.map) { RGNL.map = false; BWS.lim = 30; BWS.t = performance.now(); /* V310.203 : la carte suit le budget de la conduite */ try {')
open(P, 'w', encoding='utf-8').write(s); print('V310.203e appliqué ·', n, 'boucles découpées')
