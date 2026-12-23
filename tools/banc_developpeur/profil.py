# profil par fonction et par image : python3 profil.py NOM [propre N] [total N] [pires N]
import json, sys, re, collections
nom = sys.argv[1]; NS = int(sys.argv[2]) if len(sys.argv) > 2 else 40; NT = int(sys.argv[3]) if len(sys.argv) > 3 else 60; NW = int(sys.argv[4]) if len(sys.argv) > 4 else 6
P = json.load(open(f'/home/user/t/p_{nom}.json')); D = json.load(open(f'/home/user/t/r_{nom}.json'))
N = {n['id']: n for n in P['nodes']}; par = {}
for n in P['nodes']:
    for c in n.get('children', []): par[c] = n['id']
def nm(n):
    cf = n['callFrame']; return (cf['functionName'] or '(anon)') + ':' + str(cf['lineNumber'] + 1)
# chaîne d'appels et numéro d'image de chaque nœud (mémo)
memo = {}
def chain(i):
    if i in memo: return memo[i]
    n = N[i]; k = nm(n); p = par.get(i)
    if p is None: r = ((k,), [None, None, None])
    else:
        pc, fr = chain(p); fr = list(fr); m = re.match(r'__([ABC])_(\d+):', k)
        if m: fr['ABC'.index(m[1])] = int(m[2])
        r = (pc + (k,), fr)
    memo[i] = r; return r
sys.setrecursionlimit(100000)
S = collections.Counter(); T = collections.Counter(); HS = collections.Counter(); HT = collections.Counter(); PF = collections.defaultdict(collections.Counter); PS = collections.defaultdict(collections.Counter); tot = 0; hors = 0
dl = P['timeDeltas']
for k, i in enumerate(P['samples']):
    d = (dl[k + 1] if k + 1 < len(dl) else 0) / 1000; n = N[i]; name = nm(n)
    if re.match(r'\((idle|program)\)', name): continue
    ch, fr = chain(i)
    if None in fr:
        hors += d; HS[name] += d
        for kk in set(ch): HT[kk] += d
        continue
    fid = fr[0] * 256 + fr[1] * 16 + fr[2]; tot += d; S[name] += d; PS[fid][name] += d
    for kk in set(ch): T[kk] += d; PF[fid][kk] += d
F = D['F']; nf = len(F); ids = {f[0] % 4096: f for f in F}
print(f'images {nf} · dans les images {tot / nf:.2f} ms/image · hors image {hors / nf:.2f} ms/image')
print('--- PROPRE (ms/image)'); print(' | '.join(f'{v / nf:.2f} {k}' for k, v in S.most_common(NS)))
print('--- TOTAL (ms/image)'); print(' | '.join(f'{v / nf:.2f} {k}' for k, v in T.most_common(NT) if not re.match(r'__[ABC]_|\(root\)|\(anon\):1$', k)))
print('--- HORS IMAGE, total (ms/image)'); print(' | '.join(f'{v / nf:.2f} {k}' for k, v in HT.most_common(14) if k != '(root):1'))
print('--- PIRES IMAGES : ce qui dépasse la moyenne')
W = sorted(F, key=lambda f: -f[2])[:NW]
for f in W:
    c = PF.get(f[0] % 4096, {}); 
    c2 = PS.get(f[0] % 4096, {}); ex2 = sorted(((v - S[k] / nf, k) for k, v in c2.items()), reverse=True)[:9]
    print(f' image {f[0]} calcul {f[2]} ms z {f[13]} prog {f[5]} tex {f[7]/1e6:.2f} Mpx tampons {f[8]//1000} ko : ' + ' | '.join(f'+{v:.0f} {k}' for v, k in ex2 if v > 1.2))
