import json
for d,n in (('fc2','nc2'),('f2','na2'),('fb2','nb2')):
  try: L=[json.loads(l) for l in open(n+'/log.txt') if l[0]=='{']
  except: continue
  V={r['n']:r for r in (json.loads(l) for l in open('v4def/'+d+'/log.txt') if l[0]=='{')}
  e=[(r['n'],round(max(abs(a-b) for p,q in zip(r['w'],V[r['n']]['w']) for a,b in zip(p[1:],q[1:])),2)) for r in L]
  print(d,len(L),'écart roue max (px, rad)',max(e,key=lambda x:x[1]), 'z', max(abs(r['z']-V[r['n']]['z']) for r in L))
