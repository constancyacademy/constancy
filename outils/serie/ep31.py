# TikTok « Le même test » (27.12) · 1 : Freiner avant le bonhomme de neige (vraie physique : chaque voiture à sa vitesse maximum, frein à fond au même repère)
exec(open('/root/rushes/outils/serie/ep26.py').read().split('if __name__')[0])
import time
LX_=float(E_("LANE","-3.6")); ZB=float(E_("ZB","-190")); DSN=float(E_("DSN","37")); LEADS={'citadine':.75,'coupe':.4,'gt':.55,'hyper':.65,'nacre':.75}; PRE_=int(E_("PRE","6"))
MAXV={"citadine":40,"coupe":52,"suv":54,"gt":68,"hyper":84,"minuit":104,"or":108,"nacre":112}
PUF=float(E_("PUF",".30")); LOGB="{const S8=window.__SNC9().SNC;S8.fx.forEach(f=>{if(f.pt&&!f.dx){f.dx=1;f.pt.material.color.setHex(0xd6ccff);f.pt.material.size=0.36;f.puffs.forEach(u=>u.material.color.setHex(0xb9abff));if(f.cm)f.cm.emissive.setHex(0x3a3a50);}if(f.puffs)f.puffs.forEach((u,i)=>{u.material.opacity=Math.min(u.material.opacity,i<4?PUFV:0);});});}window.__LG&&window.__LG.push([+T.toFixed(3),+c.x.toFixed(2),+c.z.toFixed(2),+c.v.toFixed(2),window.__SNQ?(window.__SNQ.dead?1:0):-1]);"
SNJ=("{const S=window.__SNC9().SNC;const q=S.list[%d];window.__SNQ=q;q.dead=0;S.lx=S.lz=null;q.x=%f;q.z=%f;q.g.position.set(q.x,window.__W().GH(q.x,q.z),q.z);q.g.rotation.y=%f;q.g.visible=true;S.fx.forEach(f=>{f.t=9;});}")
LOGB=LOGB.replace("PUFV",str(PUF))
CAMF={"C":T_("c.x+1.5,2.45,c.z-7.7","c.x-0.15,1.05,c.z+8","60"),
 "S":T_("c.x+1.5,2.45,c.z-7.7","c.x-0.15,1.05,c.z+8","60"),
 "K":"const sz=%f;"%(ZB+DSN)+T_("%f,0.95,sz+3.6"%(LX_+1.5),"%f,1.0,sz-5"%(LX_-0.95),"54"),
 "F":"const sz=%f;"%(ZB+DSN)+T_("%f,1.15,sz+5.5"%(LX_-3.3),"c.x+0.2,0.95,c.z","50"),
 "G":"const sz=%f;"%(ZB+DSN)+T_("%f,1.0,sz+4.5"%(LX_+3.0),"c.x+0.1,0.95,c.z","56")}
def FR(cid,cm_,n,ev,name=None):
  v=MAXV[cid]; LEAD=float(E_("LEADF",str(LEADS[cid]))); tb=LEAD+int(E_("PB",str(PRE_)))/60.0; vt9=float(E_("VT","0")) or v; z0=ZB-v*tb
  return DSHOT(name or "F%s_%s"%(cm_,cid),cid,(LX_,z0,0),v,[[LX_,400]],LOGB+CAMF[cm_],n,vt=vt9,keys=json.dumps([[tb,99,None,0,1]]),wait=int(E_("W9","5000")),every=ev,extra=OFF+(DOUX if cid=="nacre" else "")+SNJ%(int(E_("SNI","0")),LX_,ZB+DSN,float(E_("SNR","3.14"))),pre=PRE_,look=5)
if __name__=="__main__":
  while run([],sys.argv[1],w=540,h=960,ev="(()=>{const M=window.__W().MODELS;return !!(M.car_gt&&M.car_hyper&&M.car_nacre&&M.car_coupe3&&M.car_city3);})()",name="zz_m%d"%time.time_ns()) is not True: time.sleep(4)
  while not run([],sys.argv[1],ev="(()=>window.__SNC9().SNC.list.length)()",name="zz_n%d"%time.time_ns()): time.sleep(3)
  for a in sys.argv[2:]:
    c,cm_,n,ev=a.split(':'); run([dict(FR(c,cm_,int(n),int(ev)),post=int(E_("POST","0")))],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
    L=run([],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")),ev="(()=>window.__LG)()",name="zz_lg%s%s_%d"%(c,cm_,int(time.time())))
    json.dump(L,open(sys.argv[1]+"/lg_%s_%s.json"%(cm_,c),"w"))
