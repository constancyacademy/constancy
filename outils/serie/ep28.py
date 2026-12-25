# Essai A [V2] · chute : le même tremplin en voiturette de golf (vraie physique du jeu)
exec(open('/root/rushes/outils/serie/ep26.py').read().split('if __name__')[0])
GOLF=("{const W=window.__W(),G=W.G;if(!window.__GF){const r=W.rentals.find(q=>q.kind==='golfette');window.__GF=r.mesh;W.rentals.splice(W.rentals.indexOf(r),1);}"
 "const m=window.__GF;m.__hid=1;delete m.visible;for(const k in window.__CARS){const o=window.__CARS[k];if(o.parent)W.scene.remove(o);}if(!m.parent)W.scene.add(m);m.visible=true;window.__SETCM(m);window.__SUVG=m;G.ride={kind:'golfette'};window.__EX=()=>{const M=window.__W().meMesh;if(M&&M.position.y<50){const d=%s;M.position.y+=d;}};}"%E_('SIT','0.55')+"")
CG={"Q":"const g0=Math.min(window.__W().GH(c.x,c.z),3),hh=cy-g0;"+T_("c.x-1.0,g0+1.6+0.8*hh,c.z-5.6","c.x+0.1,g0+1.1+0.88*hh,c.z+6","58"),
    "S":T_("-463.2,1.5,-923.5+0.72*Math.max(0,c.z+919)","c.x,2.15+0.75*(cy-0.8),c.z","60")}
def G9(cm_,n,ev,back):
  s=DSHOT("9G"+cm_,"citadine",(-470,ZL-16-back,0),10.2,[[-470,400]],LOG+CG[cm_],n,vt=30,wait=int(E_("W9","9000")),every=ev,extra=OFF+GOLF,pre=6,look=5)
  return s
if __name__=="__main__":
  sh=[]
  for a in sys.argv[2:]:
    cm_,n,ev,b=a.split(':'); sh.append(G9(cm_,int(n),int(ev),float(b)))
  run(sh,sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
