import sys,os,json
os.environ['JD']='n26_1'; sys.argv=['x','/root/w/n26/s']; exec(open('/root/rushes/outils/serie/ep26.py').read().split('if __name__')[0])
L={}
for c in ["nacre","citadine","coupe","gt","hyper"]:
  if c!="nacre": s=D9(c,"Q",140,1000); s['wait']=2500; run([s],'/root/w/n26/s',w=90,h=160)
  L[c]=run([],'/root/w/n26/s',ev="(()=>window.__LG)()",name='zz_'+c); json.dump(L,open('/root/w/n26/lg.json','w'))
  g=[q for q in L[c] if q[0]>0 and q[1]>-929.6 and q[2]>q[4]+.04]; print(c,len(L[c]),g[0][:3],g[-1][:3],round(g[-1][1]-g[0][1],1),flush=True)
