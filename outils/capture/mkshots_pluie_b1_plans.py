import sys,math,json; sys.path.insert(0,'/root/w/cn'); from lib import *
# réel « Écoute la pluie. » (pluie_b1) · vraie vue conducteur du jeu sous la pluie de nuit · essuie-glaces du jeu (XWS) · noms lus : W.XWS W.WX W.setCarW W.carMesh W.spinWheels W.GH W.HYPE
NOHYPE="{const W=window.__W();const H=W.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}"
NOCARS="{const W=window.__W();W.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==W.carMesh&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
RAIN="window.__wx=1;W.WX.rain=1;W.WX.wet=1;W.WX.nextThunder=1e15;"
NOSNOW="{const X=window.__W().XM;if(X&&X.snow&&!X.snow.__h){X.snow.__h=1;Object.defineProperty(X.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
JS=NOSNOW+open("/root/w/nopap.js").read()+NOCARS+NOHYPE+"window.__xs=0;window.__lt=null;{const W=window.__W();"+RAIN+"}"
def dist(t1,a,vm):
  # 0 avant t1, accélération a jusqu'à vm, puis vitesse constante
  tm=vm/a
  return ("((T<(%f))?0:((T-(%f))<%f?0.5*%f*(T-(%f))*(T-(%f)):0.5*%f*%f*%f+%f*((T-(%f))-%f)))"%(t1,t1,tm,a,t1,t1,a,tm,tm,vm,t1,tm),
          "((T<(%f))?0:Math.min(%f,%f*(T-(%f))))"%(t1,vm,a,t1))
def drive2(x0,z0,h,t1,a,vm,ph0=0.35,wipe=True):
  d,v=dist(t1,a,vm)
  return ("const W=window.__W();"+RAIN+"const c=W.G.car;const d=%s;c.x=%f+Math.sin(%f)*d;c.z=%f+Math.cos(%f)*d;c.h=%f;c.v=%s;c.s=0;c.acc=0;W.G.fpv=true;W.G.onFoot=false;W.G.lookYaw=0;W.G.lookPitch=0;"
          "const X=W.XWS;if(X&&X.fr){if(!X.fake){X.real=X.fr;X.fr={style:{}};X.fake=1;}X.real.style.opacity='0';X.on=true;X.last=performance.now();X.f0=performance.now()-60000;"
          "if(!window.__xs){window.__xs=1;X.ph=%f;X.t=0;}X.sw=%s;}"
          "return null;")%(d,x0,h,z0,h,h,v,ph0,("50" if wipe else "0"))
def ext2(x0,z0,h,t1,a,vm,cam):
  d,v=dist(t1,a,vm)
  return ("const W=window.__W();"+RAIN+"const c=W.G.car;const d=%s;const x=%f+Math.sin(%f)*d,z=%f+Math.cos(%f)*d;c.x=x;c.z=z;c.h=%f;c.v=%s;c.s=0;W.G.fpv=false;W.G.onFoot=false;"
          "const X=W.XWS;if(X&&X.real){X.real.style.opacity=0;}"
          "const g=W.carMesh;const y=W.GH(x,z);if(g){g.position.set(x,y,z);g.rotation.y=%f;if(window.__lt!=null&&T>window.__lt){W.spinWheels(g,c.v,0,T-window.__lt);}window.__lt=T;}"+cam)%(d,x0,h,z0,h,h,v,h)
if __name__=="__main__":
  out=sys.argv[1]; jobs=json.loads(sys.argv[2]); Wd=int(sys.argv[3])
  sh=[]
  for j in jobs:
    nm,kind,kw,n,ev=j
    h=kw.get("h",0.0)
    if kind=="D": body=drive2(kw["x0"],kw["z0"],h,kw.get("t1",1.2),kw.get("a",5),kw.get("vm",14),kw.get("ph0",0.35))
    else: body=ext2(kw["x0"],kw["z0"],h,kw.get("t1",0),kw.get("a",5),kw.get("vm",14),kw["cam"])
    s=mkshot(nm,body,n=n,js=JS,fps=60,wait=3000,dayT=kw.get("dt",840)); s["pre"]=kw.get("pre",60); s["rain"]=1
    if ev>1: s["every"]=ev
    sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
