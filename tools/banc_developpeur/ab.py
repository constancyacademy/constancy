import json,statistics as S,sys
for n in sys.argv[1:]:
    d=json.load(open(f'/home/user/t/r_{n}.json')); F=d['F'][20:]; 
    # paires de blocs voisins
    B=[];cur=None
    for f in F:
        if cur is None or cur[0]!=f[16]: cur=[f[16],[]]; B.append(cur)
        cur[1].append(f)
    g=[];gd=[]
    for k in range(1,len(B)-1):
        if B[k][0]!=1: continue
        a=S.median([f[2] for f in B[k][1][2:]] or [0]); b=[f[2] for x in (B[k-1],B[k+1]) for f in x[1][2:]]
        if a and b: g.append(S.median(b)-a); gd.append(S.median([f[3] for x in (B[k-1],B[k+1]) for f in x[1]])-S.median([f[3] for f in B[k][1]]))
    on=[f[2] for f in F if f[16]==1]; off=[f[2] for f in F if f[16]==0]
    q=lambda l,p:round(sorted(l)[int(len(l)*p)],1)
    print(n,'etal',d['etal'],'avec',len(on),q(on,.5),q(on,.95),'sans',len(off),q(off,.5),q(off,.95),'gain median par bloc',round(S.median(g),2),'moyen',round(S.mean(g),2),'blocs',len(g),'dessins',S.median(gd))
