# TikTok « Le même test » (28.12) · LVL 1. LVL 5. LVL 100. : la voiture à 0 $ contre 1, 5 puis 100 bonshommes de neige (gerbe et freinage du jeu)
exec(open('/root/rushes/outils/serie/ep31.py').read().split('def FR(')[0])
Z0=float(E_("Z0","-222")); V=40.
def POS(k):
  if k==1: return [[0,58]]
  if k==5: return [[(-.9,.9)[i%2],58+7*i] for i in range(5)]
  P=[[(-1.0,1.0)[i%2]+.15*((i*7)%3-1),58+3.4*(i//2)+.6*(i%2)] for i in range(99)]; return P+[[0,P[-1][1]+float(E_("DER","31.5"))]]
SNL=("{const S=window.__SNC9().SNC,W=window.__W();const PS=%s;if(!window.__N0)window.__N0=S.list.length;while(S.list.length<window.__N0+100){const q=S.list[S.list.length%%3],g=q.g.clone(true);W.scene.add(g);S.list.push({g,x:0,z:9999,r:q.r,dead:0});}"
 "S.lx=S.lz=null;S.fx.forEach(f=>{f.t=9;});window.__SQ=[];for(let i=0;i<100;i++){const q=S.list[window.__N0+i],p=PS[i];q.dead=0;if(p){q.x=%f+p[0];q.z=%f+p[1];q.g.position.set(q.x,W.GH(q.x,q.z),q.z);q.g.rotation.y=3.14+((i*13)%%7-3)*.09;q.g.visible=true;window.__SQ.push(q);}else{q.x=0;q.z=9999;q.g.position.set(0,-99,9999);q.g.visible=false;}}}")
LOGC=LOGB.split("window.__LG&&")[0].replace("if(f.pt&&!f.dx){f.dx=1;","if(f.pt&&!f.dx){f.dx=1;if(window.__SQ&&window.__SQ.length>9){f.pt.geometry.setDrawRange(0,70);f.chunks.forEach((u,i)=>{u.visible=i<2;});}")+"window.__LG&&window.__LG.push([+T.toFixed(3),+c.z.toFixed(2),+c.v.toFixed(2),window.__SQ?window.__SQ.filter(q=>q.dead).length:-1]);"
CAMS={"C":T_("c.x+1.3,3.3,c.z-8.6","c.x-0.1,1.0,c.z+9","60")}
def LV(k,cm_,n,ev):
  P=POS(k); keys="[]"
  if k==100: tb=(P[98][1]-3.0)/V+.02; keys=json.dumps([[tb,99,None,0,1]])
  return dict(DSHOT("V%s_%d"%(cm_,k),"citadine",(LX_,Z0,0),V,[[LX_,400]],LOGC+CAMS[cm_],n,vt=V,keys=keys,wait=int(E_("W9","6000")),every=ev,extra=OFF+SNL%(json.dumps(P),LX_,Z0),pre=int(E_("PRE","2")),look=5),post=4)
if __name__=="__main__":
  while run([],sys.argv[1],w=540,h=960,ev="(()=>{const M=window.__W().MODELS;return !!(M.car_gt&&M.car_hyper&&M.car_nacre&&M.car_coupe3&&M.car_city3);})()",name="zz_m%d"%time.time_ns()) is not True: time.sleep(4)
  while not run([],sys.argv[1],ev="(()=>window.__SNC9().SNC.list.length)()",name="zz_n%d"%time.time_ns()): time.sleep(3)
  for a in sys.argv[2:]:
    k,cm_,n,ev=a.split(':'); run([LV(int(k),cm_,int(n),int(ev))],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
    json.dump(run([],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")),ev="(()=>window.__LG)()",name="zz_lv%d_%d"%(int(k),time.time_ns())),open(sys.argv[1]+"/lv_%s_%s.json"%(cm_,k),"w"))
