# total (propre + descendants) par nom de fonction, en ms par image : python3 tot.py NOM motif1 motif2 …
import json, sys, re
nom = sys.argv[1]; pats = sys.argv[2:]
P = json.load(open(f'/home/user/t/p_{nom}.json')); D = json.load(open(f'/home/user/t/r_{nom}.json')); nf = len(D['F'])
N = {n['id']: n for n in P['nodes']}; par = {}
for n in P['nodes']:
    for c in n.get('children', []): par[c] = n['id']
self_t = {}
for s, d in zip(P['samples'], P['timeDeltas']): self_t[s] = self_t.get(s, 0) + d / 1000
def nm(i):
    cf = N[i]['callFrame']; return (cf['functionName'] or '(anon)') + ':' + str(cf['lineNumber'] + 1)
tot = {p: 0 for p in pats}; own = {p: 0 for p in pats}
for i, t in self_t.items():
    seen = set(); j = i; first = True
    while j is not None:
        n = nm(j)
        for p in pats:
            if p not in seen and re.search(p, n):
                seen.add(p); tot[p] += t
                if first: own[p] += t
        first = False; j = par.get(j)
print(nom, 'images', nf, ' | '.join(f'{p} {tot[p] / nf:.2f} (propre {own[p] / nf:.2f})' for p in pats))
