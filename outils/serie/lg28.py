import sys,os,json
sys.argv=['x','/root/w/n28/s']; exec(open('/root/w/n28/ep28.py').read().split('if __name__=="__main__"')[0])
s=G9("S",120,1000,-6); s['wait']=2500; run([s],'/root/w/n28/s',w=90,h=160)
L=run([],'/root/w/n28/s',ev="(()=>window.__LG)()",name='zz_golf'); json.dump(L,open('/root/w/n28/lg.json','w')); g=[q for q in L if q[0]>0 and q[1]>-929.6 and q[2]>q[4]+.04]; print(len(L),g[0],g[-1],round(g[-1][1]-g[0][1],1)); print(L[:3])
