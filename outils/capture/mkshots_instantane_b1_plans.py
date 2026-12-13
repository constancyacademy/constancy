import sys,math,json; sys.path.insert(0,'/root/w/cn'); from lib import *
# réel « Aucun téléchargement. Regarde. » (instantane_b1) · vraie vue conducteur du jeu (Prototype Éclipse) · noms lus : W.XWS W.setCarW W.carMesh W.spinWheels W.GH W.HYPE
NOHYPE="{const W=window.__W();const H=W.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}"
NOCARS="{const W=window.__W();W.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==W.carMesh&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
JS=open("/root/w/nopap.js").read()+NOCARS+NOHYPE+"window.__xs=0;window.__lt=null;"
H=-math.pi/2
def ext(x0,z,v,a,cam):
  # voiture du joueur vue de l'extérieur, ligne droite vers -x, accélération a
  return ("const W=window.__W();const c=W.G.car;const d=%f*T+0.5*%f*T*T;const x=%f-d,z=%f;c.x=x;c.z=z;c.h=%f;c.v=%f+%f*T;c.s=0;W.G.fpv=false;W.G.onFoot=false;"
          "const X=W.XWS;if(X&&X.real){X.real.style.opacity=0;}"
          "const g=W.carMesh;const y=W.GH(x,z);if(g){g.position.set(x,y,z);g.rotation.y=%f;if(window.__lt!=null&&T>window.__lt){W.spinWheels(g,c.v,0,T-window.__lt);}window.__lt=T;}"+cam)%(v,a,x0,z,H,v,a,H)
if __name__=="__main__":
  out=sys.argv[1]; jobs=json.loads(sys.argv[2]); Wd=int(sys.argv[3])
  sh=[]
  for j in jobs:
    nm,kind,kw,n,ev=j
    if kind=="D": body=drive(kw["x0"],kw["z0"],H,kw["v"],frost=False)
    else: body=ext(kw["x0"],kw["z"],kw["v"],kw.get("a",0),kw["cam"])
    s=mkshot(nm,body,n=n,js=JS,fps=60,wait=3000); s["pre"]=kw.get("pre",60)
    if ev>1: s["every"]=ev
    sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
