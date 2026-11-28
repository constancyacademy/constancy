# avion1150_b1 (lun. 30/11 7h) · le VRAI saut du jeu : avion de location placé en vol sous 1 150 m, réacteurs qui lâchent (c.alt > 1150 et c.thin > 2,5 → G.autoJump → startParachute)
import os,math,sys,json,time
sys.path.insert(0,'/root/cap')
from h import *
exec(open('/root/cap/lib212.py').read())
DT=int(os.environ.get("DT","690"))
X0,Z0,H0,A0=float(os.environ.get("X0","-30")),float(os.environ.get("Z0","700")),math.pi,float(os.environ.get("A0","1100"))
def SETUP(x=None,z=None,h=None,alt=None,fwd=0.0,side=0.0):
  x=X0 if x is None else x; z=Z0 if z is None else z; h=H0 if h is None else h; alt=A0 if alt is None else alt
  return """{const W7=window.__W(),g=W7.G;g.mode='play';g.fpv=false;
 g.entering=null; if(!g.onFoot){try{W7.toggleCar();}catch(e){} g.onFoot=true; g.ride={kind:'none'};}
 if(g.para){g.para=null;} try{if(W7.paraMesh)W7.paraMesh.visible=false;}catch(e){}
 if(g.ghost){try{const hm=g.ghost.home,m=g.ghost.mesh;m.rotation.set(0,hm.h,0);m.position.set(hm.x,W7.GH(hm.x,hm.z),hm.z);W7.rentals.push({kind:g.ghost.kind,mesh:m,x:hm.x,z:hm.z,h:hm.h,plane:true});}catch(e){} g.ghost=null;}
 if(!W7.rentals.some(q=>q.kind=='avion')){const m=W7.makeRide('avion');m.position.set(175,W7.GH(175,1430),1430);W7.scene.add(m);W7.rentals.push({kind:'avion',mesh:m,x:175,z:1430,h:0,plane:true});}
 g.autoJump=false; g.thinHint=true; try{W7.P.glowOverride=1;W7.applyMuscle(W7.meMesh);}catch(e){} window.__ini=0; window.__TJ=null;
 window.__auto=(G)=>{ if(window.__T0==null) return {fwd:0,side:0,brake:false};
   const T=(performance.now()-window.__T0)/1000;
   if(!window.__ini && !G.onFoot){const c=G.car;c.x=%f;c.z=%f;c.h=%f;c.alt=%f;c.v=46;c.pitch=0.05;c.roll=0;c.toT=99;c.thin=3;window.__ini=1;}
   if(G.para){ if(window.__TJ==null){window.__TJ=T;} return {fwd:%f,side:%f,brake:false}; }
   return {fwd:1,side:0,brake:false}; };
 const r=W7.rentals.filter(q=>q.kind=='avion').sort((p,q)=>Math.hypot(p.x-175,p.z-512)-Math.hypot(q.x-175,q.z-512))[0]; g.me.x=r.x+3; g.me.z=r.z; g.me.h=0; g.doorClose=null; g.entering=null; W7.toggleCar(); if(g.entering){g.entering.phase=1;g.entering.t2=10;}
}""" % (x,z,h,alt,fwd,side)
NOMOTE="{const W5=window.__W();if(!window.__NMT2){window.__NMT2=1;W5.scene.traverse(o=>{if(o.isPoints&&o.geometry.attributes.position.count===2200&&Math.abs((o.material.size||0)-2.2)<1e-6||(o.isPoints&&o.material.sizeAttenuation===false&&Math.abs((o.material.size||0)-18)<1e-6)){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}}"
NOPTS="{const W5=window.__W();W5.scene.traverse(o=>{if(o.isPoints&&o!==W5.FX.pts&&!o.__np){o.__np=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
NOHALO="{const W5=window.__W();if(!window.__NHL){window.__NHL=1;W5.scene.traverse(o=>{if(o.isSprite&&o.material&&o.material.blending===2&&o.material.color&&(o.material.color.getHexString()==='ffc58a'||(function(){const v=new THREE.Vector3();o.getWorldPosition(v);return v.z>1350&&v.y<80;})())){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}}"
HB="{const W6=window.__W();if(!window.__HB){window.__HB=1;const H=o=>{if(o&&o.isObject3D)Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});};const B=W6.BANNER;if(B){H(B.g);H(B.plane);H(B.cloth);}W6.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.blending===2&&o.geometry){o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox;if(o.scale.y*(bb.max.y-bb.min.y)>100)H(o);}});(W6.JW&&W6.JW.beams||[]).forEach(b=>H(b.isObject3D?b:(b.m||b.mesh)));}}"
PLAYSTEP="{const W6=window.__W();if(!window.__stepP){const s0=window.__step;window.__step=ms=>{W6.G.mode='play';return s0(ms);};window.__stepP=1;}}"
# positions : avion (vol ou fantôme après le saut) et perso (sous la voile)
POS=("const W=window.__W(),g=W.G;let px,py,pz,ph;if(!g.onFoot&&g.car){px=g.car.x;py=g.car.alt||0;pz=g.car.z;ph=g.car.h;}else if(g.ghost){px=g.ghost.x;py=g.ghost.alt;pz=g.ghost.z;ph=g.ghost.h;}else{px=0;py=0;pz=0;ph=0;}"
     "let mx=px,my=py,mz=pz,mh=ph;if(g.para){mx=g.me.x;my=g.para.alt+1.2;mz=g.me.z;mh=g.me.h;}"
     "const TJ=window.__TJ;const U=(TJ==null?-1:T-TJ);if(T<(window.__SKIP||0)){return {p:[px,py+3,pz],t:[px,py+500,pz+0.1],fov:60};}"
     "if(window.__LOGF&&Math.round(T*60)%%6==0)console.log('LOG '+[window.__shotN,T.toFixed(3),py.toFixed(1),(g.para?g.para.alt.toFixed(1):'-'),(g.para?g.para.open.toFixed(2):'-'),px.toFixed(1),pz.toFixed(1)].join(' '));")
