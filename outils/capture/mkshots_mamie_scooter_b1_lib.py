import sys,os,json,math
sys.path.insert(0,'/root/cap')
exec(open('/root/cap/lib212.py').read())
DT=float(os.environ.get("DT","840"))
ZS=2.2
X0=float(os.environ.get("X0","-262"))
PCAR=os.environ.get("PCAR","coupe")
# scooter du voleur = deux-roues du jeu (makeRide scooter, roues qui tournent) + pilote makeHuman (tenue du voleur de makeScooter) + sac vert
VEH=("{const W9=window.__W();if(!window.__SC){const g=W9.makeRide('scooter');const r=W9.makeHuman({shirt:0x6a2bd8,pants:0x1a1a1a,skin:0x8d5a3b,hair:0x111111});r.position.set(0,r.userData.q?0.27:0.55,-0.2);r.scale.setScalar(0.95);g.add(r);if(r.userData.q)W9.setClip(r,'Driving_Loop');"
 "const bag=new THREE.Mesh(new THREE.BoxGeometry(0.45,0.4,0.35),new THREE.MeshLambertMaterial({color:0x3fd16b}));bag.position.set(0.5,1.25,0.1);g.add(bag);g.userData.bag=bag;W9.scene.add(g);window.__SC=g;}"
 "if(!window.__PC){const g=W9.makeCar(W9.CARS.find(c=>c.id=='%s'));W9.scene.add(g);window.__PC=g;}"
 "W9.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__PC&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});"
 "window.__SC.visible=true;window.__SC.userData.bag.position.set(0,1.06,-0.62);delete window.__PC.visible;window.__PC.visible=true;window.__lt=null;"
 "try{const H=W9.HYPE;H.on=false;H.done=true;if(H.im)Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}catch(e){}"
 "const G=W9.G;G.mode='play';G.fpv=false;if(G.onFoot){}W9.meMesh.visible=false;if(W9.G.car){} }")%PCAR
# R = temps de l'histoire · scooter à V0 puis freine à partir de TB · voiture derrière, écart GAP(R)
SIM=("const W7=window.__W();const R=T+(%%s);const V0=12.5,TB=%f,DEC=6.0,X0=%f,Z=%f;"
 "const s=Math.max(0,Math.min(R-TB,V0/DEC));const xs=X0+V0*Math.min(R,TB)+V0*s-0.5*DEC*s*s;const vs=R<TB?V0:Math.max(0,V0-DEC*(R-TB));"
 "const gp=%s;const xp=xs-gp;const vp=Math.max(0,vs+(%s));"
 "const A=window.__SC,B=window.__PC;A.position.set(xs,W7.GH(xs,Z),Z);A.rotation.order='YXZ';A.rotation.y=Math.PI/2;"
 "B.position.set(xp,W7.GH(xp,Z),Z);B.rotation.order='YXZ';B.rotation.y=Math.PI/2;"
 "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(A,vs,0,T-window.__lt);W7.spinWheels(B,vp,0,T-window.__lt);}window.__lt=T;"
 "const sx=xs,sy=A.position.y,px=xp,py=B.position.y;")
def sim(off,tb=99,gap="7",dgap="0"):
  return (SIM%(tb,X0,ZS,gap,dgap))%off
def L(p,t,fov=60): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(fov,))
def MKM(name,body,n=1,o=0,js="",wait=2500,pre=3,fps=30):
  s=shot(name,body,dayT=DT,n=n,toff=o,wait=wait,js=NO+NOPLANE+notraf+HIDELIGHTS+VEH+js); s["far"]=6000; s["pre"]=pre; s["fps"]=fps; return s
MX,MZ=304.0,-346.0
MAM=("{const W6=window.__W(),G=W6.G,m=W6.mamieMesh;window.__SC&&(window.__SC.visible=false);window.__PC&&(window.__PC.visible=false);"
 "m.visible=true;m.position.set(%f,0.25,%f);m.rotation.y=%f;W6.setClip(m,'Idle_Talking_Loop');"
 "if(!window.__BAG){const b=new THREE.Mesh(new THREE.BoxGeometry(0.45,0.4,0.35),new THREE.MeshLambertMaterial({color:0x3fd16b}));W6.scene.add(b);window.__BAG=b;}"
 "const a=%f;window.__BAG.visible=true;window.__BAG.position.set(%f+Math.sin(a)*0.42+Math.cos(a)*0.32,0.25+0.95,%f+Math.cos(a)*0.42-Math.sin(a)*0.32);window.__BAG.rotation.y=a;"
 "G.mode='play';G.fpv=false;if(!G.onFoot){G.car.v=0;G.entering=null;G.wantExit=false;W6.toggleCar();}G.doorClose=null;G.entering=null;"
 "G.me.x=%f;G.me.z=%f;G.me.h=%f;G.me.v=0;W6.meMesh.visible=true;if(W6.P){W6.P.glowOverride=0.85;W6.applyMuscle(W6.meMesh);}window.__auto=(g)=>({fwd:0,side:0});}")
def MAMSET(mh=0.0,px=None,pz=None,ph=None):
  px=MX+0.4 if px is None else px; pz=MZ+1.5 if pz is None else pz; ph=math.pi if ph is None else ph
  return MAM%(MX,MZ,mh,mh,MX,MZ,px,pz,ph)
