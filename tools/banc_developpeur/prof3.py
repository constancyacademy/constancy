import json,sys
p=json.load(open('/tmp/ch.cpuprofile')); N={n['id']:n for n in p['nodes']}; par={}
for n in p['nodes']:
    for c in n.get('children',[]): par[c]=n['id']
self={}
for s,d in zip(p['samples'],p['timeDeltas']): self[s]=self.get(s,0)+d/1000
tot={}; slf={}
for i,t in self.items():
    n=N[i]; f=n['callFrame']; k=f['functionName']+':'+str(f['lineNumber']+1); slf[k]=slf.get(k,0)+t
    seen=set(); j=i
    while j is not None:
        f=N[j]['callFrame']; k=f['functionName']+':'+str(f['lineNumber']+1)
        if k not in seen: seen.add(k); tot[k]=tot.get(k,0)+t
        j=par.get(j)
print('PROPRE'); [print(' %7.0f %s'%(v,k)) for k,v in sorted(slf.items(),key=lambda x:-x[1])[:22]]
print('TOTAL'); [print(' %7.0f %s'%(v,k)) for k,v in sorted(tot.items(),key=lambda x:-x[1])[:45]]