# caméra relative à un sujet (P = avion, M = perso) : angle a (relatif au cap, 0 = derrière), distance d, hauteur hg, visée : sujet + avant tf, - td en hauteur
def CR(subj="P",a="0.7",d="14",hg="4",td="1",tf="0",fov="60",nm="x"):
  s="p" if subj=="P" else "m"
  return POS.replace("%%","%")+("window.__shotN='%s';const ax=%sx,ay=%sy,az=%sz,ah=%sh;const a=(%s),d=(%s);const fx=Math.sin(ah),fz=Math.cos(ah);"
    "return {p:[ax-Math.sin(ah+a)*d,ay+(%s),az-Math.cos(ah+a)*d],t:[ax+fx*(%s),ay-(%s),az+fz*(%s)],fov:(%s)};")%(nm,s,s,s,s,a,d,hg,tf,td,tf,fov)
# caméra en expression libre (JS) : p et t en fonction de px..mz, T, U
def CF(p,t,fov="60",nm="x"):
  return POS.replace("%%","%")+("window.__shotN='%s';return {p:[%s,%s,%s],t:[%s,%s,%s],fov:(%s)};")%((nm,)+tuple(p)+tuple(t)+(fov,))
def MKA(name,cam,n=1,toff=0.0,fps=60,pre=1,setup=None,wait=4000,dt=None,js=""):
  s=shot(name,cam,dayT=DT if dt is None else dt,n=n,toff=0,wait=wait,js=NOPLANE+open("/root/w/noufo.js").read()+PLAYSTEP+NOMOTE+NOHALO+HB+NOPTS+(setup or SETUP())+";window.__LOGF=1;window.__SKIP=%f;"%max(0,toff-0.03)+js)
  s["far"]=20000; s["fps"]=fps; s["pre"]=pre; s["toff"]=toff; return s
