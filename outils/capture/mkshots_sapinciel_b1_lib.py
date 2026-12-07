import sys,os,json,math
exec(open('/root/cap/h.py').read())
exec(open('/root/w/sa/plans.py').read())   # fe/lib (SHF, L, NOME...), NOCAR2, NOSUV
def SAPD(d): return "{const W6=window.__W();const X=W6.XM;if(X){X.off=false;if(X.day!==%d){X.day=%d;if(X.g){W6.scene.remove(X.g);X.g=null;}X.built=false;}if(!X.built){try{W6.xmasBuild();}catch(e){console.log('LOG xm '+e.message);}}if(!X.lampsDone){try{W6.xmasLamps();}catch(e){}}}}"%(d,d)
NOHELI="{const W6=window.__W();const h=W6.life&&W6.life.heli&&W6.life.heli.mesh;if(h&&!h.__h){h.__h=1;Object.defineProperty(h,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
# ombre de contact du perso cachée seulement en l'air
SHAD="{const W=window.__W();W.meMesh&&W.meMesh.traverse(o=>{const m=o.material;if(o.isMesh&&o.geometry&&o.geometry.type==='PlaneGeometry'&&Math.abs(o.position.y-0.08)<1e-3&&m&&m.transparent&&!m.depthWrite&&!o.__ns){o.__ns=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>!W.G.para,set:()=>{}});}});}"
NOGHOST="{const W=window.__W(),g=W.G;if(g.ghost&&g.ghost.mesh&&!g.ghost.mesh.__h){const m=g.ghost.mesh;m.__h=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>!window.__W().G.ghost||window.__W().G.ghost.mesh!==m,set:()=>{}});}}"
X0=float(os.environ.get("X0","134.7")); Z0=float(os.environ.get("Z0","105")); H0=float(os.environ.get("H0",str(math.pi))); A0=float(os.environ.get("A0","112"))
TJ0=float(os.environ.get("TJ0","0.05")); TD=float(os.environ.get("TD","0.65")); TB=float(os.environ.get("TB","3.0"))
def SETUP():
  return """{const W7=window.__W(),g=W7.G;g.mode='play';g.fpv=false;
 g.entering=null; if(!g.onFoot){try{W7.toggleCar();}catch(e){} g.onFoot=true; g.ride={kind:'none'};}
 if(g.para){g.para=null;} try{if(W7.paraMesh)W7.paraMesh.visible=false;}catch(e){}
 if(g.ghost){try{const hm=g.ghost.home,m=g.ghost.mesh;m.rotation.set(0,hm.h,0);m.position.set(hm.x,W7.GH(hm.x,hm.z),hm.z);W7.rentals.push({kind:g.ghost.kind,mesh:m,x:hm.x,z:hm.z,h:hm.h,plane:true});}catch(e){} g.ghost=null;}
 if(!W7.rentals.some(q=>q.kind=='avion')){const m=W7.makeRide('avion');m.position.set(175,W7.GH(175,1430),1430);W7.scene.add(m);W7.rentals.push({kind:'avion',mesh:m,x:175,z:1430,h:0,plane:true});}
 g.autoJump=false; g.thinHint=true; window.__ini=0; window.__TJ=null; window.__jumped=0;
 window.__auto=(G)=>{ if(window.__T0==null) return {fwd:0,side:0,brake:false};
   const T=(performance.now()-window.__T0)/1000;
   if(!window.__ini && !G.onFoot){const c=G.car;c.x=%f;c.z=%f;c.h=%f;c.alt=%f;c.v=46;c.pitch=0.0;c.roll=0;c.toT=99;c.thin=0;window.__ini=1;}
   if(window.__ini && !window.__jumped && !G.onFoot && T>%f){window.__jumped=1;W7.toggleCar();}
   if(G.para){ if(window.__TJ==null){window.__TJ=T;} const u=T-window.__TJ; return {fwd:(u<%f?0:(u<%f?1:-1)),side:0,brake:false}; }
   if(G.onFoot) return {fwd:0,side:0,brake:false};
   return {fwd:1,side:0,brake:false}; };
 const r=W7.rentals.filter(q=>q.kind=='avion').sort((p,q)=>Math.hypot(p.x-175,p.z-512)-Math.hypot(q.x-175,q.z-512))[0]; g.me.x=r.x+3; g.me.z=r.z; g.me.h=0; g.doorClose=null; g.entering=null; W7.toggleCar(); if(g.entering){g.entering.phase=1;g.entering.t2=10;}
}""" % (X0,Z0,H0,A0,TJ0,TD,TB)
POS=("const W=window.__W(),g=W.G;const TJ=window.__TJ;const u=(TJ==null?-1:T-TJ);let mx=g.me.x,mz=g.me.z,mh=g.me.h,my=(g.para?g.para.alt:W.GH(g.me.x,g.me.z));"
     "if(window.__LOGF&&Math.round(T*60)%%6==0)console.log('LOG '+[window.__shotN,T.toFixed(3),u.toFixed(3),my.toFixed(2),mx.toFixed(2),mz.toFixed(2),(g.para?g.para.vd.toFixed(1):'-'),g.onFoot].join(' '));")
def CF(p,t,fov="60",nm="x"):
  return POS.replace("%%","%")+("window.__shotN='%s';if(u<0){return {p:[140,300,28],t:[140,0,28.1],fov:60};}return {p:[%s,%s,%s],t:[%s,%s,%s],fov:(%s)};")%((nm,)+tuple(p)+tuple(t)+(fov,))
def MKS(name,cam,n=1,pre=1,dt=690,people=False,extra=""):
  js=NO+NOPLANE+HB+HYP+NOSTAR+("" if people else HP2)+NOCAR2+SAPD(11)+NOHELI+SHAD+PLAYSTEP+SETUP()+";window.__LOGF=1;"+extra
  s=shot(name,"window.__shotN='%s';"%name+SAPD(11)+NOGHOST+cam,dayT=dt,n=n,toff=0,wait=4000,js=js)
  s["far"]=20000; s["fps"]=60; s["pre"]=pre; return s
PLAYSTEP="{const W6=window.__W();if(!window.__stepP){const s0=window.__step;window.__step=ms=>{W6.G.mode='play';return s0(ms);};window.__stepP=1;}}"

HP2="{const W6=window.__W();const me=W6.meMesh;const H=o=>{if(!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};const inMe=o=>{for(let p=o;p;p=p.parent){if(p===me)return true;}return false;};W6.scene.traverse(o=>{const u=o.userData;if(!u||!(u.q||u.lL||u.headB))return;if(inMe(o))return;H(o);});(W6.WALKERS||[]).forEach(w=>{if(w&&w.h&&!inMe(w.h))H(w.h);});(W6.peds||[]).forEach(p=>{const m=p&&(p.mesh||p.m||p.g||(p.isObject3D?p:null));if(m&&!inMe(m))H(m);});}"
