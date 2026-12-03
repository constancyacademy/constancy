exec(open('/root/w/sq/lib.py').read())
exec(open('/root/w/sq/fx.py').read())
import json
HYP="{const W9=window.__W();try{const H=W9.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}catch(e){}}"
NOSTAR="{const W=window.__W();try{Object.defineProperty(W.NSKY,'next',{configurable:true,get:()=>1e9,set:()=>{}});(W.NSKY.pool||[]).forEach(o=>{o.on=false;for(const k in o){if(o[k]&&o[k].isObject3D)o[k].visible=false;}});}catch(e){}}"
HP="{const W6=window.__W();const H=o=>{if(!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};W6.scene.traverse(o=>{const u=o.userData;if(!u||!(u.q||u.lL||u.headB))return;if(o===W6.meMesh)return;H(o);});(W6.peds||[]).forEach(p=>{const m=p&&(p.mesh||p.m||p.g||(p.isObject3D?p:null));if(m&&m!==W6.meMesh)H(m);});}"
def SETME(x,z): return "{const W6=window.__W(),G=W6.G;G.mode='play';if(!G.onFoot){G.car.v=0;W6.toggleCar();}G.me.x=%f;G.me.z=%f;G.me.v=0;W6.meMesh.visible=false;window.__auto=(g)=>({fwd:0,side:0});try{if(W6.QK&&W6.QK.on){W6.sqClean&&W6.sqClean();}}catch(e){}}"%(x,z)
ZL=-52.4
def CAR(x0,v,z=ZL):
  return ("const W7=window.__W();const g=window.__SUVG;const cz=%f,cx=%f+(%f)*T;const cy=W7.GH(cx,cz);g.position.set(cx,cy,cz);g.rotation.order='YXZ';g.rotation.y=Math.PI/2;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%f,0,T-window.__lt);}window.__lt=T;")%(z,x0,v,v)
def SH(name,body,P,n,cid="coupe",dt=630,toffx=0.0,pre=6,extra=""):
  js=NO+NOPLANE+HB+UNFPV+CARJ(cid)+notraf+HYP+NOSTAR+HP+SETME(0,-60)+SQFX+"window.__SQP=%s;window.__SQT=%f;"%(json.dumps(P),toffx)+extra
  s=shot(name,body,dayT=dt,n=n,toff=0,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre
  # temps de l'effet = T + décalage, rafraîchi à chaque image
  s["camjs"]=s["camjs"].replace("(G)=>{","(G)=>{",1)
  return s
def CAM(p,t,fov,A):
  # p, t : expressions ; A : amplitude du tremblement
  return SHAKE(A,"T")+"window.__SQU&&window.__SQU(T+window.__SQT);"+WOB(A*10,"T")+"return {p:[(%s)+sx,(%s)+sy,(%s)+sz],t:[(%s)+tx,(%s)+ty,(%s)],fov:%s};"%(p+t+(fov,))
X0=-50.0;V=13.0
PA={"cr":[{"x":X0+12.5,"z":-64.0,"a":90,"len":9.2,"v":30,"w":3.6,"t0":-0.30},{"x":X0+36,"z":-58.8,"a":180,"len":24,"v":26,"w":3.2,"t0":-0.55},{"x":X0+26,"z":-48.5,"a":-120,"len":11,"v":18,"t0":0.4,"w":2.2},{"x":X0+50,"z":-49.0,"a":-160,"len":16,"v":22,"t0":0.7,"w":2.6}],"duU":1,
    "fd":{"x0":X0+18,"x1":X0+70,"zA":-45,"zB":-67,"y0":10,"y1":40,"t0":-2.5,"span":4.5,"op":0.5,"n":40,"s0":4},
    "gl":{"x0":X0+12,"x1":X0+50,"zA":-45,"zB":-67,"y0":6,"y1":26,"t0":-1.2,"span":3.6,"sz":1.3,"n":170}}
SA=lambda n: SH("A",CAR(X0,V)+CAM(("cx-6.6","cy+4.3","cz-0.8"),("cx+16","cy-0.4","cz-1.4"),64,0.09),PA,n)
AWAY="const W7=window.__W();const g=window.__SUVG;g.position.set(0,-50,0);const cx=0,cy=0,cz=0;"
PB={"cr":[{"x":-36,"z":-58.8,"a":0,"len":31,"v":24,"w":3.4,"t0":-0.2},{"x":-24,"z":-62.5,"a":30,"len":10,"v":16,"t0":0.3,"w":2.0},{"x":-18,"z":-55.0,"a":-35,"len":9,"v":15,"t0":0.6,"w":1.8}],"duU":1,
    "fd":{"x0":-45,"x1":-10,"zA":-45,"zB":-67,"y0":10,"y1":40,"t0":-2.5,"span":4.5,"op":0.5,"n":36,"s0":4},
    "gl":{"x0":-40,"x1":-8,"zA":-45,"zB":-67,"y0":5,"y1":24,"t0":-1.2,"span":3.6,"sz":1.1,"n":170}}
SB=lambda n: SH("B",AWAY+CAM(("-3.5","0.62","-59.6"),("-30","2.4","-58.4"),62,0.045),PB,n)
PC={"cr":[],"fd":{"x0":-24,"x1":-2,"zA":-46,"zB":-46.5,"y0":12,"y1":55,"t0":-2.0,"span":4.0,"op":0.55,"n":30,"s0":5},
    "gl":{"x0":-24,"x1":-2,"zA":-46,"zB":-46.2,"y0":10,"y1":48,"t0":-1.6,"span":3.4,"sz":1.6,"n":260}}
SC=lambda n: SH("C",AWAY+CAM(("-16+0.8*T","1.5","-53.5"),("-8+0.8*T","34","-44"),66,0.04),PC,n)
X3=-14.0;V3=15.0
PD={"cr":[{"x":X3+8,"z":-60.5,"a":175,"len":30,"v":40,"w":3.0,"t0":-3},{"x":X3+30,"z":-63,"a":95,"len":7,"v":20,"w":2.4,"t0":-3}],"duU":1,
    "fd":{"x0":X3+5,"x1":X3+70,"zA":-45,"zB":-67,"y0":10,"y1":44,"t0":-2.5,"span":5.5,"op":0.45,"n":40,"s0":4},
    "gl":{"x0":X3+5,"x1":X3+60,"zA":-45,"zB":-67,"y0":6,"y1":26,"t0":-1.2,"span":4.6,"sz":1.2,"n":170,"near":9}}
BEA="{const W5b=window.__W();const b=W5b.destBeacon;if(b){b.position.set(%f,0,%f);delete b.visible;b.visible=true;}}"%(X3+52,-52.4)
SD=lambda n: SH("D",CAR(X3,V3)+BEA.replace('W5b','W5c')+CAM(("cx-8.6","cy+3.2","cz-1.0"),("cx+22","cy+2.6","cz-0.8"),56,0.06),PD,n,extra=BEA)
SU=lambda n: SH("U","const T0=T;"+CAM(("-20","150","-56"),("-20","0","-55.9"),60,0.0),{"cr":[]},n)
if __name__=="__main__":
  pass
if __name__=="__main__":
  import sys
  sel=sys.argv[2].split(','); n=int(sys.argv[3]); W_=int(sys.argv[4]) if len(sys.argv)>4 else 540
  sh=[globals()["S"+k](n) for k in sel]
  print(run(sh,sys.argv[1],w=W_,h=W_*16//9,wait=True))
