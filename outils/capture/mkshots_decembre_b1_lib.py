import sys,os,json,math
sys.path.insert(0,'/root/cap')
exec(open('/root/cap/lib212.py').read())
H0=float(os.environ.get("H0","6.6"))
DAWN="{const W6=window.__W();W6.G.dawn=Math.max(0,8-%f);if(W6.P)W6.P.dayT=0.5;}"%H0
def RUN(x,z,h,fwd=0.55):
  return ("{const W6=window.__W(),G=W6.G;G.mode='play';G.fpv=false;if(!G.onFoot){G.car.v=0;G.entering=null;G.wantExit=false;W6.toggleCar();}G.doorClose=null;G.entering=null;"
   "G.me.x=%f;G.me.z=%f;G.me.h=%f;G.me.v=0;W6.meMesh.visible=true;if(W6.P){W6.P.glowOverride=0.85;W6.applyMuscle(W6.meMesh);}"
   "try{const H=W6.HYPE;H.on=false;H.done=true;if(H.im)Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}catch(e){}"
   "window.__CB=null;if(!window.__NRING){window.__NRING=1;W6.scene.traverse(o=>{if(o.isMesh&&o.geometry&&/Ring/.test(o.geometry.type)){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}window.__auto=(g)=>{if(window.__T0==null)return {fwd:0,side:0};return {fwd:%f,side:0};};}")%(x,z,h,fwd)
PRE="const W6=window.__W(),me=W6.G.me,my=W6.GH(me.x,me.z),hx=Math.sin(me.h),hz=Math.cos(me.h);"
def R(a,l,h): return ("me.x+hx*(%s)+hz*(%s)"%(a,l),"my+(%s)"%h,"me.z+hz*(%s)-hx*(%s)"%(a,l))
def C(p,t,fov=60): return PRE+lk(p,t,fov)
def MKC(name,body,setup,n=1,o=0,wait=2500,pre=3,fps=30):
  s=shot(name,body,dayT=0.5,n=n,toff=o,wait=wait,js=DAWN+NO+NOPLANE+notraf+HIDELIGHTS+setup,pre=DAWN)
  s["far"]=6000; s["pre"]=pre; s["fps"]=fps; return s
