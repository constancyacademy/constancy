import json,sys
f=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'prof.json')); N=int(sys.argv[3]) if len(sys.argv)>3 else 100; lim=float(sys.argv[2]) if len(sys.argv)>2 else .6
by={n['id']:n for n in f['nodes']}; s={}
for i,d in zip(f['samples'],f['timeDeltas']): s[i]=s.get(i,0)+d
def nm(n): c=n['callFrame']; return (c['functionName'] or '(anon)')+' '+c['url'].split('/')[-1].split('?')[0][:16]+':'+str(c['lineNumber']+1)
# fusionne les frères de même nom
def mk(ids):
    o={}
    for i in ids: o.setdefault(nm(by[i]),[]).append(i)
    r=[]
    for k,l in o.items():
        self=sum(s.get(i,0) for i in l); ch=mk([c for i in l for c in by[i].get('children',[])]); r.append((self+sum(x[1] for x in ch),k,self,ch))
    return sorted([(k,t,se,ch) for t,k,se,ch in r],key=lambda x:-x[1])
def pr(l,d):
    for k,t,se,ch in l:
        if t/1000/N<lim: continue
        print('  '*d+f"{t/1000/N:.2f} ({se/1000/N:.2f}) {k}"); pr(ch,d+1)
pr(mk([f['nodes'][0]['id']]),0)
