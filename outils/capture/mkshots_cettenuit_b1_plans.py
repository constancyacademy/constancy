import sys; sys.path.insert(0,'/root/w/cn'); from lib import *
NOHYPE="{const W=window.__W();const H=W.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}"
X0=-2.5
def povA(z0=-221.0,v=18.7,AG=0.6):
  # vue intérieure réelle, givre + essuie-glaces déclenchés à T0 (âge = T + AG), voiture en ligne droite vers +z
  return ("const W=window.__W();const c=W.G.car;c.x=%f;c.z=%f+%f*T;c.h=0;c.v=%f;c.s=0;c.acc=0;W.G.fpv=true;W.G.onFoot=false;W.G.lookYaw=0;W.G.lookPitch=0;"
          "const X=W.XWS;if(X&&X.fr){if(!X.fake){X.real=X.fr;X.fr={style:{}};X.fake=1;}"
          "if(window.__T0&&!window.__xs){window.__xs=1;X.on=true;X.last=performance.now();X.f0=performance.now()-(%f+T)*1000;X.sw=2;X.ph=(%f+T)/1.1;X.t=0;}"
          "const age=window.__xs?(performance.now()-X.f0)/1000:0;const o=Math.max(0,0.9*Math.min(1,(4.5-age)/3));X.real.style.opacity=o.toFixed(3);X.real.style.setProperty('visibility','visible','important');window.__fo=o;}"
          "return null;")%(X0,z0,v,v,AG,AG)
def extB(z0=-72.0,v=16.0,cx=3.0,cy=1.5,dz=12.5,back=0.9,fov=54):
  return ("const W=window.__W();const c=W.G.car;const z=%f+%f*T,x=%f;c.x=x;c.z=z;c.h=0;c.v=%f;c.s=0;W.G.fpv=false;W.G.onFoot=false;"
          "const X=W.XWS;if(X&&X.real){X.real.style.opacity=0;}"
          "const g=W.carMesh;if(g){g.position.set(x,W.GH(x,z),z);g.rotation.y=0;if(window.__lt!=null&&T>window.__lt){W.spinWheels(g,%f,0,T-window.__lt);}window.__lt=T;}"
          "return {p:[x+%f,W.GH(x,z)+%f,z+%f-%f*T],t:[x,W.GH(x,z)+1.3,z+0.5],fov:%f};")%(z0,v,X0,v,v,cx,cy,dz,back,fov)
NOCARS="{const W=window.__W();W.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==W.carMesh&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
JS=open("/root/w/cn/nopap.js").read()+NOCARS+NOHYPE+"window.__xs=0;window.__lt=null;"
if __name__=="__main__":
  mode=sys.argv[1]
  if mode=="scout":
    sh=[mkshot("A_%02d"%int(t*10),povA(),o=t,js=JS,fps=30) for t in [0,1.0,3.0]]+[mkshot("B_%02d"%int(t*10),extB(),o=t,js=JS,fps=30) for t in [0,1.2,2.4]]
    print(run(sh,"/root/w/cn/s2",w=540,h=960))
  else:
    out=sys.argv[2]; which=sys.argv[3]
    sh=[]
    if "A" in which: sh.append(dict(mkshot("povA",povA(),n=int(sys.argv[4]),js=JS,fps=60),pre=3))
    if "B" in which: sh.append(dict(mkshot("extB",extB(),n=int(sys.argv[5]),js=JS,fps=60),pre=3))
    print(run(sh,out,w=1080,h=1920,wait=False,name="cn_final2_"+which))
