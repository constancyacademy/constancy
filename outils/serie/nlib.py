# Réels neige : VRAIE conduite (physique, glisse, traces et bonshommes du jeu), autopilote par points de passage
import sys,os,json
sys.path.insert(0,'/root/cap')
exec(open('/root/w/po/po.py').read().split('def PSHOT')[0])
SHOWSNOW="{const X=window.__W().XM;if(X&&X.snow&&X.snow.__h){delete X.snow.visible;X.snow.__h=0;X.snow.visible=true;}}"
def RIDE(cid,x,z,h,v):
  return ("{const W9=window.__W(),G=W9.G;G.mode='play';G.started=true;G.inside=false;G.fpv=false;G.camView=0;"
   "if(!window.__CARS)window.__CARS={};let m=window.__CARS['%(c)s'];if(!m){m=W9.makeCar(W9.CARS.find(c=>c.id=='%(c)s'));window.__CARS['%(c)s']=m;}"
   "m.__hid=1;delete m.visible;window.__SUVG=m;"
   "for(const k in window.__CARS){const o=window.__CARS[k];if(o!==m&&o.parent)W9.scene.remove(o);}"
   "if(W9.carMesh&&W9.carMesh!==m&&W9.carMesh.parent)W9.scene.remove(W9.carMesh);if(!m.parent)W9.scene.add(m);m.visible=true;"
   "W9.P.car='%(c)s';G.parked=null;window.__SETCM(m);G.ride={kind:'own'};G.onFoot=false;G.entering=null;G.wantExit=false;"
   "window.__INIT=()=>{const c=G.car;c.x=%(x)f;c.z=%(z)f;c.h=%(h)f;c.vh=c.h;c.v=%(v)f;c.s=0;c.jy=null;c.jv=0;c.air=0;c.pv=c.v;G.snapCam=true;G.lookYaw=0;G.lookPitch=0;G.stall=0;G.crash=null;window.__wi=0;window.__ev=0;};window.__INIT();"
   "}")%dict(c=cid,x=x,z=z,h=h,v=v)
def AUTO(wps,vt=16,look=9,keys="[]"):
  # wps : [[x,z,v?]…], keys : [[t0,t1,side|null,fwd,brake]] forçages en secondes de prise
  return ("window.__WP=%s;window.__KY=%s;window.__auto=(G)=>{const c=G.car;if(!window.__T0){c.v=0;return {fwd:0,side:0};}const T=(performance.now()-window.__T0)/1000;"
   "const w=window.__WP;let i=window.__wi||0;while(i<w.length-1&&Math.hypot(w[i][0]-c.x,w[i][1]-c.z)<%f)i++;window.__wi=i;const q=w[i];"
   "const a=Math.atan2(q[0]-c.x,q[1]-c.z);let d=Math.atan2(Math.sin(a-c.h),Math.cos(a-c.h));let side=Math.max(-1,Math.min(1,-d*2.2));const vt=q[2]||%f;let fwd=c.v<vt?1:(c.v>vt+2?-0.4:0);let brake=false;"
   "for(const k of window.__KY){if(T>=k[0]&&T<k[1]){if(k[2]!=null)side=k[2];if(k[3]!=null)fwd=k[3];brake=!!k[4];}}return {fwd,side,brake};};")%(json.dumps(wps),keys,look,vt)
CLEAN=NO+NOPLANE+HB+HYP+NOSTAR+SHOWSNOW+BEAM
def DSHOT(name,cid,start,v0,wps,camb,n,vt=16,look=9,keys="[]",dt=840,pre=3,wait=2500,every=1,extra="",hidetr=True,hp=True):
  x,z,h=start
  js=CLEAN+RIDE(cid,x,z,h,v0)+(notraf+NOCAR+HL if hidetr else "")+(HP if hp else "")+AUTO(wps,vt,look,keys)+"window.__W().G.dawn=0;window.__PRE=function(){const M=window.__W().meMesh;if(M)M.visible=true;if(window.__EX)window.__EX();};"+extra
  body="window.__W().G.dawn=0;window.__W().P.dayT=%s;if(window.__T0&&window.__iT!==window.__T0){window.__iT=window.__T0;window.__INIT();}const c=G.car,fx=Math.sin(c.h),fz=Math.cos(c.h),rx=Math.cos(c.h),rz=-Math.sin(c.h),vx=Math.sin(c.vh),vz=Math.cos(c.vh);const cy=c.jy||0;"%dt+camb
  s=shot(name,body,dayT=dt,n=n,toff=0,wait=wait,js=js); s["camjs"]=cam(body,0); s["toff"]=0;s["far"]=20000;s["fps"]=60;s["pre"]=int(os.environ.get("PRE",pre))
  if every>1:s["every"]=every
  if os.environ.get('SCOUT'): s['fps']=20;s['n']=(n-1)//3+1;s['every']=max(1,every//3);s['pre']=1
  return s
