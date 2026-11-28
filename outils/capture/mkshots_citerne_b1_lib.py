import sys,os,time,json
sys.path.insert(0,'/root/cap')
from h import shot,run
DT=int(os.environ.get('DT','690'))
SETUP="""{const W6=window.__W(),G=W6.G,F=W6.FIRE;window.__auto=(g)=>({fwd:0,side:0});
if(!F.sp||F.sp.cx!==-308||F.sp.cz!==84){const G9=W6.G;if(!G9.onFoot){G9.car.v=0;W6.toggleCar();}G9.me.x=-60;G9.me.z=40;for(let k=0;k<3000;k++){if(F.grp){W6.scene.remove(F.grp);}if(F.truck){W6.scene.remove(F.truck);F.truck=null;}F.tank=null;F.boom=null;F.tGeo=null;W6.P.fire=null;F.on=false;F.sp=null;W6.fireStart(true);if(F.sp&&F.sp.cx===-308&&F.sp.cz===84)break;}window.__FTRY=1;window.__FL7=F.flames.slice(0,7);}
F.on=true;F.t=0;F.fade=null;F.st='out';const sp=F.sp;window.__SP=sp;const ho=sp.side>0?0:Math.PI;
try{const hb=document.getElementById('fireHold');if(hb)hb.remove();W6.fireSmokeVeil(0);}catch(e){}
if(!G.onFoot){G.car.v=0;W6.toggleCar();}
G.me.x=sp.dx+(%s);G.me.z=sp.dz+sp.side*(%s);G.me.v=0;G.me.h=%s;W6.meMesh.visible=%s;
if(!window.__MAM){const m=W6.makeHuman({shirt:0x9fd8b0,pants:0x6a6a7a,skin:0xf0c8a8,hair:0xdedede});W6.scene.add(m);if(m.userData.q)W6.setClip(m,'Idle_Talking_Loop');window.__MAM=m;}
const m=window.__MAM;m.visible=%s;{const ax=sp.dx+(%s),az=sp.dz+sp.side*(%s);m.position.set(ax,W6.GH(ax,az)+0.02,az);}m.rotation.y=%s;
if(!F.truck)W6.fireTruck(sp);if(F.truck){F.truck.visible=%s;}
if(F.tank){F.grp.remove(F.tank);F.tank=null;}F.boom=null;F.flames=window.__FL7.slice();
{const keep=new Set([].concat(F.smoke.map(q=>q.s),F.flames.map(q=>q.s)));F.grp.children.slice().forEach(c=>{if(!keep.has(c))F.grp.remove(c);});F.parts=null;}
W6.fireTank(sp);F.tank.visible=%s;
W6.traffic.forEach(a=>{if(a.mesh)a.mesh.visible=false;});window.__bd=0;window.__bm=0;}"""
def setup(mx="40",mz="60",mh="0",me="true",mam="false",ax="-0.5",az="7.4",ar="0",truck="false",tank="true"):
  return SETUP%(mx,mz,mh,me,mam,ax,az,ar,truck,tank)
BURST="if(T>%s&&!window.__bd){window.__bd=1;W6.fireBurst();}"
BOOM="if(T>%s&&!window.__bm){window.__bm=1;W6.fireBoom();try{W6.FIRE.boom.ring.visible=false;}catch(e){}}"
def cam(p,t,fov,burst=None,boom=None):
  b=(BURST%burst) if burst is not None else ""
  b+=(BOOM%boom) if boom is not None else ""
  x,y,z=p; tx,ty,tz=t
  return ("const W6=window.__W(),sp=window.__SP;"+b+"return {p:[sp.dx+(%s),%s,sp.dz+sp.side*(%s)],t:[sp.dx+(%s),%s,sp.dz+sp.side*(%s)],fov:%s};")%(x,y,z,tx,ty,tz,fov)
NOPED="{const W6=window.__W();const H=m=>{if(m&&m.isObject3D&&!m.__h){m.__h=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}};[].concat(W6.peds||[],W6.WALKERS&&W6.WALKERS.list||[]).forEach(p=>{H(p&&(p.mesh||p.g||p.m||p));});}"
def MK(name,body,js,n=1,o=0,wait=2500,fps=60,pre=3):
  s=shot(name,body,dayT=DT,n=n,toff=o,wait=wait,js=js); s["fps"]=fps; s["pre"]=pre; return s
