# jour.py dossier : résumé des jours trouvés par e93.js, par situation et par roue
import json,sys
d=sys.argv[1] if len(sys.argv)>1 else 'SORTIE'
for e in ('arret','accel','virage','frein'):
  try: q=json.load(open(f'{d}/sil_{e}.json'))
  except Exception as x: print(e,'absent'); continue
  for s in (-1,1):
    for z in (1.4,-1.4):
      L=[(sum(t[0] for t in o[5] if t[3]),o[3],o[2],[t for t in o[5] if t[3]]) for o in q['out'] if o[0]==s and o[1]==z]; n=[x for x in L if x[0]]
      print(e,'v',round(q['v'],1),'penche',round(q['p'],2),'D' if s>0 else 'G','avant' if z>0 else 'arriere','vues',len(L),'avec jour',len(n),'points',sum(x[0] for x in n),'pires',sorted(n,reverse=True)[:3])
