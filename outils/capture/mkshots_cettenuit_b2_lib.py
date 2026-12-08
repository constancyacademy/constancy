import sys,math; sys.path.insert(0,'/root/cap'); from h import *
SETUP=("{const W=window.__W();if(!W.carMesh||W.P.car!=='%s'){if(W.G.parked){W.scene.remove(W.G.parked.mesh);W.G.parked=null;}if(W.carMesh){W.scene.remove(W.carMesh);}W.G.ride={kind:'none'};W.setCarW('%s');}W.G.onFoot=false;W.G.ride={kind:'own'};W.G.fpv=false;W.G.lookId=null;}")
NOCARS="{const W=window.__W();W.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==W.carMesh&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
NOHYPE="{const W=window.__W();const H=W.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}"
NOTRAF="{const W8=window.__W();W8.traffic.forEach(a=>{if(a.mesh)a.mesh.visible=false;});}"
JS=open('/root/w/bn/nopap.js').read()+NOCARS+NOHYPE+NOTRAF+"window.__lt=null;"
def cross(cam0,cam1,tgt0,tgt1,M,p,v,tc,fov=50,car_on=True):
  # cam lerp cam0->cam1 sur 0..6 s ; voiture : M + p*v*(T-tc), cap h = atan2(px,pz)
  h=math.atan2(p[0],p[1])
  return ("const W=window.__W();const c=W.G.car;const k=Math.min(1,Math.max(0,T/6));const L=(a,b)=>a+(b-a)*k;"
    "const d=(%f)*(T-(%f));const x=(%f)+(%f)*d,z=(%f)+(%f)*d;c.x=x;c.z=z;c.h=%f;c.v=%f;c.s=0;c.acc=0;W.G.fpv=false;W.G.onFoot=false;"
    "const g=W.carMesh;if(g){g.visible=%s;g.position.set(x,W.GH(x,z),z);g.rotation.y=%f;if(window.__lt!=null&&T>window.__lt){W.spinWheels(g,%f,0,T-window.__lt);}window.__lt=T;}"
    "return {p:[L(%f,%f),L(%f,%f),L(%f,%f)],t:[L(%f,%f),L(%f,%f),L(%f,%f)],fov:%f};")%(v,tc,M[0],p[0],M[1],p[1],h,v,'true' if car_on else 'false',h,v,
    cam0[0],cam1[0],cam0[1],cam1[1],cam0[2],cam1[2],tgt0[0],tgt1[0],tgt0[1],tgt1[1],tgt0[2],tgt1[2],fov)
def mk(name,body,n=1,o=0,dayT=840,car='or',wait=3000,fps=30,pre=3):
  s=shot(name,body,dayT=dayT,n=n,toff=o,wait=wait,js=SETUP%(car,car)+JS); s["far"]=20000; s["fps"]=fps; s["pre"]=pre; return s
