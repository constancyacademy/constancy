# excès de calcul par cause sur un trajet : python3 causes.py NOM
import json,sys
for nom in sys.argv[1:]:
    D=json.load(open(f'/home/user/t/r_{nom}.json')); F=D['F']; tp=D['tp']
    R=[f for f in F if not any(-200<=f[1]-t<2500 for t in tp)]
    js=sorted(f[2] for f in R); med=js[len(js)//2]
    def grp(name,sel):
        S=[f for f in R if sel(f)]
        if S: print(f'  {name}: {len(S)} images, calcul moyen {sum(f[2] for f in S)/len(S):.1f} ms (médiane du trajet {med:.1f}), excès total {sum(f[2]-med for f in S):.0f} ms, pire {max(f[2] for f in S):.0f}')
    print(nom,'images',len(R))
    grp('programme compilé',lambda f:f[5]>0)
    grp('texture ≥ 0,2 Mpx',lambda f:f[7]>=2e5 and f[5]==0)
    grp('tampons ≥ 1,2 Mo',lambda f:f[8]>=1.2e6 and f[7]<2e5 and f[5]==0)
    grp('tampons 0,7 à 1,2 Mo',lambda f:7e5<=f[8]<1.2e6 and f[7]<2e5 and f[5]==0)
    grp('sans envoi notable, > 33 ms',lambda f:f[8]<7e5 and f[7]<2e5 and f[5]==0 and f[2]>33.3)
    grp('toutes > 33 ms',lambda f:f[2]>33.3)
    # trains d'images lourdes en tampons
    big=[f[0] for f in R if f[8]>=1.2e6]; print('  images à gros tampons (n°):',big[:60])
