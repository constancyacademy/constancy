import json,sys
f=json.load(open('prof.json')); N=100; by={n['id']:n for n in f['nodes']}; s={}
for i,d in zip(f['samples'],f['timeDeltas']):
    c=by[i]['callFrame']; k=(c['functionName'] or '(anon)')+' '+c['url'].split('/')[-1].split('?')[0][:16]+':'+str(c['lineNumber']+1); s[k]=s.get(k,0)+d
for k,v in sorted(s.items(),key=lambda x:-x[1])[:45]: print(round(v/1000/N,2),k)
