# TikTok « Le même test » (27.12) · 2 : « 5 secondes. Jusqu'où ? » (départ arrêté, plein gaz, même rue, même caméra, journal de la physique du jeu)
import time
import os; os.environ["SIT"]="0"
exec(open('/root/rushes/outils/serie/ep28.py').read().split('def G9')[0])
from os import environ as _E
LX_=-3.6; Z0=float(_E.get("Z0","-214"))
MAXV={"citadine":40,"coupe":52,"gt":68,"hyper":84,"nacre":112,"trottinette":14}
LOGB="window.__LG&&window.__LG.push([+T.toFixed(3),+c.x.toFixed(2),+c.z.toFixed(2),+c.v.toFixed(2)]);"
CAMF={"B":T_("c.x+1.5,2.45,c.z-7.7","c.x-0.15,1.05,c.z+8","60"),"C":T_("c.x+1.5,2.45,c.z-7.7","c.x-0.15,1.05,c.z+8","60"),"S":T_("c.x+1.5,2.2,c.z-5.0","c.x-0.1,1.1,c.z+8","60")}
def RUN(cid,cm_,n,ev):
  ex=OFF+(DOUX if cid=="nacre" else ""); v0=float(_E.get("V0","0")); z=float(_E.get("ZS",str(Z0)))
  if cid=="trottinette": ex+=GOLF.replace("golfette","trottinette").replace("__GF","__TR")
  return DSHOT("R%s_%s"%(cm_,cid),"citadine" if cid=="trottinette" else cid,(LX_,z,0),v0,[[LX_,400]],LOGB+CAMF[cm_],n,vt=MAXV[cid],wait=int(E_("W9","6000")),every=ev,extra=ex,pre=1,look=5)
if __name__=="__main__":
  while run([],sys.argv[1],w=540,h=960,ev="(()=>{const M=window.__W().MODELS;return !!(M.car_gt&&M.car_hyper&&M.car_nacre&&M.car_coupe3&&M.car_city3);})()",name="zz_m%d"%time.time_ns()) is not True: time.sleep(4)
  for a in sys.argv[2:]:
    c,cm_,n,ev=a.split(':'); run([dict(RUN(c,cm_,int(n),int(ev)),post=6)],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
    L=run([],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")),ev="(()=>window.__LG)()",name="zz_lg%s%s_%d"%(c,cm_,int(time.time())))
    json.dump(L,open(sys.argv[1]+"/lr_%s_%s.json"%(cm_,c),"w"))
