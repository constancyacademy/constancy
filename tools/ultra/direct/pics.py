# pics.py prof2.json : ce qui coûte en plus dans les images lentes de la boucle vive
import json,sys,collections
f=json.load(open(sys.argv[1])); by={n['id']:n for n in f['nodes']}; par={c:n['id'] for n in f['nodes'] for c in n.get('children',[])}
nom=lambda i: by[i]['callFrame']['functionName'] or '(anon)'
ch={}
def chem(i):
    if i not in ch: ch[i]=(chem(par[i]) if i in par else [])+[nom(i)]
    return ch[i]
im=[]; cur=None; t=0
for i,d in zip(f['samples'],f['timeDeltas']):
    c=chem(i)
    if 'D.image' in c:
        if cur is None: cur=collections.Counter(); im.append(cur)
        for k in set(c): cur[k]+=d/1000
        v=0
    elif 'loop' in c or nom(i)=='(idle)':
        v=1
        if cur is not None and 'D.draw' not in c: cur=None
T=sorted(im,key=lambda c:c['D.image']); n=len(T); med=T[n//2]; print(n,'mediane',round(med['D.image'],1))
B=collections.Counter()
for c in T[n//4:3*n//4]: B.update(c)
m=n//2 or 1
for c in T[-7:]:
    print(round(c['D.image'],1), [(k,round(v-B[k]/m,1)) for k,v in sorted(c.items(),key=lambda x:-(x[1]-B[x[0]]/m)) if v-B[k]/m>6 and k not in('(root)','(anon)','joue','loop','renderFrame','renderFrame0','D.draw','D.image')][:14])
