import json,sys,collections
nom=sys.argv[1];mn=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
P=json.load(open(f'p_{nom}.json'));nf=len(json.load(open(f'r_{nom}.json'))['F'])
N={n['id']:n for n in P['nodes']};S=collections.Counter()
for s,d in zip(P['samples'],P['timeDeltas']):S[s]+=d/1000
nm=lambda n:(n['callFrame']['functionName'] or '(anon)')+':'+str(n['callFrame']['lineNumber']+1)
def tot(i):
    return S[i]+sum(tot(c) for c in N[i].get('children',[]))
sys.setrecursionlimit(99999)
root=P['nodes'][0]['id']
own=collections.Counter()
for i in N: own[nm(N[i])]+=S[i]
print('images',nf,'propre:',' | '.join(f'{v/nf:.1f} {k}' for k,v in own.most_common(45)))
# arbre
def pr(i,dep):
    ch=collections.defaultdict(list)
    for c in N[i].get('children',[]): ch[nm(N[c])].append(c)
    for k,L in sorted(ch.items(),key=lambda x:-sum(map(tot,x[1]))):
        t=sum(map(tot,L))/nf
        if t<mn or dep>int(sys.argv[3] if len(sys.argv)>3 else 5): continue
        print('  '*dep+f'{t:.1f} {k}')
        # fusion
        fid=-len(N)-1; N[fid]={'id':fid,'children':[c for x in L for c in N[x].get('children',[])],'callFrame':N[L[0]]['callFrame']}; pr(fid,dep+1)
pr(root,0)
