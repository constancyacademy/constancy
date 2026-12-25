# TikTok « Le même saut, en tracteur » (28.12) · Stunt Park, vraie physique : voiture de location, tracteur, SUV, Prototype Éclipse, char
exec(open('/root/rushes/outils/serie/ep26.py').read().split('if __name__')[0])
NET=open('/root/rushes/outils/serie/ep30.py').read(); NET=NET[NET.index('# le bas des jambes'):NET.index('def G9')]; exec(NET.replace('"SC","0.84"','"SC","0.95"').replace('"HX","0.24"','"HX","0"').replace('"HY","1.2"','"HY","1.45"').replace('"HZ","-0.2"','"HZ","-0.55"').replace("'FL','0.50'","'FL','0.9'"))
HID="window.__EX=()=>{const M=window.__W().meMesh;if(M)M.visible=false;};"
CAM9["U"]=T_("-453,3.3,-914.5+0.35*Math.max(0,c.z+929)","c.x+0.3,2.0+0.5*(cy-0.8),c.z-0.5","58")
CAM9["M"]="const g0=Math.min(window.__W().GH(c.x,c.z),3),hh=cy-g0;"+T_("c.x-0.7,g0+3.0+0.72*hh,c.z-12.5","c.x+0.1,g0+1.7+0.86*hh,c.z+6","60")
CAM9["V"]="const zz=-914+0.86*(c.z+929),yy=window.__W().GH(-452,zz)+3.4;"+T_("-452,yy,zz","c.x,Math.max(cy,yy-3.4)*0.8+1.1,c.z-1","50")
X0=float(E_("X9","-470"))
RMAX={"voiture":44,"tracteur":13,"tank":15}
RIDEJS=("{const W=window.__W(),G=W.G;if(!window.__GR)window.__GR={};const K='%s';if(!window.__GR[K]){const r=W.rentals.find(q=>q.kind===K);window.__GR[K]=r.mesh;W.rentals.splice(W.rentals.indexOf(r),1);}"
 "for(const k in window.__CARS){const o=window.__CARS[k];if(o.parent)W.scene.remove(o);}for(const k in window.__GR){const o=window.__GR[k];if(o.parent)W.scene.remove(o);}"
 "const m=window.__GR[K];m.__hid=1;delete m.visible;W.scene.add(m);m.visible=true;window.__SETCM(m);window.__SUVG=m;G.ride={kind:K};}")
KO="{if(window.__GR)for(const k in window.__GR){const o=window.__GR[k];if(o.parent)window.__W().scene.remove(o);}}"
CAM9["T"]="const g0=Math.min(window.__W().GH(c.x,c.z),3),hh=cy-g0;"+T_("c.x-1.8,g0+3.0+0.72*hh,c.z-12.5","c.x+0.12,g0+1.7+0.86*hh,c.z+6","60")
def G9(k,cm_,n,ev,back):
  if k in RMAX:
    v=RMAX[k]*(.85 if k=="tracteur" else .6); return DSHOT("9%s_%s"%(cm_,k),"citadine",(X0,ZL-16-back,0),v,[[X0,400]],LOG+CAM9[cm_],n,vt=999,wait=int(E_("W9","9000")),every=ev,extra=OFF+RIDEJS%k+("window.__GF=window.__GR.tracteur;"+NET if 0 else HID),pre=6,look=5)
  v=CARS9[k]*(.85 if k=="suv" else .6); return DSHOT("9%s_%s"%(cm_,k),k,(X0,ZL-16-back,0),v,[[X0,400]],LOG+CAM9[cm_],n,vt=999,wait=int(E_("W9","9000")),every=ev,extra=OFF+KO,pre=6,look=5)
if __name__=="__main__":
  import time
  O=sys.argv[1]; Wd,Hd=int(E_("W","1080")),int(E_("H","1920")); T9=lambda p:"zz_%s%d"%(p,time.time_ns())
  while run([],O,ev="(()=>{const M=window.__W().MODELS;return !!(M.car_nacre&&M.car_city3&&M.tank&&M.tractor3&&M.car_suv);})()",name=T9("m")) is not True: print("modeles",flush=True); time.sleep(4)
  for a in sys.argv[2:]:
    k,cm_,n,ev,b=a.split(':'); run([G9(k,cm_,int(n),int(ev),float(b))],O,w=Wd,h=Hd)
    L=run([],O,w=Wd,h=Hd,ev="(()=>window.__LG)()",name=T9("l")); json.dump(L,open(O+"/lg_%s.json"%k,"w"))
    g=[q for q in L if q[0]>0 and q[1]>-929.6 and q[2]>q[4]+.04]; print(k,len(L),g and (g[0],g[-1],round(g[-1][1]-g[0][1],1)),max(q[3] for q in L if q[0]>0),flush=True)
